#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import argparse
import sys
from collections import defaultdict


def read_md5_file(file_path):
    """
    读取MD5结果文件，返回文件路径和MD5值的字典
    """
    md5_dict = {}
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                
                # 分割文件路径和MD5值
                parts = line.rsplit(',', 1)
                if len(parts) == 2:
                    file_path_part, md5_part = parts
                    # 如果MD5部分是错误信息，则跳过
                    if not md5_part.startswith("Error:"):
                        md5_dict[file_path_part] = md5_part
                # 处理目录行（没有MD5值）
                elif line.endswith(','):
                    directory_path = line[:-1]  # 移除末尾的逗号
                    md5_dict[directory_path] = None  # 目录没有MD5值
    except Exception as e:
        print(f"读取文件 {file_path} 时出错: {e}")
        return None
    
    return md5_dict


def compare_md5_results(file1_dict, file2_dict, file1_name, file2_name, show_md5_details=False):
    """
    比较两个MD5结果文件的差异
    """
    print(f"正在比较 {file1_name} 和 {file2_name}...")
    
    # 找出只在第一个文件中存在的条目
    only_in_file1 = set(file1_dict.keys()) - set(file2_dict.keys())
    # 找出只在第二个文件中存在的条目
    only_in_file2 = set(file2_dict.keys()) - set(file1_dict.keys())
    # 找出在两个文件中都存在的条目
    common_files = set(file1_dict.keys()) & set(file2_dict.keys())
    
    # 找出MD5值不同的文件
    different_md5 = []
    for file_path in common_files:
        md5_1 = file1_dict[file_path]
        md5_2 = file2_dict[file_path]
        # 只有当两个文件都有MD5值且不相等时才认为是不同的
        if md5_1 is not None and md5_2 is not None and md5_1 != md5_2:
            different_md5.append((file_path, md5_1, md5_2))
    
    # 输出结果
    print("\n=== 比较结果 ===")
    
    if only_in_file1:
        print(f"\n只在 {file1_name} 中存在的文件/目录 ({len(only_in_file1)} 个):")
        for file_path in sorted(only_in_file1):
            print(f"  {file_path}")
    
    if only_in_file2:
        print(f"\n只在 {file2_name} 中存在的文件/目录 ({len(only_in_file2)} 个):")
        for file_path in sorted(only_in_file2):
            print(f"  {file_path}")
    
    if different_md5:
        print(f"\nMD5值不同的文件 ({len(different_md5)} 个):")
        # 只有在指定 -p5 参数时才显示详细的MD5信息
        if show_md5_details:
            for file_path, md5_1, md5_2 in different_md5:
                print(f"  {file_path}")
                print(f"    {file1_name}: {md5_1}")
                print(f"    {file2_name}: {md5_2}")
        else:
            # 默认只显示文件路径
            for file_path, md5_1, md5_2 in different_md5:
                print(f"  {file_path}")
    
    # 统计信息
    print(f"\n=== 统计信息 ===")
    print(f"{file1_name} 中的条目数: {len(file1_dict)}")
    print(f"{file2_name} 中的条目数: {len(file2_dict)}")
    print(f"只在 {file1_name} 中的条目数: {len(only_in_file1)}")
    print(f"只在 {file2_name} 中的条目数: {len(only_in_file2)}")
    print(f"MD5值不同的文件数: {len(different_md5)}")
    
    # 如果没有差异，输出提示信息
    if not only_in_file1 and not only_in_file2 and not different_md5:
        print("\n两个文件的内容完全相同。")
    
    return {
        'only_in_file1': only_in_file1,
        'only_in_file2': only_in_file2,
        'different_md5': different_md5
    }


def main():
    parser = argparse.ArgumentParser(description='比较两个MD5结果文件的不同')
    parser.add_argument('file1', help='第一个MD5结果文件')
    parser.add_argument('file2', help='第二个MD5结果文件')
    parser.add_argument('-p5', '--print-md5-details', action='store_true', 
                        help='显示MD5值不同的文件的详细信息')
    
    args = parser.parse_args()
    
    # 读取两个文件
    print(f"正在读取 {args.file1}...")
    file1_dict = read_md5_file(args.file1)
    if file1_dict is None:
        sys.exit(1)
    
    print(f"正在读取 {args.file2}...")
    file2_dict = read_md5_file(args.file2)
    if file2_dict is None:
        sys.exit(1)
    
    # 比较文件
    result = compare_md5_results(file1_dict, file2_dict, args.file1, args.file2, args.print_md5_details)
    
    return result


if __name__ == "__main__":
    main()