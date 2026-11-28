from ollama import chat
from retrieval import search_pdf, model, collection

def generate_answer(question: str, top_k: int = 3):
    # 1. Embed the question and search ChromaDB
    question_embedding = model.encode(question).tolist()
    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=top_k
    )
    
    # Extract the text from the retrieved chunks
    context_chunks = results['documents'][0]
    metadatas = results['metadatas'][0]
    
    # Combine the chunks into a single context string
    context = "\n\n".join(context_chunks)
    
    # 2. Build the prompt for Ollama
    prompt = f"""You are a helpful assistant. Use the following context to answer the user's question. 
If the answer is not in the context, say "I don't know based on the provided document."

Context:
{context}

Question: {question}
Answer:"""

    # 3. Call the local Ollama model
    print("\n🤖 Generating answer...")
    response = chat(
        model='qwen3.5:4b', # Using the model you tested earlier
        messages=[{'role': 'user', 'content': prompt}]
    )
    
    answer = response.message.content
    
    # 4. Print the result with sources
    print("\n" + "="*50)
    print(f"❓ Question: {question}")
    print(f"💡 Answer: {answer}")
    print("="*50)
    print("📚 Sources:")
    for meta in metadatas:
        print(f" - Page {meta['page']}")
        
    return answer

if __name__ == "__main__":
    # Test with a question from the evaluation dataset
    test_question = "Why does the tutorial say Python can save development time compared with compiled languages?"
    generate_answer(test_question)