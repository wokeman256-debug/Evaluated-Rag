Evaluated RAG System — Known Limitations

This document describes the current limitations of the Evaluated RAG System and areas that require further development.

1. PDF Input Limitations

- The current pipeline uses a predefined PDF file: "tests/data/Python_tutorial.pdf".
- The PDF path is configured in the ingestion module.
- PDF upload through the Streamlit interface is not currently implemented.
- Processing a different PDF may require changing the configured input path.

2. Retrieval Limitations

- Retrieval quality depends on the document content, chunking configuration, and embedding model.
- The current configuration uses BAAI/bge-small-en-v1.5 with 750-character chunks and 150-character overlap.
- The retrieval evaluation dataset contains only 20 questions.
- The reported 100% Hit@5 result applies to the 18 answerable questions in this dataset. It does not guarantee the same performance on other documents or questions.

3. Answer Generation Limitations

- The system uses the local Ollama model "qwen3.5:4b".
- Generated answers may contain inaccuracies or unsupported statements.
- The prompt instructs the model to answer only using the retrieved context, but this instruction does not guarantee perfect grounding.
- Retrieval success does not automatically mean the generated answer is correct.

4. Source Citation Limitations

- The application displays retrieved source page numbers.
- It does not currently provide a complete citation interface with highlighted supporting passages.
- Retrieved page numbers indicate where chunks were extracted, but users should still verify important information against the original document.

5. Evaluation Limitations

- The evaluation dataset currently contains 20 questions: 18 answerable and 2 unanswerable.
- A small dataset cannot represent every possible user question or document type.
- Hit@5 measures retrieval success, not answer correctness.
- Exact string matching is not sufficient for evaluating semantically correct paraphrased answers.

6. DeepEval Performance Limitations

DeepEval integration is under development.

The initial local Ollama Faithfulness smoke test produced:

Item| Result
Test question| Q001
Metric| Faithfulness
Score| 1.000
Execution time| Approximately 69 minutes

This demonstrates that the initial judge configuration is extremely slow on the tested hardware.

The result is from one question and one metric. It should not be interpreted as a completed evaluation of the entire system.

Further work is required to benchmark faster local judge models and complete the planned evaluation metrics.

7. Local Hardware Requirements

- Embedding model downloads and inference require local computing resources.
- Running Ollama and the language model may require significant RAM and processing power.
- Evaluation using a local LLM judge can be particularly time-consuming.
- Performance depends on the user's hardware and model configuration.

8. Future Improvements

Potential improvements include:

1. Add PDF upload support to the Streamlit interface.
2. Expand the evaluation dataset with more diverse questions and documents.
3. Improve source citations by displaying supporting text passages.
4. Integrate and benchmark DeepEval metrics with a practical local judge model.
5. Improve semantic answer evaluation beyond exact string matching.
6. Test retrieval and answer generation across multiple PDF documents.
7. Add more robust error handling and configuration management.

9. Final Note

The Evaluated RAG System is an ongoing open-source project.

Its current retrieval results are promising, but retrieval quality, answer correctness, citation reliability, and evaluation performance are separate aspects that require continued testing and improvement.
