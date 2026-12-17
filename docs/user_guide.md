Evaluated RAG System — User Guide

This guide explains how to install, configure, run, and troubleshoot the Evaluated RAG System locally.

1. Project Overview

The Evaluated RAG System is an open-source, local-first Retrieval-Augmented Generation (RAG) application that answers questions about PDF documents.

It retrieves relevant document chunks using semantic search and uses a locally running language model to generate answers grounded in the retrieved context.

The project focuses on:

- PDF text extraction and page-aware chunking.
- Semantic search using local embeddings.
- Persistent vector storage.
- Context-grounded answer generation.
- Source-page references.
- Retrieval evaluation and experiment comparison.
- Local execution without paid API keys.

2. Prerequisites

Before starting, make sure you have:

- Python 3.11 or later.
- Git.
- Ollama installed and running.
- Sufficient disk space for the embedding model, language model, and vector database.
- An internet connection for the initial installation and model downloads.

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
Evaluation framework| DeepEval

3. Clone the Repository

Open a terminal and run:

git clone https://github.com/wokeman256-debug/Evaluated-Rag.git
cd Evaluated-Rag

4. Create a Virtual Environment

Creating a virtual environment keeps project dependencies isolated from other Python projects.

Run:

python -m venv .venv

Activate the environment.

Windows:

.venv\Scripts\activate

macOS / Linux:

source .venv/bin/activate

After activation, use the Python and pip commands from this environment.

5. Install Dependencies

Upgrade pip:

python -m pip install --upgrade pip

Install the project's pinned dependencies:

python -m pip install -r requirements.txt

Dependency Files

The repository maintains two dependency files:

- "requirements.in" — Lists the 10 direct dependencies and compatible pinned versions.
- "requirements.txt" — Contains the resolved dependency lock file for reproducible installations.

Always use "requirements.txt" for the standard project installation.

Do not manually replace the lock file with an unreviewed dependency snapshot.

macOS Security Popup

On macOS Tahoe 26.4 or later, pasting the literal string "click==8.3.3" directly into Terminal may trigger a false-positive "Malware Detected, Paste Blocked" warning.

This warning is associated with a security-advisory signature match. It is not, by itself, evidence that the repository contains malware.

Install dependencies through the requirements file rather than manually pasting individual version pins into Terminal.

Clean Virtual Environment Fallback

If dependency resolution fails with "ResolutionTooDeepError", a clean environment can help isolate the installation problem.

This fallback is intended for macOS and Linux.

Create and activate a separate environment:

python -m venv /tmp/clean
source /tmp/clean/bin/activate

Upgrade pip:

python -m pip install --upgrade pip

Install the project's direct dependencies and compatibility pins:

python -m pip install \
  pypdf \
  sentence-transformers \
  chromadb \
  ollama \
  streamlit \
  "deepeval==4.3.7" \
  langchain-text-splitters \
  "click==8.3.3" \
  "huggingface-hub==1.16.1" \
  "transformers==5.13.1"

If installation succeeds, generate a separate dependency snapshot for inspection:

python -m pip freeze > /tmp/clean-requirements.txt

Review the generated file and verify dependency compatibility before proposing any changes to the repository's "requirements.in" or "requirements.txt".

Important: Do not overwrite the repository's existing "requirements.txt" directly with this fallback snapshot. A clean environment snapshot may contain additional transitive packages or different versions.

6. Configure Ollama

Download and install Ollama from:

https://ollama.com/

Make sure the Ollama service is running.

Download the configured language model:

ollama pull qwen3.5:4b

Verify that the model is available:

ollama list

The application uses this locally running model to generate answers from retrieved document context.

No paid API key is required for the configured local generation workflow.

7. Prepare the PDF Document

The current project uses the following predefined PDF:

tests/data/Python_tutorial.pdf

Make sure the file exists at this exact location before running the ingestion pipeline.

Current implementation limitation: The Streamlit interface does not currently provide PDF upload functionality. The application is configured around the predefined PDF document.

8. Run the PDF Ingestion Pipeline

The project uses separate scripts for document ingestion and vector database creation.

Step 1: Extract and Chunk the PDF

Run:

python ingest.py

The ingestion script:

- Loads the PDF using PyPDF.
- Extracts text page by page.
- Removes the configured repeated footer.
- Splits extracted text into chunks.
- Preserves source and page metadata.

Current Chunking Configuration

Setting| Value
Chunk size| 750
Chunk overlap| 150
Page numbering| 1-based

Step 2: Build the Vector Database

Run:

python build_db.py

The database-building pipeline:

- Loads and processes the PDF.
- Generates embeddings using "BAAI/bge-small-en-v1.5".
- Normalizes embeddings.
- Stores document chunks and metadata in ChromaDB.

Database Configuration

Setting| Value
Vector database| ChromaDB
Storage directory| "./chroma_db"
Collection| "experiment_c"
Embedding model| "BAAI/bge-small-en-v1.5"

The database is persistent and is reused by the retrieval pipeline.

Reference output: A verified rebuild of the supplied PDF produced 154 pages and 565 chunks. Actual output may differ if the source PDF or processing configuration changes.

9. Launch the Streamlit Application

After successfully building the vector database, run:

streamlit run app.py

Streamlit will display a local URL in the terminal.

Open that URL in your browser to access the application.

Keep the terminal and Ollama service running while using the application.

10. Using the Application

1. Open the Evaluated RAG System interface in your browser.
2. Enter a question about the Python Tutorial document.
3. Wait while the system retrieves relevant document chunks.
4. Read the generated answer.
5. Expand the View Sources section to inspect retrieved source-page references.

The application maintains conversation messages using Streamlit session state.

If the answer is not available in the retrieved context, the generation prompt instructs the model to respond:

«I don't know based on the provided document.»

This is a prompt-based abstention instruction. It should not be interpreted as a guarantee that the model will always abstain correctly.

11. Retrieval Configuration

The reported recommended retrieval configuration is:

Setting| Configuration
Embedding model| "BAAI/bge-small-en-v1.5"
Chunk size| 750
Chunk overlap| 150
Footer stripping| Enabled
Query instruction prefix| "Represent this sentence for searching relevant passages: "
Embedding normalization| Enabled
Default retrieval count| Top 5
Vector database| ChromaDB
Collection| "experiment_c"

The same embedding model and compatible preprocessing configuration must be used when building and querying the vector database.

Changing the embedding model or chunking configuration requires rebuilding the vector database before testing retrieval again.

12. Evaluation

The project includes a 20-question evaluation dataset:

tests/evaluation_dataset.json

The dataset contains:

- 18 answerable questions.
- 2 unanswerable questions.

Experiment C — Reported Retrieval Result

The reported Experiment C result after a fresh database rebuild was:

Metric| Result
Successful retrievals at Hit@5| 18/18
Hit@5 retrieval success| 100%

Hit@5 measures whether the expected evidence appears among the five retrieved results.

It does not establish that generated answers are always correct, faithful, or fully supported by the retrieved context.

Evaluation Reports

Experiment configurations and results are stored in:

experiments/

The repository contains retrieval experiment results and evaluation-related output files.

DeepEval Integration

A separate "deepeval_runner.py" is included for metric-based evaluation experiments.

The initial Stage 1 Faithfulness smoke test reported:

- Question: Q001.
- Metric: Faithfulness.
- Score: 1.000.
- Execution time: Approximately 69 minutes using the local "qwen3.5:4b" judge.

This demonstrates that the initial evaluation pipeline executed, but the runtime is a significant performance limitation.

Full DeepEval evaluation across all questions and metrics should not yet be considered a completed benchmark.

Refer to:

docs/evaluation_plan.md

for the intended evaluation methodology and planned metrics.

13. Troubleshooting

PDF File Not Found

Check that the PDF exists at:

tests/data/Python_tutorial.pdf

Also verify that you are running commands from the repository's root directory.

Ollama Connection Error

- Make sure Ollama is installed.
- Make sure the Ollama service is running.
- Check that the configured model is available:

ollama list

Model Not Found

Download the configured model:

ollama pull qwen3.5:4b

Missing Python Dependencies

Activate the project's virtual environment and run:

python -m pip install -r requirements.txt

Dependency Resolution Error

If installation fails with "ResolutionTooDeepError", refer to the Clean Virtual Environment Fallback in Section 5.

Retrieval or Collection Errors

- Make sure "build_db.py" completed successfully.
- Confirm that the ChromaDB storage directory exists.
- Check that the database-building and retrieval modules use the same embedding model and collection configuration.
- Rebuild the database if the embedding model or document-processing configuration has changed.

Slow Answer Generation

Answer-generation speed depends on available hardware, model size, and the number of retrieved chunks.

The local "qwen3.5:4b" model may respond slowly on systems with limited memory or processing resources.

14. Important Notes and Limitations

- The current implementation uses a predefined PDF document.
- PDF upload through the Streamlit interface is not implemented.
- The configured workflow uses locally running models.
- Retrieval performance and answer-generation quality are separate evaluation concerns.
- Hit@5 measures retrieval coverage, not answer correctness.
- The current retrieval benchmark uses a small, document-specific dataset.
- DeepEval judge execution may be extremely slow on limited hardware.
- LLM-as-a-judge scores require careful interpretation and human review.
- Retrieved source pages do not independently prove that every generated claim is supported.
- Broader testing across multiple PDFs and document types is still required.

For more details, see:

docs/known_limitations.md

15. Project Documentation

Additional project documentation is available in the "docs/" directory:

Document| Purpose
"docs/user_guide.md"| Installation, setup, ingestion, and application usage
"docs/demo_script.md"| Step-by-step project demonstration
"docs/known_limitations.md"| Current limitations and known issues
"docs/evaluation_plan.md"| Evaluation methodology and planned metrics
"docs/phase08_analysis.md"| Retrieval experiments, comparisons, and findings

16. Project Repository

GitHub:

https://github.com/wokeman256-debug/Evaluated-Rag

For bug reports, improvements, and contributions, use the repository's GitHub Issues and Pull Requests.

When contributing, keep changes reproducible, document configuration changes, preserve evaluation dataset consistency, and include relevant experiment results where appropriate.
