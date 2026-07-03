# PDF Question Answering Chatbot

This project is a simple document question-answering application built with **LangChain**, **Groq**, **ChromaDB**, and **Gradio**.

The application allows a user to upload a PDF, indexes its contents, and answers questions using only the information retrieved from that document. Instead of relying solely on the language model's knowledge, relevant sections of the uploaded document are retrieved and provided as context before generating a response.

---

## Features

- Upload a PDF document
- Automatic document indexing
- Semantic search using embeddings
- Context-aware responses
- Streaming answer generation
- Multi-turn conversation support
- Source citations with page numbers
- Restricts answers to information present in the uploaded document

---

## How it Works

### 1. Upload a PDF

The uploaded PDF is read using `PyPDFLoader`.

### 2. Chunking

The document is split into overlapping chunks using `RecursiveCharacterTextSplitter`.

- Chunk Size: **500**
- Chunk Overlap: **100**

This improves retrieval quality while preserving context.

### 3. Embedding Generation

Each chunk is converted into vector embeddings using the HuggingFace model:

```
all-MiniLM-L6-v2
```

### 4. Vector Storage

The generated embeddings are stored in a local Chroma database.

Whenever a different PDF is uploaded, the existing vector store is recreated so that retrieval always corresponds to the current document.

### 5. Retrieval

For every user query, the application retrieves the five most relevant document chunks using semantic similarity search.

### 6. Response Generation

The retrieved chunks are added to the prompt and sent to the Groq API.

The system prompt instructs the model to:

- answer only using the retrieved document context
- avoid hallucinations
- combine information from multiple chunks when necessary
- clearly state when the document does not contain enough information
- include source names and page numbers

---

## Technologies Used

- Python
- LangChain
- Groq API
- Gradio
- HuggingFace Embeddings
- ChromaDB

---

## Project Structure

```
week2-rag/
├── app.py
├── README.md
└── requirements.txt
```

---

## Installation

Install the required packages.

```bash
pip install -r requirements.txt
```

Create a `.env` file.

```
GROQ_API_KEY=your_api_key
```

Run the application.

```bash
python app.py
```

---

## Current Limitations

- Supports only one PDF at a time.
- Re-indexes the document whenever a new PDF is uploaded.
- Embeddings are generated on CPU.
- Does not persist multiple document collections.

---

## Future Improvements

- Support multiple PDFs
- Persistent vector collections
- Metadata filtering
- Hybrid retrieval
- Conversation memory
- Better citation formatting

---

## What I Learned

While building this project, I explored how a Retrieval-Augmented Generation (RAG) pipeline works in practice. I learned how to:

- Load and process PDF documents
- Split documents into overlapping chunks
- Generate embeddings using Sentence Transformers
- Store embeddings in ChromaDB
- Retrieve relevant context using semantic search
- Build a grounded question-answering system with LangChain and Groq
- Stream responses in a Gradio interface