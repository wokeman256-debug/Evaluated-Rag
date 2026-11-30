Phase 08 — Experiment Analysis

1. Objective

Compare the available retrieval experiments to understand how chunk size and footer stripping affect retrieval quality.

The analysis covers:

- Baseline retrieval performance where reported
- Experiment A: footer stripping
- Experiment B: 500/100 chunks
- Experiment D: 750/150 chunks
- Q014 exact-answer retrieval
- Dataset-level Hit@5 performance

Experiment C (BGE embeddings) is not included because its results are still pending.

2. Experiment Configuration

Experiment| Chunk size| Overlap| Footer stripping| Embedding model
Baseline| 1000| 200| No| Not specified in A report
A| 1000| 200| Yes| Not specified in A report
B| 500| 100| Yes| all-MiniLM-L6-v2
D| 750| 150| Yes| all-MiniLM-L6-v2

3. Results

Metric| Baseline| A| B| D
Q014 exact-answer chunk rank| 12| 5| 26| 18
Q014 distance| 1.0115| 0.9967| 1.0993| 1.0750
Hit@5| Not reported| Not reported| 83.3%| 83.3%

Experiment A improved Q014 exact-answer chunk ranking from 12 to 5 after footer stripping.

Experiment B achieved 15 hits out of 18 answerable questions.

Experiment D also achieved 15 hits out of 18 answerable questions.

4. Failure Analysis

Experiment B

Failed questions:

- Q001
- Q008
- Q012

Experiment D

Failed questions:

- Q001
- Q006
- Q008

D improved Q012 compared with B, but Q006 became a failure.

Both experiments failed Q001 and Q008. These questions should receive additional retrieval investigation.

5. Q014 Retrieval Analysis

The target question asks whether Python strings are mutable.

The exact answer chunk ranking was:

- Baseline: rank 12
- Experiment A: rank 5
- Experiment B: rank 26
- Experiment D: rank 18

Experiment A produced the strongest exact-answer ranking for Q014 among the reported configurations.

B and D both retrieved page 20 within their top five page results, but their exact answer chunks ranked lower. This distinction matters: retrieving the correct page does not necessarily mean retrieving the complete, useful evidence chunk.

6. Findings

1. Footer stripping improved the Q014 exact-answer chunk rank in Experiment A.
2. Smaller chunks in Experiment B did not improve Q014 exact-answer ranking.
3. Experiment D achieved the same reported Hit@5 as B while improving Q014 exact-answer rank from 26 to 18.
4. B and D have different failure cases despite having identical aggregate Hit@5.
5. Q001 and Q008 remain unresolved in both B and D.

7. Current Recommendation

Keep Experiment D as a candidate configuration for further comparison, not as the confirmed overall winner.

Keep Experiment A as the strongest reported Q014 reference.

A complete comparison is not yet possible because Experiment A does not report full-dataset Hit@5 in its JSON file.

Do not declare a final winner until Experiment C has been evaluated using the same dataset and comparable settings.

8. Next Steps

1. Run Experiment C using BGE embeddings.
2. Record its configuration, chunk count, Q014 exact-answer rank and distance.
3. Calculate Hit@5 across the same 18 answerable questions.
4. Compare its per-question failures against B and D.
5. Investigate Q001 and Q008.
6. Report the final recommendation using both aggregate metrics and per-question evidence.

9. Limitations

- Experiment A contains only a focused Q014 comparison, not full-dataset retrieval results.
- B and D report retrieval metrics, not answer-generation quality.
- Hit@5 alone does not measure answer faithfulness or citation correctness.
- Results should be reproduced with consistent dataset and evaluation settings before selecting a final configuration.

Source Files

- "experiments/experiment_a_footer_strip.json"
- "experiments/experiment_b_small_chunks.json"
- "experiments/experiment_d_750_150.json"
