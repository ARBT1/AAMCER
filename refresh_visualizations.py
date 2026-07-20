import json
import re
from pathlib import Path

from KG.kg import (
    build_cypher,
    stage3_pipeline,
    stage4_pipeline,
    write_html,
    write_stats,
    write_triplet_embedding_html,
)
from main import build_data_package, summarize_packages
from models.semantic_replay_buffer import SemanticReplayBuffer
from utils.material_task_splitter import MaterialTaskSplitter


ROOT = Path(__file__).resolve().parent
OUTPUT_DIR = ROOT / "output"
DATASET_PATH = ROOT / "dataset" / "ASaIE" / "train_data.json"


def extract_json_block(text: str, start_marker: str, end_marker: str):
    pattern = re.escape(start_marker) + r"(.*?)" + re.escape(end_marker)
    match = re.search(pattern, text, flags=re.S)
    if not match:
        raise ValueError(f"未找到标记区间: {start_marker} -> {end_marker}")
    return json.loads(match.group(1).strip())


def refresh_stage2_html():
    html_files = sorted(OUTPUT_DIR.glob("stage2_graph_task*.html"))
    refreshed = []

    for html_file in html_files:
        text = html_file.read_text(encoding="utf-8")
        graph_data = extract_json_block(text, "const graph = ", ";\nconst width =")

        total_events = sum(1 for node in graph_data.get("nodes", []) if node.get("type") == "Event")
        anomalous_events = sum(
            1
            for node in graph_data.get("nodes", [])
            if node.get("type") == "Event" and node.get("anomalous")
        )
        stats = {
            "total_events": total_events,
            "anomalous_events": anomalous_events,
            "anomaly_ratio": anomalous_events / total_events if total_events else 0.0,
        }

        write_html(graph_data, stats, str(html_file))
        refreshed.append(str(html_file))

    return refreshed


def refresh_stage3_html():
    html_file = OUTPUT_DIR / "stage3_triplets_embedding_final.html"
    if not html_file.exists():
        return None

    text = html_file.read_text(encoding="utf-8")
    nodes = extract_json_block(text, "const nodesData = ", ";\nconst linksData =")
    links = extract_json_block(text, "const linksData = ", ";\nconst width =")

    entity_emb_2d = {node["id"]: [node["x"], node["y"]] for node in nodes}
    entity_types = {node["id"]: node.get("type", "Entity") for node in nodes}
    triples = [
        {
            "head": link["source"],
            "tail": link["target"],
            "relation": link["relation"],
            "state": link.get("state", "reported"),
        }
        for link in links
    ]

    write_triplet_embedding_html(entity_emb_2d, {}, entity_types, triples, str(html_file))
    return str(html_file)


def rebuild_outputs_from_dataset(num_tasks: int = 5):
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    data = json.loads(DATASET_PATH.read_text(encoding="utf-8"))

    splitter = MaterialTaskSplitter()
    tasks = splitter.create_cross_stage_tasks(str(DATASET_PATH), num_tasks=num_tasks)
    buffer = SemanticReplayBuffer()
    global_packages = []

    for task_id, task_data in enumerate(tasks, start=1):
        current_task_packages = []
        for idx, sample in enumerate(task_data):
            if not isinstance(sample, dict):
                continue
            pkg = build_data_package(
                sample=sample,
                index=idx,
                task_id=task_id - 1,
                id_field="id",
                time_field="time",
                buffer=buffer,
            )
            current_task_packages.append(pkg)

        global_packages.extend(current_task_packages)

        cypher_statements, anomalies, graph_data = build_cypher(global_packages)
        total_events = sum(1 for node in graph_data.get("nodes", []) if node.get("type") == "Event")
        stats = {
            "total_events": total_events,
            "anomalous_events": len(anomalies),
            "anomaly_ratio": len(anomalies) / total_events if total_events else 0.0,
        }

        cypher_path = OUTPUT_DIR / f"stage2_import_task{task_id}.cypher"
        cypher_path.write_text(";\n".join(stmt.strip() for stmt in cypher_statements) + ";\n", encoding="utf-8")
        write_stats(stats, str(OUTPUT_DIR / f"stage2_stats_task{task_id}.json"))
        write_html(graph_data, stats, str(OUTPUT_DIR / f"stage2_graph_task{task_id}.html"))

        stage3_pipeline(
            packages=global_packages,
            output_embeddings=str(OUTPUT_DIR / f"stage3_embeddings_task{task_id}.json"),
            output_metrics=str(OUTPUT_DIR / f"stage3_metrics_task{task_id}.json"),
            output_html=str(OUTPUT_DIR / "stage3_triplets_embedding_final.html") if task_id == num_tasks else None,
            dim=128,
            epochs=60,
            lr=0.001,
        )

    stage1_payload = {
        "packages": global_packages,
        "metrics": summarize_packages(global_packages),
        "source_samples": len(data),
        "num_tasks": len(tasks),
    }
    (OUTPUT_DIR / "stage1_data_packages_cumulative.json").write_text(
        json.dumps(stage1_payload, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    stage4_pipeline(
        packages=global_packages,
        embeddings_path=str(OUTPUT_DIR / f"stage3_embeddings_task{num_tasks}.json"),
        output_path=str(OUTPUT_DIR / "stage4_recommendations_final.json"),
        target_property="UTS",
        threshold=300,
        top_k=10,
    )


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    stage2_files = refresh_stage2_html()
    stage3_file = refresh_stage3_html()

    if not stage2_files and not stage3_file:
        rebuild_outputs_from_dataset()
        stage2_files = refresh_stage2_html()
        stage3_file = refresh_stage3_html()

    print("已重生成阶段二 HTML 数量:", len(stage2_files))
    for file_path in stage2_files:
        print(file_path)

    if stage3_file:
        print("已重生成阶段三 HTML:")
        print(stage3_file)
    else:
        print("未找到阶段三 HTML，跳过。")


if __name__ == "__main__":
    main()
