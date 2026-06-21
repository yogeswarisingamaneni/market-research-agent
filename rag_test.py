from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

from huggingface_hub import InferenceClient
from dotenv import load_dotenv
import os

# Load API key
load_dotenv()

# Hugging Face Client
client = InferenceClient(
    api_key=os.getenv("HF_TOKEN")
)

# Embedding Model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Load Knowledge Base
with open("knowledge.txt", "r", encoding="utf-8") as file:
    documents = file.readlines()

# Convert documents into embeddings
embeddings = model.encode(documents)

# Create FAISS Index
dimension = embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)

index.add(np.array(embeddings, dtype="float32"))

# User Question
query = input("Ask a question: ")

# Convert query to embedding
query_embedding = model.encode([query])

# Search Vector Database
distances, indices = index.search(
    np.array(query_embedding, dtype="float32"),
    k=1
)

# Retrieve most relevant document
context = documents[indices[0][0]]

# Create RAG Prompt
prompt = f"""
Answer the question using only the provided context.

Context:
{context}

Question:
{query}
"""

# Send to LLM
response = client.chat_completion(
    model="Qwen/Qwen2.5-7B-Instruct",
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ]
)

# Print Answer
print("\nRetrieved Context:\n")
print(context)

print("\nAnswer:\n")
print(response.choices[0].message.content)