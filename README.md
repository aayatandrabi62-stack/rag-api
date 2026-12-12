\[!\[RAG API CI](https://github.com/aayatandrabi62-stack/rag-api/actions/workflows/test.yml/badge.svg)](https://github.com/aayatandrabi62-stack/rag-api/actions/workflows/test.yml)



\# RAG API with FastAPI, ChromaDB, Ollama, Docker, and Kubernetes





A Retrieval-Augmented Generation (RAG) API that answers questions using information stored in a knowledge base. The application uses ChromaDB to retrieve relevant documents and Ollama to generate answers using a local language model.



The project also demonstrates containerization with Docker, deployment with Kubernetes, automated testing, and Continuous Integration (CI) using GitHub Actions.



\## Features



\- \*\*Question-answering API:\*\* Accepts questions through a FastAPI endpoint.

\- \*\*Semantic retrieval:\*\* Uses ChromaDB to find relevant information from the knowledge base.

\- \*\*AI-generated responses:\*\* Uses Ollama with the `qwen2.5:0.5b` model.

\- \*\*Local embeddings:\*\* Uses `nomic-embed-text` to generate document embeddings.

\- \*\*Automated testing:\*\* Tests API responses using pytest.

\- \*\*Docker containerization:\*\* Builds a Docker image for the application.

\- \*\*Kubernetes deployment:\*\* Runs the application in a Kubernetes environment.

\- \*\*Continuous Integration:\*\* GitHub Actions automatically runs tests and validates the Docker image.



\## Tech Stack



| Technology | Purpose |

|---|---|

| Python | Application development |

| FastAPI | REST API framework |

| ChromaDB | Vector database and document retrieval |

| Ollama | Local AI model execution and embeddings |

| Pytest | Automated testing |

| Docker | Application containerization |

| Kubernetes | Container orchestration |

| GitHub Actions | Continuous Integration |



\## Architecture



1\. A user submits a question to the API.

2\. FastAPI receives the request.

3\. ChromaDB retrieves relevant documents from the knowledge base.

4\. The retrieved information is added to a prompt.

5\. Ollama generates an answer using the retrieved context.

6\. The API returns the answer and the context used.



GitHub Actions independently validates code changes by running automated tests and building the Docker image.



\## Project Structure



```text

rag-api/

├── .github/

│   └── workflows/

│       └── test.yml

├── chroma\_db/

├── tests/

│   └── test\_main.py

├── .dockerignore

├── .gitignore

├── build\_knowledge\_base.py

├── deployment.yaml

├── Dockerfile

├── main.py

├── profile.txt

├── requirements.txt

├── semantic\_test.py

└── service.yaml

```



The `chroma\_db/` directory contains the local vector database. It may be generated locally rather than committed to version control.



\## API Usage



Start the API locally:



```bash

uvicorn main:app --reload

```



Open the interactive API documentation:



```text

http://127.0.0.1:8000/docs

```



\### Ask a question



Send a GET request to:



```text

http://127.0.0.1:8000/ask?question=What%20technologies%20does%20this%20project%20use

```



The response includes:



\- `question`: The submitted question.

\- `answer`: The generated answer.

\- `context\_used`: The retrieved documents used to answer the question.



\## Running Tests



Install the project dependencies and testing tools:



```bash

pip install -r requirements.txt

pip install pytest httpx

```



Run the automated tests:



```bash

python -m pytest tests/ -v

```



The automated API test mocks the retrieval and AI-generation components so that the test does not depend on a running Ollama model.



The separate `semantic\_test.py` script checks the live API and requires the application, ChromaDB knowledge base, and Ollama to be available.



\## Docker



Build the Docker image:



```bash

docker build -t rag-api:latest .

```



The image packages the API and its application dependencies into a container.



\*\*Note:\*\* Ollama and the ChromaDB knowledge base must be configured appropriately for the container's runtime environment. Building the image alone does not guarantee that the complete RAG application can answer questions.



\## Kubernetes



The project includes Kubernetes deployment and service configuration files:



\- `deployment.yaml`

\- `service.yaml`



Apply the configurations:



```bash

kubectl apply -f deployment.yaml

kubectl apply -f service.yaml

```



Check the deployment:



```bash

kubectl get deployments

kubectl get pods

kubectl get services

```



To access the API locally through port forwarding:



```bash

kubectl port-forward service/rag-app-service 8000:8000

```



Then open:



```text

http://127.0.0.1:8000/docs

```



The Kubernetes environment must also be able to reach Ollama and access the required knowledge base.



\## Continuous Integration with GitHub Actions



The GitHub Actions workflow is stored in `.github/workflows/test.yml`.



The workflow:



1\. Checks out the repository.

2\. Sets up Python.

3\. Installs dependencies.

4\. Runs automated tests.

5\. Builds the Docker image.



The workflow runs on pushes to the `main` branch and pull requests targeting `main`.



A successful run verifies that the automated tests pass and the Docker image builds successfully.



\## Learning Outcomes



This project demonstrates practical experience with:



\- Building REST APIs using FastAPI.

\- Implementing retrieval-augmented generation.

\- Working with vector databases and embeddings.

\- Running local AI models using Ollama.

\- Writing automated tests.

\- Building Docker images.

\- Deploying applications using Kubernetes.

\- Automating validation with GitHub Actions.



\## Future Improvements



\- Add API input validation and structured error handling.

\- Improve retrieval quality and evaluate answer relevance.

\- Add monitoring, logging, and health checks.

\- Automate deployment after successful CI validation.

\- Publish versioned Docker images to a container registry.

