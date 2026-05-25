# dir-md5 - Directory MD5 File Integrity Checker

A lightweight Python toolkit for calculating MD5 checksums of entire directory trees and comparing file changes between snapshots. Perfect for file integrity verification, backup validation, and detecting unauthorized file modifications.

[![Python](https://img.shields.io/badge/Python-3.6+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey.svg)]()

## Features

- **Batch MD5 Calculation**: Calculate MD5 checksums for all files in a directory tree recursively
- **Snapshot Comparison**: Compare two MD5 snapshots to detect added, deleted, and modified files
- **Binary File Comparison**: Compare two binary files byte-by-byte to find exact differences
- **Progress Tracking**: Real-time progress display for large directories
- **Self-Verifying Output**: Output files include their own MD5 hash in the filename for integrity
- **Cross-Platform**: Works on Windows, Linux, and macOS
- **Zero Dependencies**: Pure Python implementation, no external libraries required

## Quick Start

### Prerequisites

- Python 3.6 or higher
- No additional dependencies required

### Installation

Clone this repository:

```bash
git clone https://github.com/fantasylincen/dir-md5.git
cd dir-md5
```

### Basic Usage

#### 1. Calculate MD5 Checksums for a Directory

```bash
python calculate_files_md5.py directory_path
```

**Example:**

```bash
# Calculate MD5 for current directory
python calculate_files_md5.py .

# Calculate MD5 for specific directory
python calculate_files_md5.py /path/to/directory
```

**Output:**

- Generates a timestamped result file: `md5_results_YYYYMMDD_HHMMSS.{md5_hash}.txt`
- The output file's own MD5 hash is embedded in the filename for self-verification
- Displays progress every 1000 files processed

#### 2. Compare Two MD5 Snapshots

```bash
python compare_md5_results.py snapshot1.txt snapshot2.txt [-p5]
```

**Example:**

```bash
# Basic comparison (shows file paths only)
python compare_md5_results.py md5_results_20260101_120000.abc123.txt md5_results_20260102_120000.def456.txt

# Detailed comparison (shows actual MD5 values)
python compare_md5_results.py snapshot1.txt snapshot2.txt -p5
```

**Output:**

- Files/directories only in the first snapshot (deleted)
- Files/directories only in the second snapshot (added)
- Files with different MD5 values (modified)
- Summary statistics

#### 3. Compare Two Binary Files

```bash
python compare_binary_files.py file1 file2
```

**Example:**

```bash
# Compare two binary files
python compare_binary_files.py original.bin modified.bin

# Compare with default filenames (SYSTEM1 and SYSTEM2)
python compare_binary_files.py
```

**Output:**

- File sizes
- MD5 checksums of both files
- Byte-level differences with exact positions
- Progress indicator (updates every 10%)

## Detailed Output Format

### MD5 Result File Format

The result file uses CSV format with comma-separated values:

```
relative/path/to/file.md5_value
directory/path,
relative/path/to/error_file.txt,Error: Permission denied
```

**Format Rules:**

- **Files**: `relative_path,md5_hash` (e.g., `docs/readme.txt,a1b2c3d4e5f6...`)
- **Directories**: `directory_path,` (empty MD5 field)
- **Errors**: `file_path,Error: error_message` (for files that couldn't be read)
- All paths use forward slashes (`/`) for cross-platform compatibility
- Paths are relative to the scanned directory

### Comparison Output Example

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

## Use Cases

### File Integrity Verification

Monitor critical directories for unauthorized changes:

```bash
# Create baseline snapshot
python calculate_files_md5.py /etc/myapp

# After suspected changes, create new snapshot
python calculate_files_md5.py /etc/myapp

# Compare to detect changes
python compare_md5_results.py baseline.txt new_snapshot.txt
```

### Backup Validation

Verify backup integrity by comparing source and backup:

```bash
# Scan original directory
python calculate_files_md5.py /data/original

# Scan backup directory
python calculate_files_md5.py /backup/original

# Compare to ensure complete backup
python compare_md5_results.py original_snapshot.txt backup_snapshot.txt
```

### Software Deployment Verification

Ensure deployed files match the expected version:

```bash
# Before deployment
python calculate_files_md5.py /var/www/app

# After deployment
python calculate_files_md5.py /var/www/app

# Verify only intended files changed
python compare_md5_results.py before_deploy.txt after_deploy.txt -p5
```

### Ghost Windows Image Security Audit

Many third-party Ghost Windows backup programs historically bundled malware or bloatware during the backup/restore process. Use this tool to compare an official clean Windows installation with a Ghost-restored system, quickly identifying tampered or planted malicious files to ensure system security.

```bash
# Scan official clean Windows installation (or known-safe system)
python calculate_files_md5.py C:\clean_windows

# Scan Ghost-restored system
python calculate_files_md5.py C:\ghost_restored_windows

# Compare the two systems to find tampered files
python compare_md5_results.py clean_system.txt ghost_system.txt -p5
```

### Binary File Analysis

Find exact byte differences between binary files:

```bash
# Compare firmware images
python compare_binary_files.py firmware_v1.bin firmware_v2.bin

# Compare database files
python compare_binary_files.py database_old.db database_new.db
```

## Command Line Options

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

## Project Structure

```
dir-md5/
├── calculate_files_md5.py      # Calculate directory MD5 checksums
├── compare_md5_results.py      # Compare two MD5 snapshots
├── compare_binary_files.py     # Compare binary files byte-by-byte
├── .gitignore                  # Git ignore rules
└── README.md                   # This file
```

## Technical Details

### Performance

- Processes files in 4KB chunks for memory efficiency
- Handles large directories with progress tracking
- Optimized for directories with thousands of files

### Security Considerations

- MD5 is used for file integrity checking, not cryptographic security
- For cryptographic purposes, consider using SHA-256 instead
- Reads files in binary mode to ensure consistent hashing across platforms

### Limitations

- MD5 collisions are theoretically possible (though rare for file integrity)
- Very large binary file comparison may be slow due to byte-by-byte analysis
- Requires read permissions for all files in the target directory

## Troubleshooting

### Common Issues

**Permission Denied Errors:**

Files that cannot be read will be logged with `Error: Permission denied` in the output file. Run with elevated privileges if needed.

**Large Directory Performance:**

For directories with millions of files, consider running the script during off-peak hours. Progress is reported every 1000 files.

**Path Encoding Issues:**

The script uses UTF-8 encoding. Ensure your terminal supports UTF-8 for proper display of non-ASCII characters.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is open source and available under the [MIT License](LICENSE).

## Keywords

MD5 checksum, file integrity checker, directory hash, file comparison tool, backup verification, change detection, binary file diff, Python MD5 tool, file monitoring, snapshot comparison, checksum validator, file hash calculator, directory tree MD5, file change tracker, integrity verification tool
