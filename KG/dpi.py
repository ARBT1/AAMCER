from PIL import Image
import os
from pathlib import Path


def quick_batch_convert(png_folder, jpg_folder=None, dpi=300, bg_color=(255, 255, 255)):
    """
    快速批量转换PNG到JPG
    """
    if jpg_folder is None:
        jpg_folder = os.path.join(png_folder, "JPG_Output")

    Path(jpg_folder).mkdir(parents=True, exist_ok=True)

    # 查找PNG文件
    png_files = [f for f in os.listdir(png_folder) if f.lower().endswith('.png')]

    print(f"找到 {len(png_files)} 个PNG文件")

    for png_file in png_files:
        input_path = os.path.join(png_folder, png_file)
        output_path = os.path.join(jpg_folder, os.path.splitext(png_file)[0] + ".jpg")

        try:
            # 打开并转换
            img = Image.open(input_path)

            # 处理透明度
            if img.mode in ('RGBA', 'LA', 'P'):
                if img.mode == 'P':
                    img = img.convert('RGBA')

                if img.mode == 'RGBA':
                    background = Image.new('RGB', img.size, bg_color)
                    background.paste(img, mask=img.split()[3])
                    img = background

            # 保存为JPG
            img.save(output_path, 'JPEG', dpi=(dpi, dpi), quality=90, optimize=True)

            print(f"✓ 转换: {png_file} -> {os.path.basename(output_path)}")

        except Exception as e:
            print(f"✗ 失败: {png_file} - {e}")

    print(f"\n转换完成! 文件保存在: {jpg_folder}")


# 使用示例
if __name__ == "__main__":
    # 直接修改这里的路径
    input_folder = r"C:/Users/yx/Desktop/图2"  # 修改为您的PNG文件夹路径
    output_folder = r"C:/Users/yx/Desktop/lunwen 图/论文图2"  # 输出文件夹

    quick_batch_convert(input_folder, output_folder, dpi=2500)
