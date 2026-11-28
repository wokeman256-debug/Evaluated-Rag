import chromadb
from sentence_transformers import SentenceTransformer

# 1. Load the same model used for embedding
model = SentenceTransformer('all-MiniLM-L6-v2')

# 2. Connect to the persistent database
client = chromadb.PersistentClient(path="./chroma_db")
collection = client.get_collection(name="python_tutorial")

def search_pdf(question: str, top_k: int = 3):
    # Embed the user's question
    question_embedding = model.encode(question).tolist()

    # Query the database
    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=top_k
    )

    # Print the results beautifully
    print(f"\n🔍 Query: {question}")
    for i in range(len(results['documents'][0])):
        text = results['documents'][0][i]
        metadata = results['metadatas'][0][i]
        distance = results['distances'][0][i]
        
        print(f"\n--- Result {i+1} (Page {metadata['page']}) ---")
        print(f"Distance (lower is better): {distance:.4f}")
        print(f"Text: {text[:300]}...") # Print first 300 chars

if __name__ == "__main__":
    # Test with a question from Contributor B's dataset
    test_question = "What is the title and release version of the document?"
    search_pdf(test_question, top_k=2)