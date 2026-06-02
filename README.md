# PDF Merger Application

A simple Python 3 application to merge multiple PDF files into a single PDF.

## Features

- Merge 2 or more PDF files together
- Simple command-line interface
- Error handling for invalid files
- Support for relative and absolute file paths

## Requirements

- Python 3.6+
- PyPDF2 library

## Installation

1. Make sure you have Python 3 installed on your system
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the application:

```bash
python pdf_merger.py
```

Then follow the prompts:

1. Enter the path to the first PDF file
2. Enter the path to the second PDF file (and any additional files you want to merge)
3. Type `done` when you've added all PDFs
4. Specify the output file path for the merged PDF
5. The application will merge all PDFs and save the result

## Example

```
PDF MERGER APPLICATION
==================================================

Enter PDF file 1 path (or 'done' to finish): C:\Documents\document1.pdf
✓ Added: C:\Documents\document1.pdf

Enter PDF file 2 path (or 'done' to finish): C:\Documents\document2.pdf
✓ Added: C:\Documents\document2.pdf

Enter PDF file 3 path (or 'done' to finish): done

Enter output file path (e.g., merged.pdf): C:\Documents\merged.pdf

Merging PDFs...
Adding: C:\Documents\document1.pdf
Adding: C:\Documents\document2.pdf

✓ Success! PDFs merged into: C:\Documents\merged.pdf
File saved at: C:\Documents\merged.pdf
```

## Notes

- The application preserves the order of PDFs as you input them
- Both absolute paths (C:\full\path\file.pdf) and relative paths (./file.pdf) are supported
- You can use `~` for the home directory (e.g., ~/documents/file.pdf)
- The output file will be overwritten if it already exists (you'll be prompted for confirmation)
