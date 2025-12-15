import os
import shutil
import glob


def reorder_and_copy_images_universal(sequence_list, source_dir, target_dir):
    """
    根据提供的序列列表，从源文件夹复制图片到目标文件夹并重新编号。
    此版本不依赖于固定的文件扩展名。

    :param sequence_list: 一个包含图片原始编号的列表 (例如: [3, 1, 5, 3, 2])
    :param source_dir: 原始图片所在的文件夹路径
    :param target_dir: 目标图片存放的文件夹路径
    """

    # 检查源文件夹是否存在
    if not os.path.isdir(source_dir):
        print(f"❌ 错误：源文件夹不存在 -> {source_dir}")
        return

    # 创建目标文件夹 (如果不存在)
    os.makedirs(target_dir, exist_ok=True)
    print(f"✅ 目标文件夹准备就绪 -> {target_dir}")

    total_files = len(sequence_list)
    copied_count = 0

    print(f"\n📦 开始处理 {total_files} 个文件...")

    for new_index, original_number in enumerate(sequence_list, start=1):
        # 1. 查找匹配原始编号的文件
        # glob.glob() 允许使用通配符 '*' 来匹配任何扩展名
        # 例如：查找 "3.*" (可能是 3.png, 3.jpg, 3.gif 等)
        search_pattern = os.path.join(source_dir, f"{original_number}.*")
        found_files = glob.glob(search_pattern)

        if found_files:
            # 取找到的第一个文件 (如果有多个同编号但不同扩展名的文件，只取第一个)
            source_path = found_files[0]

            # 提取原始文件名和扩展名 (例如从 "3.png" 中获取 ".png")
            original_filename = os.path.basename(source_path)
            # 使用 os.path.splitext 分割文件名和扩展名
            _, file_ext = os.path.splitext(original_filename)

            # 2. 确定新文件名和路径
            # 新文件名格式为 "新编号.原始扩展名"，例如 "1.png", "2.jpg"
            new_filename = f"{new_index}{file_ext}"
            target_path = os.path.join(target_dir, new_filename)

            # 3. 复制文件
            try:
                shutil.copy2(source_path, target_path)
                copied_count += 1
                print(f"   - 复制成功：{original_filename} ({file_ext}) -> {new_filename}")
            except Exception as e:
                print(f"   - ⚠️ 复制失败：{original_filename} (错误: {e})")
        else:
            print(f"   - ❌ 警告：原始编号文件不存在，跳过 -> {original_number}.*")

    print(f"\n🎉 处理完成！成功复制了 {copied_count} / {total_files} 个文件到 {target_dir}")


# --- 配置区域 ---
# 【请修改以下变量以适应你的需求】

# 1. 你想要的图片序列 (原始文件的编号，不带扩展名)
# 允许重复，例如：[3, 1, 5, 3, 2]
IMAGE_SEQUENCE = [1, 8, 4, 13, 16, 15, 9, 5, 11, 2, 6, 10, 7, 3, 12, 14, 12, 3, 7, 10, 6, 2, 11, 9, 15, 16, 13, 4, 8]  # 这是一个示例序列，请替换成你的实际序列

# 2. 原始图片所在的文件夹路径
SOURCE_DIRECTORY = "D:/_PersonalProjects/UHU/Test1/Sources/Animations/GUIbg1/frames"

# 3. 目标图片存放的文件夹路径
TARGET_DIRECTORY = "D:/_PersonalProjects/UHU/Test1/Sources/Animations/GUIbg1/frames/REASONABLE"

# --- 执行函数 ---
if __name__ == "__main__":
    reorder_and_copy_images_universal(
        sequence_list=IMAGE_SEQUENCE,
        source_dir=SOURCE_DIRECTORY,
        target_dir=TARGET_DIRECTORY
    )