Evaluated RAG System — Demo Script

1. Demo Objective

This demonstration shows how the Evaluated RAG System retrieves information from a PDF document and generates answers using a locally running language model.

The demo covers:

- Application startup.
- Asking questions about the PDF.
- Viewing generated answers.
- Inspecting retrieved source pages.
- Testing an unanswerable question.

2. Prerequisites

Before starting the demonstration, ensure that:

- Python dependencies are installed.
- Ollama is running.
- The "qwen3.5:4b" model is available.
- The PDF has been processed.
- The ChromaDB collection has been built successfully.

3. Start the Application

Run the following command:

streamlit run app.py

Open the local URL provided by Streamlit.

The Evaluated RAG System chat interface should appear.

4. Demonstration Steps

Step 1: Introduce the Application

Explain:

"This application uses Retrieval-Augmented Generation to answer questions using information retrieved from a PDF document."

Step 2: Ask a Basic Document Question

Enter:

What is the title and release version of the document?

Expected answer:

The document is titled Python Tutorial, Release 3.7.0.

Explain that the system retrieves relevant document chunks before generating its answer.

Step 3: Demonstrate a Technical Question

Enter:

What does the document say about Python strings being immutable?

Expected answer:

Python strings are immutable. Assigning a new value to an indexed position raises a TypeError.

Explain that the answer is generated from retrieved document context.

Step 4: Inspect Sources

Expand the View Sources section below the generated answer.

Show the retrieved page numbers.

Explain that source metadata helps users identify where relevant information was retrieved from.

Step 5: Test an Unanswerable Question

Enter:

Which JavaScript framework does this document recommend?

Expected behavior:

The generation prompt instructs the model to respond:

"I don't know based on the provided document."

Explain that the system is designed to avoid answering questions unsupported by the retrieved context.

Actual model behavior should be observed during the demonstration rather than assumed to be guaranteed.

5. Explain the Retrieval Pipeline

Briefly describe the workflow:

1. Extract text from the PDF.
2. Split the text into overlapping chunks.
3. Generate embeddings using BAAI/bge-small-en-v1.5.
4. Store chunks and metadata in ChromaDB.
5. Embed the user's question.
6. Retrieve the top 5 relevant chunks.
7. Generate an answer using the local Ollama model.

6. Show the Retrieval Evaluation Result

The verified Experiment C result after rebuilding the database:

Metric| Result
Answerable questions| 18
Successful Hit@5| 18
Hit@5 score| 100%

Important: Hit@5 measures retrieval success, not generated-answer accuracy.

7. Known Demonstration Limitations

- The current interface uses a predefined PDF.
- PDF upload through the interface is not implemented.
- Source display currently shows page numbers rather than full retrieved passages.
- DeepEval's local Ollama judge has demonstrated very slow execution in the initial smoke test.
- Retrieval performance and answer-generation quality must be evaluated separately.

8. Demo Conclusion

Conclude by explaining:

"The Evaluated RAG System demonstrates a local PDF-based question-answering pipeline with document retrieval, source-page metadata, and locally generated answers. Its retrieval performance is measured using a dedicated evaluation dataset, while further answer-quality evaluation remains under development."
