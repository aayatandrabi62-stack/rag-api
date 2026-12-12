
import requests

URL = "http://127.0.0.1:8000/ask"

def test_rag_api():
    response = requests.get(
        URL,
        params={"question": "What technologies does this project use?"},
        timeout=120,
    )

    assert response.status_code == 200

    data = response.json()

    assert data["question"] == "What technologies does this project use?"
    assert isinstance(data["answer"], str)
    assert len(data["answer"].strip()) > 0
    assert "context_used" in data

    print("RAG API semantic test passed!")
    print("Answer:", data["answer"])


if __name__ == "__main__":
    test_rag_api()
