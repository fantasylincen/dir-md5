#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import hashlib
import argparse


def calculate_md5(file_path):
    """计算文件的MD5值"""
    hash_md5 = hashlib.md5()
    try:
        with open(file_path, "rb") as f:
            for chunk in iter(lambda: f.read(4096), b""):
                hash_md5.update(chunk)
        return hash_md5.hexdigest()
    except Exception as e:
        return f"Error: {str(e)}"


def get_file_size(file_path):
    """获取文件大小"""
    try:
        return os.path.getsize(file_path)
    except Exception as e:
        return f"Error: {str(e)}"


def compare_binary_files(file1_path, file2_path):
    """比较两个二进制文件的差异"""
    print(f"正在比较文件 {file1_path} 和 {file2_path}...")
    
    # 获取文件大小
    size1 = get_file_size(file1_path)
    size2 = get_file_size(file2_path)
    
    print(f"{file1_path} 大小: {size1} 字节")
    print(f"{file2_path} 大小: {size2} 字节")
    
    # 计算MD5值
    md5_1 = calculate_md5(file1_path)
    md5_2 = calculate_md5(file2_path)
    
    print(f"{file1_path} MD5: {md5_1}")
    print(f"{file2_path} MD5: {md5_2}")
    
    # 如果MD5相同，则文件完全相同
    if md5_1 == md5_2:
        print("两个文件完全相同")
        return
    
    # 如果文件大小不同，找出差异
    print("\n文件存在差异，正在查找不同的字节位置...")
    
    min_size = min(size1, size2)
    diff_ranges = []
    
    with open(file1_path, "rb") as f1, open(file2_path, "rb") as f2:
        position = 0
        start_diff = None
        
        # 显示初始进度
        print(f"处理进度: 0%")
        
        while position < min_size:
            byte1 = f1.read(1)
            byte2 = f2.read(1)
            
            if byte1 != byte2:
                # 如果这是差异的开始
                if start_diff is None:
                    start_diff = position
            else:
                # 如果之前有差异，现在结束了
                if start_diff is not None:
                    diff_ranges.append((start_diff, position - 1))
                    start_diff = None
            
            position += 1
            
            # 每处理10%显示一次进度
            progress_percent = int((position / min_size) * 100)
            prev_progress_percent = int(((position - 1) / min_size) * 100) if position > 0 else 0
            
            if progress_percent != prev_progress_percent and progress_percent % 10 == 0:
                print(f"处理进度: {progress_percent}%")
        
        # 处理文件末尾的差异
        if start_diff is not None:
            diff_ranges.append((start_diff, position - 1))
    
    # 检查文件长度不同的情况
    if size1 != size2:
        print(f"\n文件长度不同:")
        print(f"  {file1_path} 额外字节: {max(0, size1 - size2)}")
        print(f"  {file2_path} 额外字节: {max(0, size2 - size1)}")
    
    # 打印差异范围
    print(f"\n总共发现 {len(diff_ranges)} 个不同的字节范围:")
    for i, (start, end) in enumerate(diff_ranges, 1):
        if start == end:
            print(f"  {i}. 位置 {start}")
        else:
            print(f"  {i}. 位置 {start} 到 {end} (共 {end - start + 1} 字节)")


def main():
    # 创建参数解析器
    parser = argparse.ArgumentParser(description='比较两个二进制文件')
    parser.add_argument('file1', nargs='?', default='SYSTEM1', help='第一个文件路径（默认为SYSTEM1）')
    parser.add_argument('file2', nargs='?', default='SYSTEM2', help='第二个文件路径（默认为SYSTEM2）')
    
    # 解析命令行参数
    args = parser.parse_args()
    
    # 检查文件是否存在
    if not os.path.exists(args.file1):
        print(f"错误: 文件 '{args.file1}' 不存在")
        return
    
    if not os.path.exists(args.file2):
        print(f"错误: 文件 '{args.file2}' 不存在")
        return
    
    # 比较文件
    compare_binary_files(args.file1, args.file2)


if __name__ == "__main__":
    main()