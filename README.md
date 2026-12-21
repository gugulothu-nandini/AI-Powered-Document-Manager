# AI-Powered Intelligent Document Management System Using LLM and RAG

## Project Overview

The AI-Powered Intelligent Document Management System is a web-based
application designed to simplify document storage, organization,
searching and information retrieval using Artificial Intelligence.

The system combines traditional document management with a
Retrieval-Augmented Generation (RAG) chatbot powered by a locally
running Large Language Model (LLM).

Users can upload documents, organize files, extract text, search for
information and interact with their documents through natural language
questions within a single dashboard.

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
- Manual document indexing and refreshing
- Integrated chatbot interface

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

## System Architecture

User
  |
  v
Document Manager Dashboard
  |
  +-------------------------------+
  |                               |
  v                               v
Document Management            AI Chatbot
  |                               |
  v                               v
OCR and Text Extraction        Python RAG Pipeline
  |                               |
  v                               v
Document Storage               ChromaDB Vector Database
  |                               |
  +------ REST API -------------->|
                                  |
                                  v
                           Ollama + Llama 3.2
                                  |
                                  v
                         Answer + Source References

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

## Prerequisites

Install the following software before executing the project:

- Python
- Docker Desktop
- Ollama
- Git (optional)
- Visual Studio Code (optional)

An internet connection is required for the initial download
of software, Docker images and AI models.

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

Navigate to the project directory and then to:

```powershell
cd docker/compose
```

Configure a unique PAPERLESS_SECRET_KEY in docker-compose.env.

Start the application:

```powershell
docker compose -f docker-compose.yml -f ai-chat.override.yml up -d
```

Open the following URL:

http://localhost:8000

For a fresh installation, create an administrator account
using the document management application's setup procedure.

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

Create a private .env file inside the ai-chatbot folder:

```env
PAPERLESS_URL=http://localhost:8000
PAPERLESS_TOKEN=YOUR_LOCAL_API_TOKEN
```

Replace YOUR_LOCAL_API_TOKEN with a token generated from
your own document management account.

Do not share your private API token or secret key.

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

## Advantages

- Centralized document organization
- Reduced manual searching and reading effort
- AI-assisted information retrieval
- User-friendly integrated dashboard
- Local AI model execution
- No paid external LLM API required
- Source-linked AI responses

## Applications

- Educational institutions
- Student study materials
- Office document management
- Personal document organization
- Research document retrieval
- Internal organizational knowledge bases

## Limitations

- AI responses may occasionally contain inaccuracies.
- Response speed depends on available system resources.
- The document index must be refreshed when necessary.
- The current implementation is a local, single-admin prototype.

## Future Scope

- Automatic document indexing
- Persistent vector database
- AI-based automatic document classification
- Multilingual chatbot support
- Document summarization
- Improved answer accuracy and source citations
- Multi-user AI access with appropriate authorization
- Cloud deployment with additional security controls

## Individual Project Contribution

The individual contribution includes configuring the document
management platform, implementing the Python-based RAG pipeline,
integrating local LLMs and embeddings, developing the AI chatbot,
customizing the dashboard and combining document management
with conversational AI.

## Acknowledgements and License

The document management foundation uses the open-source
Paperless-ngx project:

https://github.com/paperless-ngx/paperless-ngx

The original open-source license and notices are retained.

## Project Developer

**Name:** Gugulothu Nandini

**Degree:** Bachelor of Technology (B.Tech)

**Department:** Computer Science Engineering

**Project Type:** BHEL Industrial Training Project

**Academic Year:** 2026-2027