# ADK Vertex AI RAG Platform 🚀

A production-oriented **Retrieval-Augmented Generation (RAG) platform** built with **Google Agent Development Kit (ADK)** and **Vertex AI RAG Engine**.

This project provides an intelligent agent-based platform capable of managing knowledge sources, ingesting documents, creating RAG corpora, and answering user queries using **Gemini LLMs with grounded retrieval**.

The platform combines:

* 🤖 Agent orchestration with Google ADK
* 📚 Enterprise knowledge retrieval with Vertex AI RAG Engine
* ☁️ Google Cloud Storage document management
* 🧠 Gemini-powered contextual generation
* 🔎 Semantic search with citations
* ⚙️ Modular and extensible architecture

## ✨ Features

* 🗂️ **Cloud Storage Management**

  * Create and manage Google Cloud Storage buckets
  * Upload and organize knowledge documents

* 📚 **Vertex AI RAG Corpus Management**

  * Create and manage RAG corpora
  * Import documents into retrieval pipelines
  * Perform semantic search over indexed knowledge

* 🤖 **AI Agent Interface**

  * Natural language interaction with the platform
  * ADK-powered tool execution
  * Intelligent workflow orchestration

* 🔍 **Grounded Generation**

  * Retrieve relevant context before generation
  * Reduce hallucinations
  * Improve answer reliability

* 🏗️ **Production-Oriented Design**

  * Modular architecture
  * Configurable components
  * Cloud-ready deployment approach

# 🏛️ Architecture

![ADK Vertex AI RAG Architecture](.Images/ADK-VertexAI-RAG-Architecture.png)

The platform follows an agent-based architecture:

```
User
 │
 ▼
ADK Agent Interface
 │
 ▼
Agent Development Kit (ADK)
 │
 ├── Storage Tools
 │      └── Google Cloud Storage
 │
 ├── RAG Tools
 │      └── Vertex AI RAG Engine
 │
 ▼
Gemini LLM
 │
 ▼
Grounded AI Response
```

## 🧩 Project Structure

```
adk-vertex-ai-rag-platform/

├── rag/
│   ├── __init__.py
│   │
│   ├── agent.py
│   │   └── Main RAG agent implementation
│   │
│   ├── config/
│   │   └── Project configuration
│   │
│   └── tools/
│       ├── corpus_tools.py
│       │   └── Vertex AI RAG corpus operations
│       │
│       └── storage_tools.py
│           └── Google Cloud Storage operations
│
├── .Images/
│   └── Demo images and architecture diagrams
│
├── requirements.txt
└── README.md
```

# 🧠 How Vertex AI RAG Works

The Retrieval-Augmented Generation pipeline follows these steps:

### 1. Data Ingestion

Documents are collected from different sources:

* Local files
* Google Cloud Storage
* Enterprise knowledge bases

### 2. Data Transformation

Documents are processed and prepared:

* Cleaning
* Splitting into chunks
* Metadata extraction

### 3. Embedding Generation

Text chunks are converted into vector representations capturing semantic meaning.

### 4. Index Creation

Vertex AI RAG Engine builds searchable knowledge indexes.

### 5. Retrieval

User queries are matched against indexed knowledge to retrieve relevant context.

### 6. Generation

Gemini uses retrieved information as context to generate accurate responses.

# 🤖 Agent Development Kit (ADK)

Google Agent Development Kit enables the creation of scalable AI agents.

Main capabilities:

* Model-independent agent development
* Multi-agent orchestration
* Custom tools integration
* Workflow management
* Production deployment support

The platform uses ADK to connect LLM reasoning with external capabilities such as:

* Storage operations
* Document management
* RAG search

# ⚙️ Installation

## Requirements

* Python 3.11+
* Google Cloud Project
* Vertex AI API enabled
* Google Cloud SDK installed

## Clone Repository

```bash
git clone https://github.com/asmamest/adk-vertex-ai-rag-platform.git

cd adk-vertex-ai-rag-platform
```

## Create Environment

```bash
python -m venv .venv

source .venv/bin/activate

# Windows
.venv\Scripts\activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

# ☁️ Google Cloud Configuration

Set your project:

```bash
export GOOGLE_CLOUD_PROJECT="your-project-id"

export GOOGLE_CLOUD_LOCATION="us-central1"
```

Enable required APIs:

```bash
gcloud services enable aiplatform.googleapis.com

gcloud services enable storage.googleapis.com
```

Authenticate:

```bash
gcloud auth application-default login
```

# 🚀 Running the Agent

Launch ADK Web Interface:

```bash
adk web
```

Or run directly:

```bash
adk run rag
```

# 💬 Example Queries

Create a storage bucket:

```
Create a bucket named ai-knowledge-base
```

Upload documents:

```
Upload this PDF document into my knowledge base
```

Create a RAG corpus:

```
Create a RAG corpus for my AI research documents
```

Ask questions:

```
Explain Retrieval-Augmented Generation architecture
```

```
How can RAG reduce LLM hallucinations?
```

# 📄 Supported Documents

Supported formats:

* PDF
* TXT
* DOC/DOCX
* XLS/XLSX
* PPT/PPTX
* CSV
* JSON
* HTML
* Markdown

# 🛠️ Troubleshooting

### Authentication errors

Run:

```bash
gcloud auth application-default login
```

### Permission errors

Verify that your account has:

* Vertex AI User role
* Storage Object Admin role

### Quota issues

Check your Google Cloud quotas and billing configuration.

# 📚 References

* Google Agent Development Kit
  https://google.github.io/adk-docs/

* Vertex AI RAG Engine
  https://cloud.google.com/vertex-ai/generative-ai/docs/rag-engine/rag-overview

* Google Cloud Storage
  https://cloud.google.com/storage

# 👩‍💻 Author

**Asma Mestaysser**

AI Engineer | Generative AI | Agentic AI | MLOps

GitHub:
https://github.com/asmamest
