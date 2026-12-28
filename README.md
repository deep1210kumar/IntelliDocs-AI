# IntelliDocs AI – Multimodal Document Intelligence System

An AI-powered document intelligence assistant that allows users to upload PDF documents and images and ask questions using natural language. Built with Dynamic Retrieval-Augmented Generation (RAG), LangChain, ChromaDB, Groq and Streamlit.

## 🚀 Live Demo

[Try IntelliDocs AI](https://intellidocs-ai-5wtlzyonp2dambugpnluuf.streamlit.app/)

## 📌 Overview

IntelliDocs AI is designed to make document analysis easier and faster. Users can upload their own PDF files or images and interact with the content through a conversational AI interface.

The system extracts text from PDFs, uses AI-powered image understanding for uploaded images, converts the extracted content into embeddings, and stores them in ChromaDB for semantic retrieval.

When a user asks a question, the system retrieves relevant information from the currently uploaded documents and generates a context-aware response using a Large Language Model (LLM).

## ✨ Key Features

- **Dynamic Document Upload:** Upload PDF documents and images at runtime.
- **PDF Text Extraction:** Extract text and page-level information from PDF files.
- **Image Understanding:** Analyze uploaded images using a vision-capable AI model.
- **Semantic Search:** Retrieve relevant document content using vector embeddings.
- **Context-Aware Question Answering:** Generate answers based on uploaded document content.
- **Session-Based Document Isolation:** Prevent information from previous upload sessions from mixing with the current documents.
- **Interactive Chat Interface:** Ask questions and receive AI-generated responses.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| LangChain | RAG pipeline and LLM integration |
| ChromaDB | Vector database |
| HuggingFace | Text embedding model |
| Groq | LLM and image understanding integration |
| PyPDF | PDF text extraction |
| Pillow (PIL) | Image processing |
| LangGraph | Agent workflow support |

## 🧠 How It Works

1. **Document Upload:** The user uploads PDF files or images through the Streamlit interface.
2. **Content Extraction:** Text is extracted from PDFs, while images are processed using an AI vision model.
3. **Text Chunking:** Extracted content is divided into smaller chunks.
4. **Embedding Generation:** HuggingFace converts the chunks into vector embeddings.
5. **Vector Storage:** Embeddings and metadata are stored in ChromaDB.
6. **Semantic Retrieval:** When the user asks a question, relevant chunks are retrieved from the current upload session.
7. **Answer Generation:** Groq LLM generates a response using the retrieved document context.

## 🏗️ Project Structure

```text
IntelliDocs-AI/
│
├── app.py
├── requirements.txt
├── .gitignore
│
├── utils/
│   ├── agent.py
│   ├── document_processor.py
│   └── vector_store.py
│
├── uploads/          # Created at runtime
│   ├── pdfs/
│   └── images/
│
└── database/         # ChromaDB storage
    └── chroma_db/
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/deep1210kumar/IntelliDocs-AI.git
```

### 2. Navigate to the project directory

```bash
cd IntelliDocs-AI
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure the Groq API Key

Create a `.env` file in the project root directory:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace the placeholder with your actual Groq API key.

### 7. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🔐 Environment Variables

| Variable | Description |
|---|---|
| GROQ_API_KEY | API key required for Groq model access |

**Note:** Never upload your `.env` file or expose your API key publicly.

## 🎯 Use Cases

- Resume analysis
- Document question answering
- Information extraction from PDFs
- Image-based document understanding
- Research and study material analysis

## 🔮 Future Improvements

- Support for additional document formats.
- Improved table and chart understanding.
- Document summarization.
- Enhanced conversational memory controls.
- More advanced agent-based workflows.

## 👨‍💻 Author

**Deepu Shah**

GitHub: [deep1210kumar](https://github.com/deep1210kumar)

---

⭐ If you find this project useful, consider giving it a star!
