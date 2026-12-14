# Directory Tree Generator

A simple command-line tool built with Python to display directory structures in a tree-like format.

## Features

- Display files and folders in a tree structure.
- Recursive directory scanning.
- Configurable maximum directory depth.
- Command-line argument parsing using `argparse`.
- Customizable help and usage information.

No external dependencies are required.

## Installation

Clone this repository:

```bash
git clone https://github.com/YOUR_USERNAME/Directory-Tree.git
```

Navigate to the project directory:

```bash
cd Directory_Tree
```

## Usage

Run the program by providing a target directory:

```powershell
python main.py "D:\Games"
```

### Set Maximum Depth

Use `--max-depth` to control how deeply the program scans subdirectories.

```powershell
python main.py "D:\Games" --max-depth 1
```

```powershell
python main.py "D:\Games" --max-depth 3
```

If `--max-depth` is not specified, the default value is `15`.

## Example Output

```text
Games
├── Action/
│   ├── GTA/
│   └── RDR/
├── Racing/
│   ├── NFS/
│   └── Forza/
└── Strategy/
    └── Civilization/
```

## Technologies

- Python
- pathlib
- argparse
- Recursion

## License

This project is open-source. License information will be added later.
