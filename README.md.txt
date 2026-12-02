
# University Admissions AI Assistant 🎓

**Developed by Rameesha & Sahabia**

## Project Overview

The University Admissions AI Assistant is a locally running multilingual AI application that answers university admission-related questions using Retrieval-Augmented Generation (RAG).

The system supports questions in:
- English
- Urdu
- Roman Urdu

It retrieves relevant information from official admission documents and generates concise answers with source attribution.

## Technologies Used

- Python
- Ollama
- Llama 3.2
- Sentence Transformers
- paraphrase-multilingual-MiniLM-L12-v2
- ChromaDB
- Streamlit
- PyPDF
- LangGraph (installed; full workflow integration is planned)

## Main Features

- Local language model through Ollama
- Document-based question answering
- Multilingual question handling
- Vector-based document retrieval
- Source document and page attribution
- Keyword-based admission category routing
- Streamlit chat interface

## Project Structure

```text
University_Admissions_AI/
├── app.py
├── agent_system.py
├── answer.py
├── rag.py
├── ingest.py
├── check_database.py
├── test.py
├── requirements.txt
├── README.md
└── documents/
    └── Admission Information.pdf
```

## Installation

1. Install Python.
2. Install Ollama.
3. Download the Llama 3.2 model:

```bash
ollama pull llama3.2
```

4. Install the required Python packages:

```bash
pip install -r requirements.txt
```

5. Place the official admissions PDF inside the documents folder.
6. Process the document:

```bash
python ingest.py
```

7. Start the application:

```bash
python -m streamlit run app.py
```

8. Open the local address shown in the terminal, usually:

```text
http://localhost:8501
```

## Developers

Rameesha & Sahabia

## Academic Project

CS4106 – Session 13
