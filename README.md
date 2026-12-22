# DocuMind Backend

**AI-powered PDF Document Assistant built with FastAPI, Google Gemini, and PostgreSQL.**

DocuMind allows users to upload PDF documents, extract and process their content, and ask questions using AI. It uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from uploaded documents before generating answers.

## Features

- Upload and process PDF documents.
- Extract text from PDF pages.
- Split extracted text into overlapping chunks.
- Generate vector embeddings using Google Gemini.
- Store document chunks and embeddings in PostgreSQL.
- Retrieve relevant content using cosine similarity.
- Generate context-based answers using Gemini.
- Detect duplicate PDF uploads using SHA-256 hashing.
- Return source document names and page references.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| FastAPI | REST API framework |
| Google Gemini | Embeddings and AI answers |
| PostgreSQL (Neon) | Database |
| NumPy | Cosine similarity |
| PyPDF | PDF text extraction |
| psycopg2 | PostgreSQL connectivity |
| Uvicorn | ASGI server |
| Render | Backend deployment |

## Architecture

```text
Android Application
        |
        v
    FastAPI Backend
        |
        +---- PDF Upload
        |       |
        |       v
        |   PDF Text Extraction
        |       |
        |       v
        |   Text Chunking
        |       |
        |       v
        |   Gemini Embeddings
        |       |
        |       v
        |   PostgreSQL (Neon)
        |
        +---- Question / Search
                |
                v
          Query Embedding
                |
                v
          Cosine Similarity
                |
                v
          Relevant Chunks
                |
                v
          Gemini Answer Generation
                |
                v
             Response
```

## RAG Workflow

1. The user uploads a PDF document.
2. The backend extracts text using PyPDF.
3. Extracted text is divided into chunks of 500 characters with 100 characters of overlap.
4. Gemini generates embeddings for each chunk.
5. Document information, chunks, and embeddings are stored in Neon PostgreSQL.
6. When a user asks a question, the backend generates an embedding for the query.
7. Cosine similarity identifies the most relevant document chunks.
8. Gemini generates an answer using the retrieved document context.
9. The API returns the answer and source references.

## API Endpoints

Base URL:

`https://documind-backend-nwbw.onrender.com`

### 1. Root Endpoint

**GET /**

Checks whether the API is responding.

Example response:

```json
{
  "message": "Welcome to DocuMind API"
}
```

### 2. Upload PDF

**POST /upload-pdf**

Uploads and processes a PDF document.

Content-Type: `multipart/form-data`

Parameter:

| Parameter | Type | Description |
|---|---|---|
| file | PDF file | Document to upload |

Example response:

```json
{
  "filename": "sample.pdf",
  "total_pages": 5,
  "total_chunks": 8,
  "message": "PDF processed and embeddings stored successfully"
}
```

### 3. Search Documents

**POST /search**

Retrieves relevant document chunks based on a question.

Request:

```json
{
  "question": "What is the membership fee?",
  "top_k": 3
}
```

### 4. Ask a Question

**POST /ask**

Generates an AI answer using relevant content retrieved from uploaded documents.

Request:

```json
{
  "question": "What is the membership fee?",
  "top_k": 3
}
```

Example response:

```json
{
  "question": "What is the membership fee?",
  "answer": "The membership fee is 100 rupees per year.",
  "sources": [
    {
      "filename": "sample.pdf",
      "page": 1
    }
  ]
}
```

## Project Structure

```text
Backend/
|
|-- main.py
|-- database.py
|-- embedding_service.py
|-- answer_service.py
|-- search_service.py
|-- similarity_service.py
|-- vector_store.py
|-- embedding_test.py
|
|-- requirements.txt
|-- render.yaml
|-- .gitignore
|-- README.md
```

## Local Setup

### Prerequisites

- Python 3.10+
- PostgreSQL database
- Google Gemini API key

### 1. Clone the repository

```bash
git clone https://github.com/Vaishnavi22222/DocuMind-Backend.git
cd DocuMind-Backend
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Set the required environment variables in Windows PowerShell:

```powershell
$env:GEMINI_API_KEY="your_gemini_api_key"
$env:DATABASE_URL="your_postgresql_connection_string"
```

These variables are required for Gemini API access and PostgreSQL connectivity.

Do not commit API keys or database credentials to GitHub.

### 5. Start the backend

```bash
uvicorn main:app --reload
```

The API will be available at:

`http://127.0.0.1:8000`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

## Database

DocuMind uses PostgreSQL hosted on Neon.

Two main tables are created automatically:

**documents**
- id
- filename
- file_hash

**document_chunks**
- id
- document_id
- text
- embedding
- page

Database tables are initialized when the FastAPI application starts.

## Deployment

The backend is deployed using Render.

Start command:

```bash
uvicorn main:app --host 0.0.0.0 --port $PORT
```

Configure the following environment variables in Render:

- `GEMINI_API_KEY`
- `DATABASE_URL`

## Future Improvements

- API authentication and authorization.
- PDF upload size limits and stronger file validation.
- Improved exception handling and logging.
- Efficient vector search for larger document collections.
- Automated unit and integration tests.
- Rate limiting and request validation.
- Background processing for large PDF documents.

## Author

Developed as an AI-assisted Android and Python backend project to explore Retrieval-Augmented Generation, vector embeddings, and document-based question answering.