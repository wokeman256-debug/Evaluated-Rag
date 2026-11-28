import chromadb
from sentence_transformers import SentenceTransformer
from ingest import load_pdf, chunk_docs, PDF_PATH

# 1. Load and chunk the PDF
print("Loading and chunking PDF...")
docs = load_pdf(PDF_PATH)
chunks = chunk_docs(docs)
print(f"✅ Loaded {len(docs)} pages -> {len(chunks)} chunks.")

# 2. Load the embedding model
print("Loading embedding model (this might take a moment)...")
# all-MiniLM-L6-v2 is a great, fast, local model for this task
model = SentenceTransformer('all-MiniLM-L6-v2')

# 3. Extract texts to embed
texts = [chunk["text"] for chunk in chunks]

print("Generating embeddings...")
embeddings = model.encode(texts, show_progress_bar=True)

# 4. Setup ChromaDB (Persistent local storage)
print("Saving to ChromaDB...")
# This creates a folder called 'chroma_db' in your project
client = chromadb.PersistentClient(path="./chroma_db")

# Create or get a collection (like a table in SQL)
collection = client.get_or_create_collection(name="python_tutorial")

# 5. Prepare data for insertion
ids = [f"chunk_{i}" for i in range(len(chunks))]
metadatas = [{"source": c["source"], "page": c["page"], "chunk_index": c["chunk_index"]} for c in chunks]

# Add everything to the database
collection.add(
    embeddings=embeddings.tolist(),
    documents=texts,
    metadatas=metadatas,
    ids=ids
)

print(f"✅ Successfully added {collection.count()} chunks to ChromaDB!")