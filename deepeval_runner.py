import chromadb
from sentence_transformers import SentenceTransformer
from ingest import load_pdf, chunk_docs, PDF_PATH

docs = load_pdf(PDF_PATH)
chunks = chunk_docs(docs)
print(f"Loaded {len(docs)} pages -> {len(chunks)} chunks")

model = SentenceTransformer('BAAI/bge-small-en-v1.5')
texts = [c['text'] for c in chunks]
embeddings = model.encode(texts, show_progress_bar=True, normalize_embeddings=True)

client = chromadb.PersistentClient(path="./chroma_db")
try:
    client.delete_collection(name="experiment_c")
except:
    pass
collection = client.create_collection(name="experiment_c")

ids = [f"chunk_{i}" for i in range(len(chunks))]
metadatas = [{"source": c["source"], "page": c["page"], "chunk_index": c["chunk_index"]} for c in chunks]
collection.add(embeddings=embeddings.tolist(), documents=texts, metadatas=metadatas, ids=ids)
print(f"Added {collection.count()} chunks to experiment_c")