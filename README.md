# AskHer

A locally running AI-powered document assistant that enables
users to upload PDF documents and ask questions about their
content using Retrieval-Augmented Generation (RAG).
## Application Demo


[▶ Watch the AskHer demonstration](https://github.com/nbiru-2/ai-document-assistant/issues/3#issue-7408224053)

## Application Preview

### Document Upload

![AskHer Interface](docs/assets/interface.png)

### AI Question Answering

![Generated Answer](docs/assets/generated-answer.png)

### Retrieved Supporting Sources

![Supporting Sources](docs/assets/supporting-sources.png)
## Features

- PDF upload and text extraction
- Text chunking with overlap
- Local vector embedding generation
- Semantic search using cosine similarity
- Document-grounded question answering
- Retrieved supporting passages with page references
- Cached document processing
- Interactive Streamlit interface
- Automated answer evaluation

## Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python |
| User interface | Streamlit |
| PDF processing | PyMuPDF |
| LLM runtime | Ollama |
| Generation model | Qwen3 4B Instruct |
| Embedding model | Nomic Embed Text |
| Vector similarity | NumPy |
| Version control | Git and GitHub |

## System Architecture

```mermaid
flowchart TD
    A[PDF Upload] --> B[Text Extraction]
    B --> C[Page-Aware Chunking]
    C --> D[Vector Embeddings]
    E[User Question] --> F[Question Embedding]
    D --> G[Cosine Similarity Search]
    F --> G
    G --> H[Relevant Document Chunks]
    H --> I[Qwen3 Language Model]
    E --> I
    I --> J[Generated Answer]
    H --> K[Supporting Sources]
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/nbiru-2/ai-document-assistant.git
cd ai-document-assistant
```

### 2. Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Ollama

Download Ollama from https://ollama.com/download.

Download the required models:

```bash
ollama pull qwen3:4b-instruct-2507-q4_K_M
ollama pull nomic-embed-text
```

### 5. Run the application

```bash
python -m streamlit run app.py
```

## Evaluation

The system was evaluated using a four-question test suite
based on a NASA Mars fact sheet.

The latest model comparison improved the automated pass
rate from 50% to 100% on this limited test suite.

See [Evaluation Documentation](docs/evaluation.md)
for experiments, results and limitations.

## Project Structure

```text
├── .streamlit/
│   └── config.toml
├── docs/
│   └── evaluation.md
├── main.py
├── ai.py
├── rag.py
├── app.py
├── evaluate.py
├── requirements.txt
└── README.md
```

## Limitations

- Scanned PDFs require OCR support.
- Complex charts and tables may lose context during extraction.
- Retrieved passages do not guarantee factual correctness.
- Evaluation currently covers a limited set of test cases.


## Author

Nafiba Biru
