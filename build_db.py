import chromadb
from sentence_transformers import SentenceTransformer
from ingest import load_pdf, chunk_docs, PDF_PATH

# 1. Load and chunk the PDF (uses ingest.py's 750/150 config + footer stripping)
print("Loading and chunking PDF...")
docs = load_pdf(PDF_PATH)
chunks = chunk_docs(docs)
print(f"✅ Loaded {len(docs)} pages -> {len(chunks)} chunks.")

# 2. Load the BGE embedding model (production config)
print("Loading BGE embedding model...")
model = SentenceTransformer('BAAI/bge-small-en-v1.5')

# 3. Embed
texts = [chunk["text"] for chunk in chunks]
print("Generating embeddings...")
embeddings = model.encode(texts, show_progress_bar=True, normalize_embeddings=True)

# 4. Write to experiment_c collection (matches retrieval.py)
print("Writing to ChromaDB collection 'experiment_c'...")
client = chromadb.PersistentClient(path="./chroma_db")

try:
    client.delete_collection(name="experiment_c")
    print("Deleted existing experiment_c collection")
except Exception:
    pass

collection = client.create_collection(name="experiment_c")

ids = [f"chunk_{i}" for i in range(len(chunks))]
metadatas = [
    {"source": c["source"], "page": c["page"], "chunk_index": c["chunk_index"]}
    for c in chunks
]

collection.add(
    embeddings=embeddings.tolist(),
    documents=texts,
    metadatas=metadatas,
    ids=ids,
)

print(f"✅ Added {collection.count()} chunks to experiment_c")