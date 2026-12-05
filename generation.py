from ollama import chat
from retrieval import embed_query, collection

def generate_answer(question: str, top_k: int = 5) -> dict:
    results = collection.query(
        query_embeddings=[embed_query(question)],
        n_results=top_k
    )
    
    context_chunks = results['documents'][0]
    metadatas = results['metadatas'][0]
    context = "\n\n".join(context_chunks)
    
    prompt = f"""You are a helpful assistant. Use the following context to answer the user's question. 
If the answer is not in the context, say "I don't know based on the provided document."

Context:
{context}

Question: {question}
Answer:"""

    response = chat(
        model='qwen3.5:4b',
        messages=[{'role': 'user', 'content': prompt}]
    )
    
    answer = response.message.content
    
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