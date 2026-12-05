import chromadb
from sentence_transformers import SentenceTransformer

model = SentenceTransformer('BAAI/bge-small-en-v1.5')
client = chromadb.PersistentClient(path="./chroma_db")
collection = client.get_collection(name="experiment_c")

def embed_query(q: str):
    return model.encode(
        'Represent this sentence for searching relevant passages: ' + q,
        normalize_embeddings=True
    ).tolist()

def search_pdf(question: str, top_k: int = 3):
    question_embedding = embed_query(question)
    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=top_k
    )
    print(f"\n🔍 Query: {question}")
    for i in range(len(results['documents'][0])):
        text = results['documents'][0][i]
        metadata = results['metadatas'][0][i]
        distance = results['distances'][0][i]
        print(f"\n--- Result {i+1} (Page {metadata['page']}) ---")
        print(f"Distance (lower is better): {distance:.4f}")
        print(f"Text: {text[:300]}...")

if __name__ == "__main__":
    search_pdf("What is the title and release version of the document?", top_k=2)