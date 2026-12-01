Phase 08 — Final Comparative Experiment Analysis

1. Objective

Evaluate the impact of chunk configuration, footer stripping and embedding model selection on retrieval quality.

The final comparison covers:

- Baseline
- Experiment A: Footer stripping
- Experiment B: 500/100 chunks with MiniLM
- Experiment D: 750/150 chunks with MiniLM
- Experiment C: BGE embeddings with 750/150 chunks and footer stripping

The objective is to select a reproducible retrieval configuration using the same 18 answerable evaluation questions.

2. Experiment Configuration

Experiment| Chunk size| Overlap| Footer stripping| Embedding model
Baseline| 1000| 200| No| MiniLM baseline
A| 1000| 200| Yes| MiniLM baseline
B| 500| 100| Yes| all-MiniLM-L6-v2
D| 750| 150| Yes| all-MiniLM-L6-v2
C| 750| 150| Yes| BAAI/bge-small-en-v1.5

3. Comparative Results

Metric| Baseline| A| B| D| C
Q014 exact-answer chunk rank| 12| 5| 26| 18| 5
Q014 distance| 1.0115| 0.9967| 1.0993| 1.0750| 0.5596
Hit@5| Not reported| Not reported| 83.3%| 83.3%| 100%
Successful questions| Not reported| Not reported| 15/18| 15/18| 18/18

Note: Experiment C values are based on the reported results and still require verification against its committed JSON file.

4. Failure Analysis

Experiment B

Reported failures:

- Q001
- Q008
- Q012

Experiment D

Verified failures:

- Q001
- Q006
- Q008

Q012 was successful in Experiment D. Its expected page 16 appeared in the retrieved pages.

Experiment C

The reported result is 18 successful retrievals out of 18 answerable questions.

The reported improvements include:

- Q001: successful retrieval
- Q008: successful retrieval
- Q012: successful retrieval

The complete per-question JSON should be checked before declaring that every previous failure has been resolved across all configurations.

5. Q014 Exact-Answer Retrieval

The question asks whether Python strings are mutable.

Reported exact-answer chunk ranking:

Configuration| Rank
Baseline| 12
Experiment A| 5
Experiment B| 26
Experiment D| 18
Experiment C| 5

Experiment A and C both achieved rank 5.

Experiment C's reported ranking is a substantial improvement over B and D.

6. BGE Embedding Implementation

The reported BGE implementation uses:

- Model: "BAAI/bge-small-en-v1.5"
- Query prefix: "Represent this sentence for searching relevant passages: "
- Prefix applied to queries only
- Document passages embedded without the query prefix
- "normalize_embeddings=True"
- Cosine similarity for retrieval

These settings should be preserved and documented as part of the final configuration.

7. Findings

1. Footer stripping improved Q014 exact-answer ranking from 12 to 5 in Experiment A.
2. Smaller chunks alone did not improve overall Hit@5 in Experiment B.
3. Experiment D retained 83.3% Hit@5 and improved Q014 ranking compared with B.
4. Experiment C reportedly achieved 100% Hit@5, compared with 83.3% for B and D.
5. BGE with the 750/150 configuration is the strongest reported retrieval configuration.
6. The BGE result exceeds the project's proposed 90% Hit@5 acceptance target.

Distance values from different embedding models should not be treated as directly comparable confidence scores. Ranking and Hit@5 are more appropriate evidence for this comparison.

8. Final Recommendation

Recommended retrieval configuration: Experiment C

- Embedding model: "BAAI/bge-small-en-v1.5"
- Chunk size: 750
- Chunk overlap: 150
- Footer stripping: Enabled
- Query prefix: BGE-recommended query instruction
- Document prefix: None
- Embedding normalization: Enabled
- Similarity: Cosine

This is the recommended configuration based on the reported retrieval results.

Before treating it as a production release, verify the committed Experiment C JSON and run the complete evaluation pipeline with the final configuration.

9. Remaining Evaluation Work

Retrieval performance is not the same as complete RAG quality.

The next evaluation stage must measure:

- Faithfulness
- Answer relevancy
- Contextual precision
- Contextual recall
- Citation page accuracy
- Correct abstention on Q019 and Q020
- End-to-end response reliability

The 18 answerable questions should not be used as evidence of successful abstention. The two unanswerable questions need separate testing.

10. Limitations

- The answerable dataset contains only 18 questions.
- Experiment A does not report full-dataset Hit@5.
- Experiment C's raw JSON still requires verification.
- Retrieval Hit@5 does not prove generated-answer correctness.
- LLM-based evaluation scores are estimates and require human review.
- Results should be reproduced using the same dataset and settings.

11. Phase 08 Conclusion

The experiments show that embedding model selection had a larger reported impact on retrieval quality than the tested chunk-size changes.

Experiment C is the recommended retrieval configuration because it reportedly achieved 18/18 Hit@5, exceeding the project's 90% target.

The next milestone is to validate the BGE configuration through answer-quality, faithfulness, citation and abstention evaluation.

Source Files

- "experiments/experiment_a_footer_strip.json"
- "experiments/experiment_b_small_chunks.json"
- "experiments/experiment_d_750_150.json"
- "experiments/experiment_c_bge.json" — pending raw-file verification
