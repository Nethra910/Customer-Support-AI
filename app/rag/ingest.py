from pathlib import Path
from pypdf import PdfReader

BASE_DIR = Path(__file__).resolve().parents[2]
# print(f"BASE_DIR: {BASE_DIR}")

KNOWLEDGE_BASE = BASE_DIR / "knowledge_base"
# print(f"KNOWLEDGE_BASE: {KNOWLEDGE_BASE}")

def load_pdfs():
    documents = []

    # Find all PDF files
    pdf_files = list(KNOWLEDGE_BASE.glob("*.pdf"))

    if not pdf_files:
        raise FileNotFoundError(
            f"No PDF files found in {KNOWLEDGE_BASE}"
        )

    for pdf_path in pdf_files:

        print(f"Reading: {pdf_path.name}")

        reader = PdfReader(str(pdf_path))

        for page_number, page in enumerate(reader.pages, start=1):

            text = page.extract_text()

            if not text or not text.strip():
                print(
                    f"Warning: No extractable text on "
                    f"page {page_number} of {pdf_path.name}"
                )
                continue

            documents.append({
                "source": pdf_path.name,
                "page": page_number,
                "text": text.strip()
            })

    return documents


"""
if __name__ == "__main__":

    documents = load_pdfs()

    print("\nPDF ingestion completed!")
    print(f"Total pages extracted: {len(documents)}")

    for document in documents:
        print(
            f"\nSource: {document['source']}"
            f"\nPage: {document['page']}"
            f"\nText preview: {document['text'][:200]}"
        )
"""