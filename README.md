# AI-Powered Intelligent Document Management System Using LLM and RAG

## Project Overview

The AI-Powered Intelligent Document Management System is a web-based
application designed to simplify document storage, organization,
searching and information retrieval using Artificial Intelligence.

The system integrates document management with a Retrieval-Augmented
Generation (RAG) chatbot powered by a locally running Large Language
Model (LLM).

Users can upload documents, organize files, extract text, search for
information and interact with their documents through natural language
questions within a unified dashboard.

This project was implemented as part of individual industrial training
at Bharat Heavy Electricals Limited (BHEL).

## Objectives

- Provide a centralized document management platform.
- Automate text extraction using Optical Character Recognition (OCR).
- Organize and retrieve documents efficiently.
- Implement semantic search using vector embeddings.
- Generate context-based answers using LLM and RAG.
- Integrate document management and an AI chatbot into one interface.
- Reduce dependence on paid cloud-based AI services.

## Features

### Document Management

- Document upload and storage
- Document preview and download
- Document editing and deletion
- Full-text search
- Optical Character Recognition (OCR)
- Tags and categorization
- Correspondent management
- Document type management
- Storage path management
- Custom fields
- Saved views
- Document sharing links
- Configurable workflows
- OCR templates
- Email integration
- Dashboard statistics
- User authentication

### AI Chatbot

- Natural language question answering
- Document-based information retrieval
- Retrieval-Augmented Generation (RAG)
- Semantic search
- Text chunking and vector embeddings
- Vector database integration
- Local LLM-based response generation
- Retrieved document references
- Document indexing and refreshing
- Integrated chatbot interface
- Context-based document summarization

## Technology Stack

| Component | Technology |
|-----------|------------|
| Programming Language | Python, TypeScript, JavaScript |
| Frontend | Angular, HTML, CSS |
| Backend | Django |
| Database | PostgreSQL |
| Document Processing | Tesseract OCR |
| AI Framework | LangChain |
| Large Language Model | Llama 3.2 (3B) |
| Embedding Model | Nomic Embed Text |
| Vector Database | ChromaDB |
| Model Runtime | Ollama |
| Chatbot Interface | Streamlit |
| Communication | REST API |
| Containerization | Docker, Docker Compose |
| Development Environment | Visual Studio Code |
| Version Control | Git and GitHub |

## System Architecture

```mermaid
flowchart TD
    A[User] --> B[Document Manager Dashboard]
    B --> C[Document Management]
    B --> D[AI Chatbot]
    C --> E[OCR and Text Extraction]
    E --> F[Document Storage]
    F -->|REST API| G[Python RAG Pipeline]
    D --> G
    G --> H[Nomic Embedding Model]
    H --> I[ChromaDB Vector Database]
    I --> J[Relevant Context Retrieval]
    J --> K[Ollama and Llama 3.2]
    K --> L[Generated Answer and Sources]
```

## Working Methodology

1. The user uploads documents through the dashboard.
2. OCR and text extraction convert document content into
   machine-readable text.
3. Documents and their metadata are stored in the repository.
4. The AI module retrieves extracted text through the REST API.
5. The text is divided into smaller overlapping chunks.
6. The Nomic embedding model converts the chunks into vectors.
7. The vectors are stored in ChromaDB.
8. The user asks a question through the AI chatbot.
9. Relevant document chunks are retrieved using semantic search.
10. The retrieved context is passed to the Llama language model.
11. The generated answer is displayed along with retrieved
    document references.

## AI Concepts Used

### Large Language Models (LLM)

Llama 3.2 is used to understand natural language questions and
generate meaningful responses based on retrieved document content.

### Retrieval-Augmented Generation (RAG)

RAG retrieves relevant information from uploaded documents before
passing it to the language model for response generation.

### Optical Character Recognition (OCR)

OCR converts scanned documents and images into machine-readable
text, enabling document searching and information extraction.

### Vector Embeddings

The Nomic embedding model converts textual information into
numerical vectors for semantic similarity comparison.

### Vector Database

ChromaDB stores document embeddings and retrieves relevant text
chunks according to the user's question.

## Prerequisites

Install the following software before executing the project:

- Python
- Docker Desktop
- Ollama
- Git (optional)
- Visual Studio Code (optional)

An internet connection is required for the initial download of
software, Docker images and AI models.

## Installation and Setup

### Step 1: Download the AI Models

Open PowerShell and execute:

```powershell
ollama pull llama3.2:3b
ollama pull nomic-embed-text
```

Ensure Ollama is running.

### Step 2: Configure Document Management

Open Docker Desktop.

Navigate to the project directory and execute:

```powershell
cd docker/compose
```

Create a `docker-compose.env` file using the provided example,
if available, and configure a unique `PAPERLESS_SECRET_KEY`.

Generate a secure key using:

```powershell
python -c "import secrets; print(secrets.token_urlsafe(64))"
```

Store the generated key privately in the configuration file.

Start the application:

```powershell
docker compose -f docker-compose.yml -f ai-chat.override.yml up -d
```

Open the application at:

http://localhost:8000

For a fresh installation, create an administrator account before
accessing the dashboard.

### Step 3: Configure the AI Chatbot

Open another terminal from the project root.

```powershell
cd ai-chatbot
```

Create a Python virtual environment:

```powershell
python -m venv venv
```

Install the required packages:

```powershell
.\venv\Scripts\python.exe -m pip install requests python-dotenv langchain-ollama chromadb streamlit
```

Create a private `.env` file inside the `ai-chatbot` folder:

```env
PAPERLESS_URL=http://localhost:8000
PAPERLESS_TOKEN=YOUR_LOCAL_API_TOKEN
```

Replace the placeholder with a token generated from your own
document management account.

Do not publish private API tokens or secret keys.

### Step 4: Start the AI Chatbot

```powershell
.\venv\Scripts\python.exe -m streamlit run app.py --server.address localhost
```

The chatbot runs at:

http://localhost:8501

### Step 5: Access the Integrated Application

1. Open http://localhost:8000
2. Log in to the Document Manager.
3. Upload a sample document.
4. Wait for document processing to complete.
5. Click AI Chat.
6. Select Index / Refresh Documents.
7. Ask questions related to the uploaded documents.
8. View the generated response and retrieved document references.

## Project Structure

```text
AI-Document-Manager/
│
├── ai-chatbot/
│   ├── app.py
│   ├── rag.py
│   └── AI integration files
│
├── docker/
│   └── compose/
│
├── src/
│   └── Backend source code
│
├── src-ui/
│   └── Frontend source code
│
├── README.md
├── LICENSE
└── .gitignore
```

## Advantages

- Centralized document organization
- Reduced manual searching and reading effort
- AI-assisted information retrieval
- User-friendly integrated dashboard
- Local AI model execution
- No paid external LLM API required
- Source-linked AI responses
- Improved accessibility of document information
- Reduced dependence on cloud-based inference services

## Applications

- Industrial document management
- Corporate knowledge management
- Technical documentation retrieval
- Educational institutions
- Student study materials
- Research document analysis
- Personal document organization

## Individual Project Contribution

This project was implemented as an individual industrial training
project focusing on Generative AI, intelligent document retrieval
and AI-assisted document management.

### Technical Contributions

- Designing the integrated document management and AI architecture.
- Implementing the Python-based RAG pipeline.
- Integrating Llama 3.2 for local language model inference.
- Implementing text chunking and semantic retrieval.
- Generating vector embeddings using Nomic Embed Text.
- Integrating ChromaDB for vector storage and similarity search.
- Developing an interactive AI chatbot using Streamlit.
- Establishing REST API communication between application modules.
- Customizing the application dashboard and branding.
- Integrating the AI chatbot within the main dashboard.
- Configuring application deployment using Docker.
- Performing functional testing, debugging and troubleshooting.
- Preparing project documentation and execution guidelines.

The individual implementation extends an existing open-source
document management foundation through custom AI integration,
retrieval functionality and interface enhancements.

## Limitations

- AI-generated responses may occasionally contain inaccuracies.
- Response speed depends on available system resources.
- Document indexing requires refreshing when new content is added.
- The current vector index is temporary.
- The current implementation is designed as a local prototype.

## Future Scope

- Automatic document indexing
- Persistent vector database
- Intelligent document classification
- Multilingual chatbot support
- Advanced document summarization
- Improved retrieval and answer accuracy
- Secure multi-user AI access
- Enterprise-level integration
- Cloud-based deployment
- Advanced AI-powered document analytics

## Conclusion

The AI-Powered Intelligent Document Management System demonstrates
the practical integration of traditional document management with
modern Generative AI technologies.

By combining OCR, Large Language Models, Retrieval-Augmented
Generation, vector embeddings and semantic search, the system
provides an interactive environment for organizing documents and
retrieving information through natural language conversations.

## Project Developer

**Name:** Gugulothu Nandini

**Degree:** Bachelor of Technology (B.Tech)

**Department:** Computer Science Engineering (CSE)

**Organization:** Bharat Heavy Electricals Limited (BHEL)

**Project Type:** Individual Industrial Training Project

**Domain:** Artificial Intelligence and Generative AI

**Academic Year:** 2026-2027

## License

See the LICENSE file and third-party notices for licensing information.
