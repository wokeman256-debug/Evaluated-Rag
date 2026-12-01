Evaluated RAG System

An open-source, local-first Retrieval-Augmented Generation (RAG) system designed to answer questions from PDF documents, retrieve relevant evidence, and evaluate retrieval and answer quality.

Project Goals

- Answer questions using information from supplied PDF documents.
- Retrieve relevant document chunks with source-page metadata.
- Generate answers using a locally hosted language model.
- Evaluate retrieval quality and answer reliability.
- Support unanswerable questions without inventing information.
- Keep the core workflow open-source and local-first.

Features

- PDF ingestion and text extraction
- Text chunking and preprocessing
- Local semantic embeddings
- Vector database retrieval
- Local LLM-based answer generation
- Source and page metadata
- Retrieval and answer evaluation
- Streamlit user interface

Technology Stack

Component| Technology
Language| Python
PDF extraction| PyPDF
Embeddings| Sentence Transformers
Vector database| ChromaDB
Local LLM runtime| Ollama
Evaluation| DeepEval (planned evaluation integration)
Interface| Streamlit

Project Structure

Evaluated-Rag/
├── docs/
│   ├── evaluation_plan.md
│   └── phase08_analysis.md
├── experiments/
├── tests/
├── app.py
├── ingest.py
├── build_db.py
├── retrieval.py
├── generation.py
├── evaluate.py
├── check_env.py
├── requirements.txt
└── README.md

Requirements

- Python 3.11 or later
- Ollama installed and running
- Git
- Required Python packages from "requirements.txt"

Installation

Clone the repository:

git clone https://github.com/wokeman256-debug/Evaluated-Rag.git
cd Evaluated-Rag

Create and activate a virtual environment:

python -m venv .venv

Windows:

.venv\Scripts\activate

Linux/macOS:

source .venv/bin/activate

Install dependencies:

pip install -r requirements.txt

Local Language Model

Install Ollama and download the configured model:

ollama pull qwen3.5:4b

Make sure Ollama is running before using the generation pipeline.

Running the Project

The repository includes separate modules for the RAG workflow:

Module| Responsibility
"check_env.py"| Check environment configuration
"ingest.py"| Extract PDF content
"build_db.py"| Build the vector database
"retrieval.py"| Retrieve relevant document chunks
"generation.py"| Generate answers
"evaluate.py"| Evaluate system performance
"app.py"| Streamlit application

Run the environment check:

python check_env.py

Run the Streamlit interface:

streamlit run app.py

Run other modules according to their current command-line interfaces and required arguments.

Evaluation

The project uses an evaluation dataset stored in:

"tests/evaluation_dataset.json"

The dataset currently contains 20 questions:

- 18 answerable questions
- 2 unanswerable questions

The evaluation plan covers:

- Faithfulness
- Answer relevancy
- Contextual precision
- Contextual recall
- Contextual relevancy
- Hit@1, Hit@3 and Hit@5
- Mean Reciprocal Rank (MRR)
- Citation and source-page accuracy
- Correct abstention on unanswerable questions

DeepEval integration with a local Ollama judge is documented in:

"docs/evaluation_plan.md"

Experiments

Retrieval experiments and their JSON results are stored in:

"experiments/"

Current documented experiments:

- Experiment A: Footer stripping
- Experiment B: 500/100 chunk configuration
- Experiment D: 750/150 chunk configuration

Comparative findings are available in:

"docs/phase08_analysis.md"

Experiment C is planned and its results will be added after completion.

Reproducibility

For meaningful comparisons, keep the following consistent:

- Evaluation dataset
- Retrieval settings
- Embedding and generation model versions
- Top-k value
- Evaluation configuration

Record experiment settings and results in the corresponding experiment JSON files.

Limitations

- Retrieval quality depends on document structure and chunking.
- Local language models may produce inaccurate or unsupported answers.
- LLM-based evaluation scores are estimates and should be reviewed.
- Evaluation results depend on dataset coverage and quality.

Contributing

Contributions are welcome. Please document changes, preserve reproducible experiment settings, and include evaluation evidence when changing retrieval or generation behavior.

License

An open-source license should be added to the repository before the project is formally distributed.
