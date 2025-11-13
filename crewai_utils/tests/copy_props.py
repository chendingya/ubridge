import os
import shutil

def copy_props_ts_files(src_dir, dest_dir):
    """
    将源目录下所有以 .props.ts 结尾的文件复制到目标目录。

    :param src_dir: 源目录路径
    :param dest_dir: 目标目录路径
    """
    # 确保目标目录存在
    os.makedirs(dest_dir, exist_ok=True)

    # 遍历源目录及其子目录
    for root, dirs, files in os.walk(src_dir):
        for file in files:
            # 检查文件是否以 .props.ts 结尾
            if file.endswith('.props.ts'):
                source_file_path = os.path.join(root, file)
                destination_file_path = os.path.join(dest_dir, file)
                
                # 处理目标文件已存在的情况 (可选)
                # 如果不希望覆盖，可以跳过
                # if os.path.exists(destination_file_path):
                #     print(f"警告: 目标文件已存在，跳过: {destination_file_path}")
                #     continue

                # 执行复制操作
                try:
                    shutil.copy2(source_file_path, destination_file_path) # copy2 会保留元数据
                    print(f"已复制: {source_file_path} -> {destination_file_path}")
                except Exception as e:
                    print(f"复制失败: {source_file_path} -> {destination_file_path}, 错误: {e}")

if __name__ == "__main__":
    # --- 请在此处修改路径 ---
    source_directory = "D:\\inBuilder\\farris-vue\\packages\\ui-vue\\components"  # 例如: "/path/to/your/source"
    destination_directory = "D:\\inBuilder\\mas\\crewai_utils\\props" # 例如: "/path/to/your/destination"
    # --- 修改结束 ---

    copy_props_ts_files(source_directory, destination_directory)