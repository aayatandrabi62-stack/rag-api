from fastapi.testclient import TestClient
import main

client = TestClient(main.app)


def test_ask_returns_answer(monkeypatch):
    # Mock the ChromaDB retrieval result
    def mock_query(**kwargs):
        return {
            "documents": [
                ["The project uses FastAPI and ChromaDB."]
            ]
        }

    # Mock the Ollama response
    def mock_chat(**kwargs):
        return {
            "message": {
                "content": "The project uses FastAPI and ChromaDB."
            }
        }

    monkeypatch.setattr(main.collection, "query", mock_query)
    monkeypatch.setattr(main.ollama_client, "chat", mock_chat)

    response = client.get(
        "/ask",
        params={"question": "What technologies does the project use?"}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["question"] == "What technologies does the project use?"
    assert data["answer"] == "The project uses FastAPI and ChromaDB."
    assert data["context_used"] == [
        "The project uses FastAPI and ChromaDB."
    ]

def test_ask_with_no_retrieved_documents(monkeypatch):
    # Mock ChromaDB returning no documents
    def mock_query(**kwargs):
        return {"documents": [[]]}

    # Mock Ollama response when no context is available
    def mock_chat(**kwargs):
        return {
            "message": {
                "content": "I could not find relevant information."
            }
        }

    monkeypatch.setattr(main.collection, "query", mock_query)
    monkeypatch.setattr(main.ollama_client, "chat", mock_chat)

    response = client.get(
        "/ask",
        params={"question": "What is an unrelated topic?"}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["question"] == "What is an unrelated topic?"
    assert data["answer"] == "I could not find relevant information."
    assert data["context_used"] == []
