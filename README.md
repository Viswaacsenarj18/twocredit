# RAG Agent Assistant

A Retrieval-Augmented Generation (RAG) agent that combines document retrieval with language models to provide context-aware responses.

## Project Structure

```
rag-agent-assistant/
├── app.py                  # Main application entry point
├── config.py              # Configuration settings
├── requirements.txt       # Python dependencies
│
├── data/                  # Document data
│   ├── college.txt
│   ├── business.txt
│   └── courses.txt
│
├── rag/                   # RAG components
│   ├── embed.py          # Text embedding
│   ├── vector_store.py   # Vector storage & search
│   ├── retriever.py      # Document retrieval
│   └── agent.py          # Main RAG orchestrator
│
├── llm/                   # Language model integration
│   └── llm.py            # LLM provider
│
├── memory/                # Conversation memory
│   └── memory.py         # Memory management
│
└── aws/                   # AWS integration
    └── bedrock.py        # AWS Bedrock client
```

## Setup

1. **Install Dependencies**
```bash
pip install -r requirements.txt
```

2. **Configure Environment**
Create a `.env` file based on `.env.example`:
```bash
cp .env.example .env
```

3. **Set AWS Credentials**
Add your AWS credentials to the `.env` file:
```
AWS_REGION=us-east-1
AWS_ACCESS_KEY_ID=your_key
AWS_SECRET_ACCESS_KEY=your_secret
```

## Running the Application

### Option 1: CLI Interface
```bash
python app.py
```

### Option 2: Web Interface (Streamlit) ⭐ **RECOMMENDED**
```bash
streamlit run streamlit_app.py
```

This opens an interactive web interface at `http://localhost:8501` with:
- 💬 Conversation history display
- 📄 Retrieved documents panel
- ⚙️ Configurable model parameters
- 🎯 Real-time document retrieval feedback

## Features

- **Document Loading**: Automatically loads and chunks documents from the `data/` directory
- **Vector Store**: Stores document embeddings for efficient similarity search
- **RAG Pipeline**: Combines retrieval with LLM generation for context-aware responses
- **Conversation Memory**: Maintains conversation history for context
- **AWS Bedrock Integration**: Uses Claude models via AWS Bedrock

## Components

### Embedding Module (`rag/embed.py`)
Generates vector embeddings for documents and queries.

### Vector Store (`rag/vector_store.py`)
Stores embeddings and performs similarity search using cosine similarity.

### Retriever (`rag/retriever.py`)
Retrieves top-k relevant documents for a given query.

### RAG Agent (`rag/agent.py`)
Orchestrates the entire pipeline: document loading, chunking, embedding, retrieval, and generation.

### LLM Provider (`llm/llm.py`)
Interface to language models with configurable parameters.

### Memory (`memory/memory.py`)
Manages conversation history and context.

### AWS Bedrock (`aws/bedrock.py`)
Handles communication with AWS Bedrock models.

## Configuration

Edit `config.py` to customize:
- LLM model ID and parameters
- Embedding model
- Vector store dimensions
- Data directory and file types

## Environment Variables

See `.env.example` for all available configuration options.

## Usage Example

```python
from rag.agent import RAGAgent
from memory.memory import ConversationMemory

# Initialize
memory = ConversationMemory()
agent = RAGAgent(memory=memory)

# Load data
agent.load_documents('./data')

# Query
response = agent.query("What are the available courses?")
print(response)
```
