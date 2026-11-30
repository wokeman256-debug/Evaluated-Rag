Evaluation Plan — Open-Source Evaluated RAG System

1. Objective

Replace the current basic string-matching evaluation in "evaluate.py" with a structured evaluation pipeline using DeepEval and a locally hosted Ollama judge model.

The evaluation system must measure:

- Retrieval quality
- Answer quality
- Grounding and faithfulness
- Citation and source-page correctness
- Correct handling of unanswerable questions

The evaluation pipeline must preserve the project's local-first, no-paid-API-key objective.

2. Evaluation Architecture

The proposed evaluation flow:

1. Load "tests/evaluation_dataset.json".
2. Send each question through the existing RAG pipeline.
3. Capture the generated answer.
4. Capture the retrieved chunk texts and metadata.
5. Construct a DeepEval "LLMTestCase".
6. Run the configured evaluation metrics.
7. Save aggregate scores and per-question results.
8. Generate a report containing failures and recommendations.

The existing ingestion, retrieval and generation modules should remain responsible for their current tasks. Evaluation should consume their outputs rather than duplicate their logic.

3. Local Evaluation Judge

Use DeepEval with the existing Ollama runtime.

Proposed judge model: "qwen3.5:4b"

Initial setup:

pip install deepeval
deepeval set-ollama --model=qwen3.5:4b

The Ollama service must be running and the selected model must be installed locally.

Keep the judge model, temperature and metric configuration fixed when comparing experiments. Record their versions in each evaluation report.

No hosted evaluation API should be required.

4. DeepEval Metrics

4.1 Faithfulness

Purpose: Measure whether claims in the generated answer are supported by the retrieved context.

Metric: "FaithfulnessMetric"

Required test-case information:

- input
- actual_output
- retrieval_context

4.2 Answer Relevancy

Purpose: Measure whether the generated answer addresses the user's question rather than introducing irrelevant information.

Metric: "AnswerRelevancyMetric"

Required:

- input
- actual_output

4.3 Contextual Precision

Purpose: Measure whether relevant retrieved chunks are ranked above irrelevant chunks.

Metric: "ContextualPrecisionMetric"

Required:

- input
- actual_output
- expected_output
- retrieval_context

4.4 Contextual Recall

Purpose: Measure whether the retrieved context contains the information needed to produce the expected answer.

Metric: "ContextualRecallMetric"

Required:

- input
- actual_output
- expected_output
- retrieval_context

4.5 Contextual Relevancy

Purpose: Measure how relevant the retrieved context is to the user's question.

Metric: "ContextualRelevancyMetric"

Required:

- input
- actual_output
- retrieval_context

5. Dataset Mapping

The current dataset contains 20 questions:

- 18 answerable questions
- 2 unanswerable questions

Dataset field| DeepEval field
question| input
expected_answer| expected_output
Generated answer| actual_output
Retrieved chunk texts| retrieval_context
Verified ideal evidence text| context

Important: "context" must contain the verified ideal evidence for the question. It must not simply copy the actual retrieved chunks.

The current dataset stores expected source pages, but not the complete ideal evidence text. Extract and verify the relevant passages from the source PDF before using metrics that need reference context.

6. Unanswerable Questions

Q019 and Q020 must be evaluated separately from ordinary answerable questions.

Use deterministic checks to verify:

- The system abstains when the document does not contain the answer.
- It does not invent unsupported facts.
- Its response clearly communicates that the answer is unavailable in the supplied document.

Do not treat empty expected answers as ordinary reference-based DeepEval cases without defining a suitable refusal evaluation method.

Report unanswerable performance separately.

7. Retrieval Metrics

Keep deterministic retrieval metrics alongside DeepEval:

- Hit@1
- Hit@3
- Hit@5
- Mean Reciprocal Rank (MRR)
- Expected source-page accuracy

These metrics help identify retrieval failures independently of answer-generation failures.

8. Proposed Acceptance Criteria

Initial project targets:

Metric| Proposed target
Faithfulness| >= 0.90
Answer Relevancy| >= 0.80
Contextual Precision| >= 0.80
Contextual Recall| >= 0.85
Contextual Relevancy| >= 0.80
Retrieval Hit@5| >= 90%
Unanswerable abstention| 2/2 correct
Citation page accuracy| >= 90%

These are project-specific targets, not universal DeepEval standards. They should be reviewed after the first complete evaluation run.

9. Experiment Reproducibility

Every evaluation run should record:

- Experiment name
- Chunk size
- Chunk overlap
- Footer/header stripping status
- Embedding model
- Generation model
- Judge model
- Top-k
- Dataset version
- DeepEval version
- Metric scores
- Individual failure reasons

Do not compare experiments if their evaluation settings or datasets differ.

10. Report Output

Recommended report structure:

"reports/evaluation/"

- "summary.json"
- "per_question_results.json"
- "failure_analysis.md"

The summary should include aggregate metrics and the number of successfully evaluated questions.

The per-question report should include:

- Question ID
- Generated answer
- Retrieved source pages
- Metric scores
- Metric reasons
- Pass/fail status

11. Limitations

- LLM-as-a-judge scores are estimates, not proof of factual correctness.
- Small datasets can produce unstable aggregate scores.
- Local judge models may produce inconsistent judgments.
- Human review remains necessary for important failures.
- Unanswerable questions require dedicated refusal checks.

12. Implementation Sequence

1. Preserve the existing string-matching evaluator as a baseline.
2. Capture retrieval contexts and generated answers.
3. Configure DeepEval with Ollama.
4. Implement the five metrics.
5. Add deterministic retrieval and abstention checks.
6. Save per-question and aggregate reports.
7. Compare the old and new evaluation outputs.
8. Document known limitations and acceptance results.

Official References

- DeepEval RAG Evaluation: https://deepeval.com/guides/guides-rag-evaluation
- Ollama Integration: https://deepeval.com/integrations/models/ollama
- Faithfulness: https://deepeval.com/docs/metrics-faithfulness
- Answer Relevancy: https://deepeval.com/docs/metrics-answer-relevancy
- Contextual Precision: https://deepeval.com/docs/metrics-contextual-precision
- Contextual Recall: https://deepeval.com/docs/metrics-contextual-recall
- Contextual Relevancy: https://deepeval.com/docs/metrics-contextual-relevanc
