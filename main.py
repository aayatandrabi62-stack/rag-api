
from fastapi import FastAPI
import ollama
import chromadb
import os

from chromadb.utils.embedding_functions.ollama_embedding_function import (
    OllamaEmbeddingFunction,
)

# Create the FastAPI application
app = FastAPI()

# Configure the Ollama connection
OLLAMA_URL = os.getenv(
    "OLLAMA_URL",
    "http://localhost:11434"
)

# Create the Ollama client
ollama_client = ollama.Client(host=OLLAMA_URL)

# Connect to the ChromaDB database
client = chromadb.PersistentClient(path="./chroma_db")

# Configure the embedding model
ef = OllamaEmbeddingFunction(
    model_name="nomic-embed-text",
    url=OLLAMA_URL,
)

# Access the knowledge base
collection = client.get_or_create_collection(
    name="personal_profile",
    embedding_function=ef,
)


# Create the /ask endpoint
@app.get("/ask")
def ask(question: str):

    # Step 1: Retrieve relevant information from ChromaDB
    results = collection.query(
        query_texts=[question],
        n_results=2,
    )

    # Combine retrieved information into context
    documents = results.get("documents", [[]])[0]
    context = "\n\n".join(documents)

    # Step 2: Augment the question with retrieved context
    augmented_prompt = f"""Use the following context to answer the question.
If the context doesn't contain relevant information, say so.

Context:
{context}

Question: {question}"""

    # Step 3: Generate an answer using Ollama
    response = ollama_client.chat(
        model="qwen2.5:0.5b",
        messages=[
            {
                "role": "user",
                "content": augmented_prompt,
            }
        ],
    )

    # Step 4: Return the answer and retrieved context
    return {
        "question": question,
        "answer": response["message"]["content"],
        "context_used": documents,
    }
