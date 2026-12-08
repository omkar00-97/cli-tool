# System Monitoring CLI Tool

A Python-based CLI tool for monitoring Linux system resources using Bash scripts.

## Features

- CPU usage monitoring
- Memory usage monitoring
- Disk space monitoring
- Threshold-based alerts
- Logging of threshold violations

## Technologies

- Python 3
- Bash
- Ubuntu Linux
- Git and GitHub
- ShellCheck
- pre-commit

## Installation

Clone the repository:

```bash
git clone https://github.com/omkar00-97/cli-tool.git
```

Navigate to the project:

```bash
cd cli-tool
```

## Usage

Run the health checker:

```bash
python3 cli_tool.py health
```

## Project Structure

```text
cli-tool/
├── cli_tool.py
├── cpu_info.sh
├── memory.sh
├── disk_space.sh
├── .pre-commit-config.yaml
├── .gitignore
└── README.md
```

## Code Quality

Pre-commit hooks are configured to run ShellCheck and validate commit messages.

## Author

Omkar
