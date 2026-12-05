import json
from generation import generate_answer

def load_dataset(filepath="tests/evaluation_dataset.json"):
    with open(filepath, "r") as f:
        return json.load(f)

def run_evaluation():
    dataset = load_dataset()
    results = []
    correct = 0
    unanswerable_correct = 0
    total = len(dataset)
    
    print(f"Starting evaluation on {total} questions...\n")
    
    for item in dataset:
        q_id = item["id"]
        question = item["question"]
        expected = item["expected_answer"]
        is_answerable = item["answerable"]
        expected_pages = item.get("expected_pages", [])
        
        print(f"--- Testing {q_id} ---")
        
        result = generate_answer(question)
        predicted_answer = result["answer"]
        retrieved_context = result["context"]
        retrieved_pages = result["sources"]
        
        if not is_answerable:
            if "I don't know" in predicted_answer:
                unanswerable_correct += 1
                print("✅ Correctly abstained from answering.")
            else:
                print(f"❌ Failed to abstain. Model said: {predicted_answer[:50]}...")
        else:
            if expected.lower() in predicted_answer.lower() or predicted_answer.lower() in expected.lower():
                correct += 1
                print("✅ Correct answer.")
            else:
                print(f"❌ Incorrect. Expected: {expected[:50]}...")
        
        results.append({
            "id": q_id,
            "question": question,
            "expected_answer": expected,
            "predicted_answer": predicted_answer,
            "retrieved_context": retrieved_context,
            "retrieved_pages": retrieved_pages,
            "expected_pages": expected_pages,
            "answerable": is_answerable
        })
        
        print("-" * 40)
    
    config = {
    "embedding_model": "BAAI/bge-small-en-v1.5",
    "chunk_size": 750,
    "chunk_overlap": 150,
    "top_k": 3,  # ← BUG: this is hardcoded, should be 5
    "footer_stripped": True,
    "llm_model": "qwen3.5:4b",
    "num_questions": total
}
    
    output = {
        "config": config,
        "summary": {
            "answerable_correct": correct,
            "answerable_total": total - 2,
            "unanswerable_correct": unanswerable_correct,
            "unanswerable_total": 2
        },
        "results": results
    }
    
    with open("experiments/eval_results.json", "w") as f:
        json.dump(output, f, indent=2)
    
    print("\n" + "="*50)
    print("📊 FINAL EVALUATION REPORT")
    print("="*50)
    print(f"Answerable Accuracy: {correct} / {total - 2} ({(correct/(total-2))*100:.1f}%)")
    print(f"Unanswerable Accuracy: {unanswerable_correct} / 2")
    print("="*50)
    print(f"\n✅ Results saved to experiments/eval_results.json ({len(results)} questions)")

if __name__ == "__main__":
    run_evaluation()