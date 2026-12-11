import chromadb
from chromadb.utils.embedding_functions.ollama_embedding_function import (
    OllamaEmbeddingFunction,
)

# Load the profile document
with open("profile.txt", "r", encoding="utf-8") as f:
    text = f.read()

# Split into chunks by paragraph
chunks = [chunk.strip() for chunk in text.split("\n\n") if chunk.strip()]

print(f"Loaded {len(chunks)} chunks from profile.txt")

if not chunks:
    raise ValueError("profile.txt is empty or contains no usable text.")

# Initialize ChromaDB
client = chromadb.PersistentClient(path="./chroma_db")

# Connect to Ollama's embedding model
ef = OllamaEmbeddingFunction(
    model_name="nomic-embed-text",
    url="http://localhost:11434",
)

# Create or reuse the collection
collection = client.get_or_create_collection(
    name="personal_profile",
    embedding_function=ef,
)

# Add documents to the collection
existing_ids = set(collection.get()["ids"])

new_chunks = []
new_ids = []

for i, chunk in enumerate(chunks):
    chunk_id = f"profile_{i}"
    if chunk_id not in existing_ids:
        new_chunks.append(chunk)
        new_ids.append(chunk_id)

if new_chunks:
    collection.add(
        documents=new_chunks,
        ids=new_ids,
    )
    print(f"Added {len(new_chunks)} new chunks to the knowledge base.")
else:
    print("All chunks are already present in the knowledge base.")

print(f"Total documents in collection: {collection.count()}")
print("Knowledge base built successfully!")