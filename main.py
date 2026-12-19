import hashlib
from fastapi import FastAPI, UploadFile, File, HTTPException
from pypdf import PdfReader
from io import BytesIO
from embedding_service import generate_embedding
from vector_store import save_document_with_chunks, get_document_by_hash
from pydantic import BaseModel
from search_service import search_documents
from answer_service import generate_answer
from database import create_tables
def chunk_text(text, chunk_size=500, overlap=100):
    text = " ".join(text.split())

    chunks = []
    start = 0

    while start < len(text):
        end = min(start + chunk_size, len(text))

        if end < len(text):
            boundary = text.rfind(" ", start, end)
            if boundary > start:
                end = boundary

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        if end == len(text):
            break

        start = max(end - overlap, start + 1)

    return chunks

app = FastAPI(title="DocuMind API")

@app.on_event("startup")
def startup_event():
    create_tables()

class SearchRequest(BaseModel):
    question: str
    top_k: int = 3

@app.get("/")
def home():
    return {"message": "Welcome to DocuMind API"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}




@app.post("/upload-pdf")
def upload_pdf(file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
        )

    content = file.file.read()
    file_hash = hashlib.sha256(content).hexdigest()

    existing_document = get_document_by_hash(file_hash)

    if existing_document:
        raise HTTPException(
            status_code=409,
            detail="This PDF has already been uploaded"
        )

    try:
        pdf = PdfReader(BytesIO(content))
    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Unable to read this PDF"
        )

    stored_chunks = []

    for page_number, page in enumerate(pdf.pages, start=1):

        page_text = page.extract_text() or ""
        chunks = chunk_text(page_text)

        for chunk in chunks:

            embedding = generate_embedding(chunk)

            stored_chunks.append({
                "text": chunk,
                "embedding": embedding,
                "page": page_number
            })

    if not stored_chunks:
        raise HTTPException(
            status_code=400,
            detail="No extractable text found in this PDF"
        )

    save_document_with_chunks(
        filename=file.filename,
        file_hash=file_hash,
        chunks=stored_chunks
    )

    total_chunks = len(stored_chunks)

    return {
        "filename": file.filename,
        "total_pages": len(pdf.pages),
        "total_chunks": total_chunks,
        "message": "PDF processed and embeddings stored successfully"
    }



@app.post("/search")
def search(request: SearchRequest):

    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    results = search_documents(
        question=request.question,
        top_k=request.top_k
    )

    return {
        "question": request.question,
        "results": results
    }


@app.post("/ask")
def ask_question(request: SearchRequest):

    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    # Step 1: Retrieve relevant document chunks
    results = search_documents(
        question=request.question,
        top_k=request.top_k
    )

    if not results:
        return {
            "question": request.question,
            "answer": "No relevant document content was found.",
            "sources": []
        }

    # Step 2: Generate an answer using Gemini
    answer = generate_answer(
        question=request.question,
        retrieved_chunks=results
    )

    # Step 3: Return answer and source references
    sources = [
        {
            "filename": result["filename"],
            "page": result["page"]
        }
        for result in results
    ]

    return {
        "question": request.question,
        "answer": answer,
        "sources": sources
    }
