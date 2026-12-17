Evaluated RAG System — User Guide

This guide explains how to install, configure, and run the Evaluated RAG System locally.

1. Project Overview

The Evaluated RAG System is a local Retrieval-Augmented Generation (RAG) application that allows users to ask questions about a PDF document.

It retrieves relevant document chunks and uses a locally running language model to generate answers grounded in the retrieved context.

2. Prerequisites

Before starting, make sure you have:

- Python 3.11 or later.
- Git.
- Ollama installed and running.
- Sufficient disk space for the embedding model, language model, and vector database.

The project uses:

- BAAI/bge-small-en-v1.5 for embeddings.
- ChromaDB for vector storage.
- Ollama with qwen3.5:4b for answer generation.
- Streamlit for the user interface.
- PyPDF for PDF text extraction.

3. Clone the Repository

Open a terminal and run:

git clone https://github.com/wokeman256-debug/Evaluated-Rag.git
cd Evaluated-Rag

4. Create a Virtual Environment

Create an isolated Python environment:

python -m venv .venv

Activate it.

Windows:

.venv\Scripts\activate

macOS / Linux:

source .venv/bin/activate

5. Install Dependencies

After activating your virtual environment, install the project's pinned dependencies:

python -m pip install -r requirements.txt

The repository maintains two dependency files:

- "requirements.in": Lists the 10 direct dependencies and their compatible pinned versions.
- "requirements.txt": Contains the fully resolved dependency lock file for reproducible installations.

Always use "requirements.txt" when setting up the project.

macOS Security Popup

On macOS Tahoe 26.4 or later, pasting the literal string "click==8.3.3" directly into Terminal may trigger a false-positive "Malware Detected, Paste Blocked" warning.

This is a security-advisory signature match, not evidence that the repository contains malware.

Install dependencies through the requirements file instead of manually pasting the version pin into Terminal.

Clean Virtual Environment Fallback

If dependency resolution fails with "ResolutionTooDeepError", try creating a clean environment on macOS or Linux:

python -m venv /tmp/clean
source /tmp/clean/bin/activate

python -m pip install --upgrade pip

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

python -m pip freeze > requirements.txt

This generates a pinned dependency snapshot from the clean environment. Verify the resulting file before committing it.

6. Configure Ollama

Install Ollama from:

https://ollama.com/

Make sure Ollama is running.

Download the configured language model:

ollama pull qwen3.5:4b

The application uses this local model to generate answers from retrieved document context.

7. Prepare the PDF Document

The current project uses:

tests/data/Python_tutorial.pdf

Make sure the PDF exists at this exact location before running the ingestion pipeline.

The current implementation is configured for this document. The Streamlit interface does not currently provide PDF upload functionality.

8. Run the PDF Ingestion Pipeline

Step 1: Extract and Chunk the PDF

Run:

python ingest.py

This script:

- Loads the PDF using PyPDF.
- Extracts text page by page.
- Removes the configured repeated footer.
- Splits extracted text into chunks.
- Preserves source and page metadata.

Current chunking configuration:

Setting| Value
Chunk size| 750
Chunk overlap| 150
Page numbering| 1-based

Step 2: Build the Vector Database

Run:

python build_db.py

This script:

- Loads and chunks the PDF.
- Generates embeddings using "BAAI/bge-small-en-v1.5".
- Normalizes embeddings.
- Stores document chunks and metadata in ChromaDB.

Database configuration:

Setting| Value
Vector database| ChromaDB
Storage directory| "./chroma_db"
Collection| "experiment_c"
Embedding model| "BAAI/bge-small-en-v1.5"

The database is persistent and is reused by the retrieval pipeline.

Expected reference output: The verified rebuild of the supplied PDF produced 154 pages and 565 chunks. Actual output may vary if the source PDF changes.

9. Launch the Streamlit Application

After successfully building the database, run:

streamlit run app.py

Streamlit will provide a local URL in the terminal. Open that URL in your browser.

10. Using the Application

1. Open the Evaluated RAG System interface.
2. Enter a question about the Python Tutorial document.
3. Wait while the system retrieves relevant document chunks.
4. Read the generated answer.
5. Expand the View Sources section to inspect the retrieved source page numbers.

The application maintains conversation messages using Streamlit session state.

If the answer is not available in the retrieved context, the generation prompt instructs the model to respond:

"I don't know based on the provided document."

11. Retrieval Configuration

The current retrieval configuration uses:

- Embedding model: "BAAI/bge-small-en-v1.5".
- Query instruction prefix: "Represent this sentence for searching relevant passages: "
- Embedding normalization: enabled.
- Default retrieval count: top 5 in the answer-generation pipeline.

The same embedding model and compatible configuration must be used when building and querying the vector database.

12. Evaluation

The project includes a 20-question evaluation dataset:

tests/evaluation_dataset.json

It contains:

- 18 answerable questions.
- 2 unanswerable questions.

The verified Experiment C retrieval result after a fresh database rebuild was:

Metric| Result
Hit@5| 18/18
Retrieval success| 100%

Hit@5 measures whether expected evidence appears within the five retrieved results. It does not mean that generated answers are 100% accurate.

Evaluation reports and experiment results are stored in:

experiments/

DeepEval integration is under development. Its local Ollama judge has demonstrated very slow execution in the initial Faithfulness smoke test, so full evaluation metrics should not yet be considered a completed benchmark.

13. Troubleshooting

PDF file not found

Check that the file exists at:

tests/data/Python_tutorial.pdf

Ollama connection error

- Make sure Ollama is installed.
- Make sure the Ollama service is running.
- Confirm the configured model is available:

ollama list

Model not found

Download the configured model:

ollama pull qwen3.5:4b

Missing Python dependencies

Activate the virtual environment and run:

pip install -r requirements.txt

Retrieval or collection errors

Make sure "build_db.py" has completed successfully before launching the application.

The database-building and retrieval modules must use the same embedding model and collection configuration.

14. Important Notes

- This project currently uses a predefined PDF document.
- PDF upload through the Streamlit interface is not implemented.
- The application runs with locally configured models.
- Retrieval performance and answer-generation quality are separate evaluation concerns.
- DeepEval judge performance may be limited by local hardware and model inference speed.

15. Project Repository

GitHub:

https://github.com/wokeman256-debug/Evaluated-Rag

For issues, improvements, and contributions, use the repository's GitHub Issues and Pull Requests.
