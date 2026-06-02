import os
import sys
from pathlib import Path
from PyPDF2 import PdfMerger


def merge_pdfs(pdf_list, output_file):
    """
    Merge multiple PDF files into a single PDF.
    
    Args:
        pdf_list: List of paths to PDF files to merge
        output_file: Path for the output merged PDF
    
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        merger = PdfMerger()
        
        # Add each PDF to the merger
        for pdf_file in pdf_list:
            if not os.path.exists(pdf_file):
                print(f"Error: File '{pdf_file}' not found!")
                return False
            
            if not pdf_file.lower().endswith('.pdf'):
                print(f"Error: '{pdf_file}' is not a PDF file!")
                return False
            
            print(f"Adding: {pdf_file}")
            merger.append(pdf_file)
        
        # Write the merged PDF
        merger.write(output_file)
        merger.close()
        
        print(f"\n✓ Success! PDFs merged into: {output_file}")
        return True
    
    except Exception as e:
        print(f"Error during merging: {str(e)}")
        return False


def main():
    """Main function to handle PDF merging."""
    print("=" * 50)
    print("PDF MERGER APPLICATION")
    print("=" * 50)
    
    # Get PDF files from user
    pdf_files = []
    file_count = 1
    
    while True:
        pdf_path = input(f"\nEnter PDF file {file_count} path (or 'done' to finish): ").strip()
        
        if pdf_path.lower() == 'done':
            if len(pdf_files) < 2:
                print("Error: Please provide at least 2 PDF files to merge!")
                continue
            break
        
        # Expand user home directory if ~
        pdf_path = os.path.expanduser(pdf_path)
        
        if os.path.exists(pdf_path) and pdf_path.lower().endswith('.pdf'):
            pdf_files.append(pdf_path)
            print(f"✓ Added: {pdf_path}")
            file_count += 1
        else:
            print(f"✗ Invalid path or not a PDF file. Please try again.")
    
    # Get output file path
    output_file = input("\nEnter output file path (e.g., merged.pdf): ").strip()
    output_file = os.path.expanduser(output_file)
    
    # Ensure output file has .pdf extension
    if not output_file.lower().endswith('.pdf'):
        output_file += '.pdf'
    
    # Check if output file already exists
    if os.path.exists(output_file):
        overwrite = input(f"\n'{output_file}' already exists. Overwrite? (yes/no): ").strip().lower()
        if overwrite != 'yes':
            print("Operation cancelled.")
            return
    
    # Merge the PDFs
    print("\nMerging PDFs...")
    if merge_pdfs(pdf_files, output_file):
        print(f"File saved at: {os.path.abspath(output_file)}")
    else:
        sys.exit(1)


if __name__ == "__main__":
    main()
