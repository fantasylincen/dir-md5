import os
import hashlib
import datetime
import sys
import argparse

def calculate_md5(file_path):
    """计算单个文件的MD5值"""
    hash_md5 = hashlib.md5()
    try:
        with open(file_path, "rb") as f:
            # 分块读取文件以避免大文件占用过多内存
            for chunk in iter(lambda: f.read(4096), b""):
                hash_md5.update(chunk)
        return hash_md5.hexdigest()
    except Exception as e:
        return f"Error: {str(e)}"

def process_directory(directory_path, output_file):
    """处理目录中的所有文件并计算MD5值"""
    # 获取目录的绝对路径
    abs_directory_path = os.path.abspath(directory_path)
    
    print(f"正在加载目录,请等待...... '{abs_directory_path}' ")
    
    # 确保目录路径存在
    if not os.path.exists(directory_path):
        print(f"错误: 目录 '{directory_path}' 不存在")
        return
    
    # 计算文件总数
    file_count = 0
    for root, dirs, files in os.walk(directory_path):
        file_count += len(files)
    
    print(f"总共需要处理 {file_count} 个文件...")
    
    # 打开输出文件
    with open(output_file, 'w', encoding='utf-8') as f:
        processed_count = 0
        # 使用os.walk遍历所有子目录和文件
        for root, dirs, files in os.walk(directory_path):
            # 先处理当前目录（文件夹）
            relative_root = os.path.relpath(root, directory_path)
            if relative_root != '.':
                # 获取相对于指定目录的路径
                formatted_root_path = relative_root.replace('\\', '/')
                # 写入文件夹信息（文件夹不需要MD5值）
                f.write(f"{formatted_root_path},\n")
            
            # 处理当前目录下的文件
            for file in files:
                file_path = os.path.join(root, file)
                # 获取相对于指定目录的路径
                relative_path = os.path.relpath(file_path, directory_path)
                # 规范化路径分隔符为正斜杠
                formatted_path = relative_path.replace('\\', '/')
                md5_value = calculate_md5(file_path)
                # 写入文件信息
                f.write(f"{formatted_path},{md5_value}\n")
                
                processed_count += 1
                # 每处理1000个文件打印一次进度
                if processed_count % 1000 == 0:
                    print(f"已处理 {processed_count}/{file_count} 个文件...")
    
    print(f"计算完成，结果已保存到: {output_file}")
    return output_file

def main():
    # 创建参数解析器
    parser = argparse.ArgumentParser(description='计算指定目录下所有文件的MD5值')
    parser.add_argument('directory', nargs='?', default='.', help='要计算MD5值的目录路径（默认为当前目录）')
    
    # 解析命令行参数
    args = parser.parse_args()
    
    # 获取目录路径
    directory_path = args.directory
    
    # 生成输出文件名，包含时间戳
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    output_file = f"md5_results_{timestamp}.txt"
    
    # 处理目录并计算MD5值
    process_directory(directory_path, output_file)
    
    # 计算输出文件的MD5值
    output_file_md5 = calculate_md5(output_file)
    
    # 创建新的文件名，将MD5值插入到文件名末尾
    name, ext = os.path.splitext(output_file)
    new_output_file = f"{name}.{output_file_md5}{ext}"
    
    # 重命名文件
    os.rename(output_file, new_output_file)
    
    print(f"输出文件的MD5值为: {output_file_md5}")
    print(f"已将输出文件重命名为: {new_output_file}")

if __name__ == "__main__":
    main()