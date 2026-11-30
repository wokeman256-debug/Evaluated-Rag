from ollama import chat
from retrieval import search_pdf, model, collection

def generate_answer(question: str, top_k: int = 3) -> dict:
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
    response = chat(
        model='qwen3.5:4b',
        messages=[{'role': 'user', 'content': prompt}]
    )
    
    answer = response.message.content
    
    # 4. Return the answer, sources, and context
    return {
        "answer": answer,
        "sources": [meta['page'] for meta in metadatas],
        "context": context_chunks
    }

if __name__ == "__main__":
    test_question = "Why does the tutorial say Python can save development time compared with compiled languages?"
    result = generate_answer(test_question)
    print(f"Question: {test_question}")
    print(f"Answer: {result['answer']}")
    print(f"Sources: {result['sources']}")