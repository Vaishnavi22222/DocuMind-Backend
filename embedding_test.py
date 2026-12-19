from embedding_service import generate_embedding

text = "Membership fee: 100 rupees per year."

embedding = generate_embedding(text)

print("Embedding generated successfully!")
print("Dimensions:", len(embedding))