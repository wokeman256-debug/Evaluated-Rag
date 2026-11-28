import json
from generation import generate_answer

def load_dataset(filepath="tests/evaluation_dataset.json"):
    with open(filepath, "r") as f:
        return json.load(f)

def run_evaluation():
    dataset = load_dataset()
    correct = 0
    unanswerable_correct = 0
    total = len(dataset)
    
    print(f"Starting evaluation on {total} questions...\n")
    
    for item in dataset:
        q_id = item["id"]
        question = item["question"]
        expected = item["expected_answer"]
        is_answerable = item["answerable"]
        
        print(f"--- Testing {q_id} ---")
        
        # Get the answer from your RAG pipeline
        # We suppress the verbose print from generation.py by just grabbing the return value
        predicted_answer = generate_answer(question)
        
        # Simple string matching for a baseline evaluation
        # (In Phase 07, we'll use DeepEval for semantic matching)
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
                
        print("-" * 40)

    print("\n" + "="*50)
    print("📊 FINAL EVALUATION REPORT")
    print("="*50)
    print(f"Answerable Accuracy: {correct} / {total - 2} ({(correct/(total-2))*100:.1f}%)")
    print(f"Unanswerable Accuracy: {unanswerable_correct} / 2")
    print("="*50)

if __name__ == "__main__":
    run_evaluation()