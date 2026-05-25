# dir-md5 - 目录MD5文件完整性检查工具

一个轻量级的Python工具集，用于计算整个目录树的MD5校验和，并比较快照之间的文件变化。适用于文件完整性验证、备份校验和检测未经授权的文件修改。

[![Python](https://img.shields.io/badge/Python-3.6+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey.svg)]()

## 功能特性

- **批量MD5计算**：递归计算目录树中所有文件的MD5校验和
- **快照比较**：比较两个MD5快照，检测新增、删除和修改的文件
- **二进制文件比较**：逐字节比较两个二进制文件，找出精确差异
- **进度追踪**：处理大型目录时实时显示进度
- **自验证输出**：输出文件名包含自身的MD5哈希值，用于完整性验证
- **跨平台**：支持Windows、Linux和macOS
- **零依赖**：纯Python实现，无需外部库

## 快速开始

### 前置要求

- Python 3.6 或更高版本
- 无需额外依赖

### 安装

克隆本仓库：

```bash
git clone https://github.com/fantasylincen/dir-md5.git
cd dir-md5
```

### 基本用法

#### 1. 计算目录的MD5校验和

```bash
python calculate_files_md5.py 目录路径
```

**示例：**

```bash
# 计算当前目录的MD5
python calculate_files_md5.py .

# 计算指定目录的MD5
python calculate_files_md5.py /path/to/directory
```

**输出：**

- 生成带时间戳的结果文件：`md5_results_YYYYMMDD_HHMMSS.{md5_hash}.txt`
- 输出文件自身的MD5哈希值嵌入在文件名中，用于自验证
- 每处理1000个文件显示一次进度

#### 2. 比较两个MD5快照

```bash
python compare_md5_results.py 快照1.txt 快照2.txt [-p5]
```

**示例：**

```bash
# 基本比较（仅显示文件路径）
python compare_md5_results.py md5_results_20260101_120000.abc123.txt md5_results_20260102_120000.def456.txt

# 详细比较（显示实际MD5值）
python compare_md5_results.py snapshot1.txt snapshot2.txt -p5
```

**输出：**

- 仅在第一个快照中存在的文件/目录（已删除）
- 仅在第二个快照中存在的文件/目录（新增）
- MD5值不同的文件（已修改）
- 统计信息汇总

#### 3. 比较两个二进制文件

```bash
python compare_binary_files.py 文件1 文件2
```

**示例：**

```bash
# 比较两个二进制文件
python compare_binary_files.py original.bin modified.bin

# 使用默认文件名比较（SYSTEM1 和 SYSTEM2）
python compare_binary_files.py
```

**输出：**

- 文件大小
- 两个文件的MD5校验和
- 字节级差异及精确位置
- 进度指示器（每10%更新一次）

## 详细输出格式

### MD5结果文件格式

结果文件使用CSV格式，以逗号分隔：

```
relative/path/to/file.md5_value
directory/path,
relative/path/to/error_file.txt,Error: Permission denied
```

**格式规则：**

- **文件**：`相对路径,md5哈希值`（例如：`docs/readme.txt,a1b2c3d4e5f6...`）
- **目录**：`目录路径,`（MD5字段为空）
- **错误**：`文件路径,Error: 错误信息`（用于无法读取的文件）
- 所有路径使用正斜杠（`/`）以保证跨平台兼容性
- 路径相对于被扫描的目录

### 比较输出示例

```
正在比较 md5_results_20260101_120000.abc123.txt 和 md5_results_20260102_120000.def456.txt...

=== 比较结果 ===

只在 md5_results_20260101_120000.abc123.txt 中存在的文件/目录 (2 个):
  old_folder
  old_folder/old_file.txt

只在 md5_results_20260102_120000.def456.txt 中存在的文件/目录 (3 个):
  new_file.txt
  new_folder
  new_folder/new_file.txt

MD5值不同的文件 (1 个):
  modified_file.txt
    md5_results_20260101_120000.abc123.txt: abc123def456...
    md5_results_20260102_120000.def456.txt: 789xyz012abc...

=== 统计信息 ===
md5_results_20260101_120000.abc123.txt 中的条目数: 1000
md5_results_20260102_120000.def456.txt 中的条目数: 1001
只在 md5_results_20260101_120000.abc123.txt 中的条目数: 2
只在 md5_results_20260102_120000.def456.txt 中的条目数: 3
MD5值不同的文件数: 1
```

## 使用场景

### 文件完整性验证

监控关键目录的未授权更改：

```bash
# 创建基线快照
python calculate_files_md5.py /etc/myapp

# 怀疑有更改后，创建新快照
python calculate_files_md5.py /etc/myapp

# 比较以检测更改
python compare_md5_results.py baseline.txt new_snapshot.txt
```

### 备份校验

通过比较源目录和备份目录来验证备份完整性：

```bash
# 扫描原始目录
python calculate_files_md5.py /data/original

# 扫描备份目录
python calculate_files_md5.py /backup/original

# 比较以确保备份完整
python compare_md5_results.py original_snapshot.txt backup_snapshot.txt
```

### 软件部署验证

确保部署的文件与预期版本一致：

```bash
# 部署前
python calculate_files_md5.py /var/www/app

# 部署后
python calculate_files_md5.py /var/www/app

# 验证只有预期的文件发生了更改
python compare_md5_results.py before_deploy.txt after_deploy.txt -p5
```

### Ghost系统镜像安全检测

早期很多Ghost Windows备份程序在备份/还原过程中可能捆绑病毒或流氓软件。使用本工具可以对比官方纯净系统与Ghost镜像解压后的文件差异，快速揪出被篡改或植入的恶意文件，确保系统安全性。（建议把Windows C盘挂载到ubuntu系统中，使用root身份运行）

```bash
# 扫描官方纯净系统（或已知安全的系统）
python calculate_files_md5.py /mnt/windows_partition_C

# 扫描Ghost备份/还原后的系统
python calculate_files_md5.py /mnt/windows_partition_C

# 比较两个系统，找出被篡改的文件
python compare_md5_results.py clean_system.txt ghost_system.txt -p5
```

### 二进制文件分析

找出两个二进制文件之间的精确字节差异：

```bash
# 比较固件镜像
python compare_binary_files.py firmware_v1.bin firmware_v2.bin

# 比较数据库文件
python compare_binary_files.py database_old.db database_new.db
```

## 命令行选项

### calculate_files_md5.py

```
usage: calculate_files_md5.py [-h] [directory]

计算指定目录下所有文件的MD5值

positional arguments:
  directory   要计算MD5值的目录路径（默认为当前目录）

optional arguments:
  -h, --help  show this help message and exit
```

### compare_md5_results.py

```
usage: compare_md5_results.py [-h] [-p5] file1 file2

比较两个MD5结果文件的不同

positional arguments:
  file1                 第一个MD5结果文件
  file2                 第二个MD5结果文件

optional arguments:
  -h, --help            show this help message and exit
  -p5, --print-md5-details
                        显示MD5值不同的文件的详细信息
```

### compare_binary_files.py

```
usage: compare_binary_files.py [-h] [file1] [file2]

比较两个二进制文件

positional arguments:
  file1       第一个文件路径（默认为SYSTEM1）
  file2       第二个文件路径（默认为SYSTEM2）

optional arguments:
  -h, --help  show this help message and exit
```

## 项目结构

```
dir-md5/
├── calculate_files_md5.py      # 计算目录MD5校验和
├── compare_md5_results.py      # 比较两个MD5快照
├── compare_binary_files.py     # 逐字节比较二进制文件
├── .gitignore                  # Git忽略规则
└── README.md                   # 本文件
```

## 技术细节

### 性能

- 以4KB块处理文件，提高内存效率
- 支持大型目录处理，带进度追踪
- 针对包含数千文件的目录进行优化

### 安全注意事项

- MD5用于文件完整性检查，不用于加密安全
- 如需加密用途，建议使用SHA-256
- 以二进制模式读取文件，确保跨平台哈希一致性

### 限制

- MD5碰撞在理论上是可能的（尽管对于文件完整性检查来说很少见）
- 非常大的二进制文件比较可能较慢，因为需要逐字节分析
- 需要目标目录中所有文件的读取权限

## 常见问题

### 权限拒绝错误

无法读取的文件将在输出文件中标记为 `Error: Permission denied`。如有需要，请以管理员权限运行。

### 大型目录性能

对于包含数百万文件的目录，建议在非高峰时段运行脚本。进度每1000个文件报告一次。

### 路径编码问题

脚本使用UTF-8编码。确保您的终端支持UTF-8，以便正确显示非ASCII字符。

## 贡献指南

欢迎贡献！请随时提交Pull Request。

1. Fork本仓库
2. 创建您的特性分支（`git checkout -b feature/amazing-feature`）
3. 提交您的更改（`git commit -m 'Add some amazing feature'`）
4. 推送到分支（`git push origin feature/amazing-feature`）
5. 提交Pull Request

## 许可证

本项目是开源的，遵循 [MIT许可证](LICENSE)。

## 关键词

MD5校验和, 文件完整性检查器, 目录哈希, 文件比较工具, 备份验证, 更改检测, 二进制文件差异, Python MD5工具, 文件监控, 快照比较, 校验和验证器, 文件哈希计算器, 目录树MD5, 文件更改追踪器, 完整性验证工具
