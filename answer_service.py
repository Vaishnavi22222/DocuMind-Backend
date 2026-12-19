
import os
from google import genai

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def generate_answer(question, retrieved_chunks):

    context = ""

    for index, chunk in enumerate(retrieved_chunks, start=1):
        context += (
            f"\nDocument {index}:\n"
            f"Content: {chunk['text']}\n"
            f"Source: {chunk['filename']}\n"
            f"Page: {chunk['page']}\n"
        )

    prompt = f"""
You are DocuMind, an AI document assistant.

Answer the user's question using only the provided document context.

Rules:
1. Do not use outside knowledge.
2. Do not invent information.
3. If the answer is not available in the context,
   clearly say that you could not find it.
4. Keep the answer clear and concise.

Document Context:
{context}

User Question:
{question}

Answer:
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text
