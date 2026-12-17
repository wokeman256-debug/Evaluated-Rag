Evaluated RAG System

An open-source, local-first Retrieval-Augmented Generation (RAG) system designed to answer questions from PDF documents using semantic search, local language models, and retrieval evaluation.

The project focuses on building a reproducible RAG pipeline that retrieves relevant document passages, generates context-grounded answers, and evaluates retrieval performance.

Project Goals

- Answer questions using information from uploaded PDF documents.
- Retrieve relevant document chunks with semantic search.
- Generate answers using a locally running language model.
- Provide source-page references for generated answers.
- Support unanswerable questions through abstention.
- Evaluate retrieval quality using a reproducible evaluation dataset.
- Keep the system open-source and locally runnable without paid API keys.

Features

- PDF ingestion and text extraction.
- Page-aware document chunking.
- Repeated footer stripping during ingestion.
- Local semantic embeddings using Sentence Transformers.
- Persistent vector storage with ChromaDB.
- BGE-based semantic retrieval.
- Local LLM answer generation through Ollama.
- Source-page references.
- Streamlit chat interface.
- Retrieval evaluation and experiment comparison.
- Separate DeepEval integration for metric-based evaluation experiments.

Technology Stack

Component| Technology
Programming language| Python
PDF extraction| PyPDF
Text chunking| LangChain Text Splitters
Embedding model| BAAI/bge-small-en-v1.5
Vector database| ChromaDB
Local LLM runtime| Ollama
Generation model| qwen3.5:4b
User interface| Streamlit
Evaluation| Custom evaluation scripts, DeepEval integration

Project Architecture

The main RAG pipeline follows this sequence:

1. PDF Ingestion: Extract text and page metadata from the source PDF.
2. Chunking: Split extracted text into manageable chunks.
3. Embedding: Convert document chunks into vector representations.
4. Vector Storage: Store embeddings, text, and metadata in ChromaDB.
5. Retrieval: Embed the user's question and retrieve relevant chunks.
6. Generation: Pass retrieved context to the local language model.
7. Response: Return a context-grounded answer with source-page references.

Project Structure

Evaluated-Rag/
│
├── docs/
│   ├── user_guide.md
│   ├── demo_script.md
│   ├── known_limitations.md
│   ├── evaluation_plan.md
│   └── phase08_analysis.md
│
├── experiments/
│   ├── experiment_a_footer_strip.json
│   ├── experiment_b_small_chunks.json
│   ├── experiment_c_bge.json
│   ├── experiment_d_750_150.json
│   ├── eval_results.json
│   ├── eval_results_top_k3.json
│   ├── eval_results_top_k5.json
│   ├── deepeval_results.json
│   └── deepeval_summary.json
│
├── tests/
│   ├── data/
│   │   └── Python_tutorial.pdf
│   └── evaluation_dataset.json
│
├── ingest.py
├── build_db.py
├── retrieval.py
├── generation.py
├── evaluate.py
├── deepeval_runner.py
├── app.py
├── check_env.py
├── requirements.txt
└── README.md

Requirements

- Python 3.11 or newer.
- Git.
- Ollama.
- Sufficient memory and storage for the embedding model, vector database, and local LLM.
- The source PDF placed at "tests/data/Python_tutorial.pdf".

Installation

1. Clone the repository

git clone https://github.com/wokeman256-debug/Evaluated-Rag.git

cd Evaluated-Rag

2. Create a virtual environment

Windows:

python -m venv venv
venv\Scripts\activate

Linux / macOS:

python3 -m venv venv
source venv/bin/activate

3. Install dependencies

pip install -r requirements.txt

4. Install and configure Ollama

Install Ollama from:

https://ollama.com/

Download the configured generation model:

ollama pull qwen3.5:4b

Make sure Ollama is running before starting the application.

Running the Project

Run the following commands from the repository root, in the specified order.

Step 1: Check the environment

python check_env.py

Step 2: Ingest the PDF

python ingest.py

This extracts PDF text, preserves page metadata, strips the repeated footer, and creates document chunks.

Step 3: Build the vector database

python build_db.py

This generates BGE embeddings and stores the document chunks in the persistent ChromaDB collection named "experiment_c".

Step 4: Launch the application

streamlit run app.py

Open the local URL displayed by Streamlit in your browser.

Important: Run ingestion and database building before launching the application. The retrieval pipeline expects the "experiment_c" collection to exist.

For detailed setup and troubleshooting instructions, see the "User Guide" (docs/user_guide.md).

Retrieval Configuration

The reported production retrieval configuration is:

Parameter| Configuration
Embedding model| BAAI/bge-small-en-v1.5
Chunk size| 750
Chunk overlap| 150
Footer stripping| Enabled
Query prefix| Represent this sentence for searching relevant passages:
Query normalization| Enabled
Vector database| ChromaDB
Collection| experiment_c
Retrieval top-k| 5

The document embeddings and query embeddings must use the same embedding model and compatible preprocessing.

Evaluation

The project includes a 20-question evaluation dataset:

- 18 answerable questions.
- 2 unanswerable questions.

The retrieval evaluation checks whether the expected source pages appear among the retrieved results.

Experiment C — Reported Retrieval Result

<badge>18/18 Hit@5</badge>

The reported result after rebuilding the vector database was:

Metric| Result
Answerable questions| 18
Retrieval hits at top 5| 18
Hit@5| 100%

This result applies to the current evaluation dataset and configuration. It does not establish perfect retrieval performance on other documents or datasets.

Evaluation Experiments

The repository contains four retrieval experiments:

- Experiment A: Footer stripping.
- Experiment B: Smaller chunks (500/100).
- Experiment C: BGE embeddings with 750/150 chunks.
- Experiment D: 750/150 chunks with the MiniLM embedding model.

Detailed comparisons are available in "Phase 08 Analysis" (docs/phase08_analysis.md).

DeepEval Integration

A separate "deepeval_runner.py" is included for metric-based evaluation experiments.

The initial Stage 1 smoke test reported:

- Question: Q001.
- Metric: Faithfulness.
- Score: 1.000.
- Execution time: approximately 69 minutes using the qwen3.5:4b local judge.

This demonstrates that the initial evaluation pipeline executed, but the runtime is a significant performance limitation. Full DeepEval evaluation across all questions and metrics should not be considered completed.

See the "Evaluation Plan" (docs/evaluation_plan.md) for the intended evaluation methodology.

Documentation

- "User Guide" (docs/user_guide.md) — Installation, setup, ingestion, database building, and application usage.
- "Demo Script" (docs/demo_script.md) — Step-by-step project demonstration.
- "Known Limitations" (docs/known_limitations.md) — Current limitations and known issues.
- "Evaluation Plan" (docs/evaluation_plan.md) — Evaluation methodology, metrics, and future evaluation work.
- "Phase 08 Analysis" (docs/phase08_analysis.md) — Retrieval experiments, comparisons, and findings.

Known Limitations

- Retrieval performance has been evaluated on a small, document-specific dataset.
- Hit@5 measures retrieval coverage, not generated-answer correctness.
- Local language model performance depends on available hardware.
- The initial DeepEval judge configuration is extremely slow on the tested hardware.
- LLM-as-a-judge scores require careful interpretation and human review.
- Source-page retrieval does not independently prove that every generated claim is supported.
- Broader testing across multiple PDFs and document types is still needed.

See "Known Limitations" (docs/known_limitations.md) for additional details.

Reproducibility

For meaningful experiment comparisons, keep the following consistent and record any changes:

- Evaluation dataset.
- Source PDF.
- Embedding model.
- Chunk size and overlap.
- Footer-stripping configuration.
- Query preprocessing.
- Retrieval top-k.
- Generation model.
- Evaluation configuration.

Experiment configurations and results are stored in the "experiments/" directory.

Contributing

Contributions are welcome.

When contributing:

1. Keep changes focused and reproducible.
2. Document changes to retrieval or generation configurations.
3. Preserve evaluation dataset consistency.
4. Include relevant experiment results when changing retrieval behavior.
5. Document known limitations and regression findings.

License

An open-source license should be added to the repository before the project is formally distributed. Until a license file is present, reuse and redistribution permissions are not explicitly granted.
