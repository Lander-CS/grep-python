# Grep Unique Tool

A simple Python utility to filter and print unique content from a file based on a specific regex pattern.

## Description

This script reads a text file specified by the user, searches for lines containing `FLAGPART:`, and extracts the content immediately following it. It utilizes a `set` to ensure that duplicate entries are ignored, printing only unique values found.

## Usage

1. Ensure you have Python installed.
2. Run the script from your terminal:
   ```bash
   python grep.py
   ```
3. When prompted, type the path to your input file (e.g., `input.txt`) and press Enter.

## Example

**Input File Content:**
```text
FLAGPART: CTF{flag_1}
irrelevant text
FLAGPART: CTF{flag_2}
FLAGPART: CTF{flag_1}
```

**Output:**
```text
CTF{flag_1}
CTF{flag_2}
```