# prepare_environment.py

import os
import re
import pypdf
import docx
import config

def sanitize_filename(name: str) -> str:
    """Removes special characters to create a clean, filesystem-safe filename."""
    return re.sub(r'[^a-zA-Z0-9_\-\.]', '_', name)

def process_pdf(filepath: str) -> str:
    """Extracts text from a PDF file."""
    try:
        with open(filepath, 'rb') as f:
            reader = pypdf.PdfReader(f)
            return "".join(page.extract_text() for page in reader.pages)
    except Exception as e:
        print(f"  - Error processing PDF {filepath}: {e}")
        return ""

def process_docx(filepath: str) -> str:
    """Extracts text from a DOCX file."""
    try:
        doc = docx.Document(filepath)
        return "\n".join([para.text for para in doc.paragraphs])
    except Exception as e:
        print(f"  - Error processing DOCX {filepath}: {e}")
        return ""

def main():
    """
    Main function to process all documents in the source directory and save them as .txt files.
    """
    print(f"Starting environment preparation...")
    print(f"Source directory: '{config.SOURCE_DIR}'")
    print(f"Target directory: '{config.SEARCH_DIR}'")

    if not os.path.exists(config.SOURCE_DIR):
        print(f"\nError: Source directory '{config.SOURCE_DIR}' not found.")
        print("Please create it and add your policy documents.")
        return

    if not os.path.exists(config.SEARCH_DIR):
        os.makedirs(config.SEARCH_DIR)
        print(f"Created target directory: '{config.SEARCH_DIR}'")

    processed_files = 0
    for filename in os.listdir(config.SOURCE_DIR):
        source_path = os.path.join(config.SOURCE_DIR, filename)
        if filename.startswith('.') or not os.path.isfile(source_path):
            continue

        print(f"\nProcessing '{filename}'...")
        content = ""
        if filename.lower().endswith(".pdf"):
            content = process_pdf(source_path)
        elif filename.lower().endswith(".docx"):
            content = process_docx(source_path)
        elif filename.lower().endswith(".txt"):
             with open(source_path, 'r', encoding='utf-8') as f:
                content = f.read()
        else:
            print(f"  - Skipping unsupported file type.")
            continue

        if content.strip():
            base_filename = os.path.splitext(filename)[0]
            target_filename = sanitize_filename(base_filename) + ".txt"
            target_path = os.path.join(config.SEARCH_DIR, target_filename)
            
            with open(target_path, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"  -> Saved extracted text to '{target_path}'")
            processed_files += 1
        else:
            print(f"  - No content extracted from '{filename}'.")

    print("\n" + "="*50)
    print("Environment preparation complete.")
    print(f"Successfully processed and saved {processed_files} documents.")
    print("="*50 + "\n")

if __name__ == "__main__":
    main()