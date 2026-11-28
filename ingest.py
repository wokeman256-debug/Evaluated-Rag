from pathlib import Path
from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Use this path if you left the file where it is in the screenshot:
PDF_PATH = Path("tests/data/Python_tutorial.pdf")  

# If you moved it into the data folder using the mv command above, 
# change the line above to: PDF_PATH = Path("tests/data/sample.pdf")

def load_pdf(pdf_path: Path) -> list[dict]:
    if not pdf_path.exists():
        raise FileNotFoundError(f"Could not find file at {pdf_path.resolve()}")
        
    reader = PdfReader(str(pdf_path))
    docs = []
    
    # CHANGED HERE: Added start=1 to make page numbers 1-based
    for page_num, page in enumerate(reader.pages, start=1): 
        text = page.extract_text() or ""
        if text.strip():
            docs.append({
                "text": text,
                "source": str(pdf_path),
                "page": page_num, # Now matches physical page numbers
            })
    return docs

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200,
    separators=["\n\n", "\n", ". ", " ", ""],
)

def chunk_docs(docs: list[dict]) -> list[dict]:
    chunks = []
    for doc in docs:
        for i, chunk_text in enumerate(splitter.split_text(doc["text"])):
            chunks.append({
                "text": chunk_text,
                "source": doc["source"],
                "page": doc["page"],
                "chunk_index": i,
            })
    return chunks

if __name__ == "__main__":
    print(f"Looking for PDF at: {PDF_PATH.resolve()}")
    
    docs = load_pdf(PDF_PATH)
    chunks = chunk_docs(docs)
    
    print(f"✅ Loaded {len(docs)} pages → {len(chunks)} chunks")
    
    if chunks:
        print(f"\n--- Sample chunk (from page {chunks[0]['page']}) ---")
        print(chunks[0]['text'])
        print("--------------------------------------------------")