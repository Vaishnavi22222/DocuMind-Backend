from embedding_service import generate_embedding
from similarity_service import cosine_similarity
from vector_store import get_all_documents


def search_documents(question, top_k=3):

    question_embedding = generate_embedding(question)

    documents = get_all_documents()

    results = []

    for document in documents:

        score = cosine_similarity(
            question_embedding,
            document["embedding"]
        )

        results.append({
            "text": document["text"],
            "page": document["page"],
            "filename": document["filename"],
            "score": score
        })

    results.sort(
        key=lambda result: result["score"],
        reverse=True
    )

    return results[:top_k]