
from pathlib import Path
from pypdf import PdfReader


# Find the main project directory
PROJECT_ROOT = Path(__file__).resolve().parents[3]


def load_document(file_path):

    file_path = Path(file_path)

    # Resolve relative paths from the project root
    if not file_path.is_absolute():
        file_path = PROJECT_ROOT / file_path

    if not file_path.exists():
        raise FileNotFoundError(
            f"Document not found: {file_path}"
        )

    documents = []

    # Load TXT file
    if file_path.suffix.lower() == ".txt":

        text = file_path.read_text(encoding="utf-8")

        documents.append({
            "page": 1,
            "text": text
        })

    # Load PDF file
    elif file_path.suffix.lower() == ".pdf":

        pdf = PdfReader(str(file_path))

        for page_number, page in enumerate(pdf.pages, start=1):

            text = page.extract_text() or ""

            if text.strip():
                documents.append({
                    "page": page_number,
                    "text": text
                })

    else:
        raise ValueError(
            "Only TXT and PDF files are supported."
        )

    if not documents:
        raise ValueError(
            "No readable text found in the document."
        )

    return documents


# Test document loader independently
if __name__ == "__main__":

    documents = load_document("data/python_notes.txt")

    print("\n----- DOCUMENT LOADER RESULT -----")
    print("Total pages/sections:", len(documents))

    for document in documents:
        print("\nPage:", document["page"])
        print("Extracted Text:")
        print(document["text"])

    print("\nDocument loaded successfully!")
