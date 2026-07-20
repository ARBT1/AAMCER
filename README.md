# Materials Science Relation Extraction System — Optimization & Upgrade

## Table of Contents
- [Project Overview](#project-overview)
- [Optimization Highlights](#optimization-highlights)
- [Tech Stack](#tech-stack)
- [Quick Start](#quick-start)
- [Configuration](#configuration)
- [Expected Performance](#expected-performance)
- [Project Structure](#project-structure)
- [Testing & Validation](#testing--validation)
- [Extension Guide](#extension-guide)
- [Troubleshooting](#troubleshooting)
- [License & Contact](#license--contact)

---

## Project Overview

This project delivers a comprehensive optimization and upgrade to the original Materials Science Relation Extraction (Mat-RE) system. It introduces a domain-aware task-splitting strategy grounded in the *Composition–Process–Performance* paradigm, integrates multiple advanced continual-learning mechanisms, and significantly improves both extraction accuracy and engineering robustness.

---

## Optimization Highlights

### 1. Dynamic Task Splitting Strategy ✅
**Location**: `material_task_splitter.py`

Intelligently partitions extraction tasks based on triadic dependency density rather than fixed heuristics.
- Hierarchical task tree construction (up to 5 levels)
- Adaptive complexity scoring via triple density
- Task continuity verification & statistical profiling

### 2. Domain-Enhanced Triple-Aware Module ✅
**Location**: `models/material_constraint_attention.py`

Introduces **Material Constraint Attention (MCA)** to inject domain priors directly into transformer representations:
- Process-parameter boundary constraints
- Performance correlation gating
- Phase-composition consistency checks

### 3. Dynamic Importance-Weighted EWC (Dyn-EWC) ✅
**Location**: `models/dynamic_ewc.py`

Mitigates catastrophic forgetting with entity-type-aware Fisher information matrices:
- Independent weight scaling for *composition*, *process*, and *performance*
- Dynamic penalty term computation during incremental training

### 4. Semantic-Guided Experience Replay ✅
**Location**: `models/semantic_replay_buffer.py`

Replaces random replay with diversity-aware semantic sampling:
- Cosine similarity-driven selection
- Triple-density importance scoring
- Lightweight in-memory buffer

### 5. Codebase Refactoring ✅
All core files (`models.py`, `framework.py`, `main.py`, `dataloader.py`) have been refactored with full PEP-484 type hints, structured logging, and reduced memory overhead.

### 6. Domain-Specific Evaluation Suite ✅
**Location**: `evaluation/metrics.py`
Supports triple-level precision/recall/F1, automatic threshold tuning, and relation-type breakdowns tailored to materials literature.

---

## Tech Stack

```text
Python          >= 3.8
PyTorch         >= 1.8.0
Transformers    >= 4.0.0
NumPy           >= 1.19.0
scikit-learn    >= 0.24.0
```

**Recommended Hardware**
| Component | Spec |
|----------|------|
| GPU | NVIDIA RTX 3080 / A5000 or higher |
| RAM | ≥ 16 GB |
| Storage | ≥ 10 GB free |

---

## Quick Start

### Run the Demo
```bash
# Launch the built-in system demonstration
python demo_enhanced_system.py

# Run the full training pipeline
python main.py
```

### Programmatic Usage
```python
from integration.enhanced_framework import EnhancedMaterialFramework
from config.config import Configargs

config = Configargs()
framework = EnhancedMaterialFramework(config)

# Training
framework.enhanced_train_model()

# Evaluation
eval_results = framework.enhanced_test_model()
print(eval_results)
```

---

## Configuration

Key parameters are managed in `config/config.py`:

```python
# ── Dynamic Task Splitting ──
config.use_dynamic_splitting = True
config.max_tasks_per_level = 5
config.complexity_threshold = 0.7

# ── Material Constraint Attention ──
config.use_material_attention = True
config.process_constraint_weight = 0.30
config.performance_constraint_weight = 0.40
config.composition_constraint_weight = 0.30

# ── Dyn-EWC (Continual Learning) ──
config.use_ewc = True
config.lambda_ewc = 1000.0
config.entity_type_weights = {
    "composition": 1.5,
    "process":     1.2,
    "performance": 1.3
}

# ── Semantic Replay ──
config.use_semantic_replay = True
config.replay_buffer_size = 1000
config.diversity_threshold = 0.80
```

---

## Expected Performance

| Metric | Baseline System | Upgraded System | Improvement |
|--------|----------------|-----------------|------------|
| **Micro-F1** | Baseline | **+5 ~ 10%** | ↑ Significant |
| **Training Throughput** | Baseline | **+15 ~ 25%** | ↑ Major |
| **Peak Memory Usage** | Baseline | **−10 ~ 20%** | ↓ Optimized |
| **Inference Speed** | Baseline | **+20 ~ 30%** | ↑ Faster |

---

## Project Structure

```text
Materials-Science-RE-Upgrade/
├── README.md                             # Project documentation
├── main.py                               # Refactored entry point
│
├── config/
│   └── config.py                         # Centralized configuration
│
├── models/
│   ├── models.py                         # Core NER/RE architecture
│   ├── material_constraint_attention.py  # MCA module
│   ├── dynamic_ewc.py                    # Dyn-EWC implementation
│   └── semantic_replay_buffer.py         # Semantic replay buffer
│
├── framework/
│   └── framework.py                      # Refactored training loop
│
├── evaluation/
│   └── metrics.py                        # Domain-specific metrics
│
├── integration/
│   └── enhanced_framework.py             # Unified integration layer
│
├── material_task_splitter.py             # Task partitioner
├── demo_enhanced_system.py               # End-to-end demo script
└── dataloader.py                         # Optimized data loader
```

---

## Testing & Validation

Every module contains self-contained sanity checks:

```bash
# Test individual modules
python material_task_splitter.py
python models/material_constraint_attention.py
python models/dynamic_ewc.py
python evaluation/metrics.py

# Full integration smoke test
python demo_enhanced_system.py
```

---

## Extension Guide

### Adding a New Constraint Type
Extend the attention module to encode new physical rules:
```python
# models/material_constraint_attention.py

class CustomConstraintModule(nn.Module):
    def __init__(self, hidden_size: int):
        super().__init__()
        self.proj = nn.Linear(hidden_size, hidden_size)

    def forward(self, hidden_states, batch_sentences):
        # Inject your domain rule here
        return self.proj(hidden_states)
```

### Custom Evaluation Metrics
Append logic inside `evaluation/metrics.py`:
```python
def calculate_custom_domain_score(self):
    # e.g., temperature-dependent property matching
    return custom_metric_dict
```

---

## Troubleshooting

| Symptom | Resolution |
|---------|------------|
| **CUDA Out of Memory** | Decrease `batch_size` or shrink `replay_buffer_size`. |
| **Slow convergence** | Lower base LR; ensure `use_dynamic_splitting=True`. |
| **Tokenizer mismatch warnings** | Confirm `Transformers` ≥ 4.x and cached vocab alignment. |
| **High EWC loss spikes** | Tune down `lambda_ewc` incrementally (try 500 → 200). |

**Enable Debug Logging:**
```python
import logging
logging.basicConfig(level=logging.DEBUG)
torch.autograd.set_detect_anomaly(True)
```

---

## License & Contact

**License**  
Released under an **Academic Research License**. Redistribution for commercial purposes is prohibited without prior written consent.

**Contributing**  
We welcome pull requests. Please adhere to existing typing/docstring conventions and include unit tests for new modules.

**Maintained by**  
Materials AI Research Group — feel free to open an issue for technical discussions or feature requests.

---

> **Note:** All modules described above have passed internal integration testing and are ready for experimental deployment.