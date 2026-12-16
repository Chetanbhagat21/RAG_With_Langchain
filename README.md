# RAG with LangChain

An interactive Retrieval-Augmented Generation (RAG) application that lets users ask questions about a collection of documents and receive AI-generated answers. The application uses semantic embeddings, a FAISS vector index, LangChain, and Groq, with a Streamlit web interface.

<p align="center">
  <a href="https://ragwithlangchain-q8g23iztwct2yndnbz5lw2.streamlit.app/">
    <img src="https://img.shields.io/badge/Live%20Demo-Open%20App-brightgreen?style=for-the-badge&logo=streamlit" alt="Live Demo">
  </a>
  <a href="https://github.com/Chetanbhagat21/RAG_With_Langchain">
    <img src="https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge&logo=github" alt="GitHub Repository">
  </a>
</p>

## Live Application

**Try the deployed application:**  
https://ragwithlangchain-q8g23iztwct2yndnbz5lw2.streamlit.app/

## Screenshots

### 1. Application interface

The homepage provides a question input field and a button to start answer generation.

![RAG with LangChain application homepage](docs/images/app-homepage.png)

### 2. Generated answer

After a question is submitted, the application displays the answer generated from the retrieved document context.

![RAG with LangChain generated answer](docs/images/generated-answer.png)

## Overview

Retrieval-Augmented Generation combines document retrieval with a language model. Instead of relying only on the model's general knowledge, the application searches a prepared vector index for relevant text and passes the retrieved context to the language model to generate a response.

The current application:
- Loads source documents from the project's `data/` directory.
- Uses the `all-MiniLM-L6-v2` Sentence Transformers model to create query embeddings.
- Searches a pre-built FAISS index for the nearest matching text chunks.
- Sends the retrieved context and user question to a Groq-hosted language model.
- Displays the generated answer in a Streamlit interface.

## Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python |
| RAG orchestration | LangChain |
| Embedding model | `all-MiniLM-L6-v2` |
| Vector database / similarity search | FAISS (`faiss-cpu`) |
| Language model provider | Groq |
| Configured LLM | `openai/gpt-oss-120b` |
| Web interface | Streamlit |
| Environment and dependency management | `uv` |

## RAG Workflow

1. **Document loading** – Files are read from the `data/` directory using LangChain document loaders.
2. **Embedding and indexing** – The project uses Sentence Transformers to convert text into numerical embeddings. The FAISS index and associated metadata are persisted in `faiss_store/`.
3. **Question input** – A user enters a question in the Streamlit application.
4. **Semantic retrieval** – The question is embedded and FAISS returns the nearest indexed text chunks. The application requests the top 3 results.
5. **Answer generation** – The retrieved text is combined with the question and sent to the configured Groq model through LangChain.
6. **Display** – The generated response is rendered in the Streamlit page.

## Repository Structure

```text
RAG_With_Langchain/
│
├── app.py
├── data/
│   ├── pdf/
│   └── text_files/
│
├── faiss_store/
│   ├── faiss.index
│   └── metadata.pkl
│
├── src/
│   └── rag/
│       ├── data_loader.py
│       ├── embedding.py
│       ├── search.py
│       └── vectorstore.py
│
├── docs/
│   └── images/
│       ├── app-homepage.png
│       └── generated-answer.png
│
├── pyproject.toml
├── uv.lock
├── requirements.txt
└── README.md
```

The tree above highlights the main application, RAG modules, data/index directories, and documentation assets.

## Supported Document Formats

The document-loading module contains loaders for:

- PDF (`.pdf`)
- Text (`.txt`)
- CSV (`.csv`)
- Excel (`.xlsx`)
- Word (`.docx`)
- JSON (`.json`)

**Deployment verification:** The deployed run shown during testing successfully loaded 2 PDF files and 2 TXT files, for a total of 17 loaded document records. The other formats are supported in the loader code but were not part of that deployment test.

## Local Setup and Execution

### Prerequisites

- Python 3.11 or later
- Git
- A Groq API key
- `uv` package manager

### 1. Clone the repository

```bash
git clone https://github.com/Chetanbhagat21/RAG_With_Langchain.git
cd RAG_With_Langchain
```

### 2. Install `uv`

If `uv` is not already installed, follow the official installation instructions:

https://docs.astral.sh/uv/getting-started/installation/

### 3. Install project dependencies

The repository includes `pyproject.toml` and `uv.lock`. Install the locked dependencies with:

```bash
uv sync
```

### 4. Configure the Groq API key

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace the placeholder with your own Groq API key. Do not commit `.env` or publish your API key.

### 5. Run the Streamlit application

```bash
uv run streamlit run app.py
```

Streamlit will print a local URL in the terminal. Open that URL in your browser.

If your environment is already activated and dependencies are installed, you can also run:

```bash
streamlit run app.py
```

## Streamlit Cloud Deployment

The project is deployed on Streamlit Community Cloud.

1. Push the project to a GitHub repository.
2. In Streamlit Community Cloud, create an app and select the repository and `main` branch.
3. Set the **Main file path** to `app.py`.
4. Open the app's **Settings → Secrets** section.
5. Add the Groq API key in TOML format:

```toml
GROQ_API_KEY = "your_groq_api_key"
```

6. Save the secret and deploy/reboot the application.

**Important:** Keep secrets out of source control. Never put a real API key in this README, source code, screenshots, or a public repository.

## Example Usage

1. Open the [live application](https://ragwithlangchain-q8g23iztwct2yndnbz5lw2.streamlit.app/).
2. Enter a question related to the documents available to the application.
3. Click **Generate Answer**.
4. Wait while the application retrieves relevant text and generates a response.
5. Read the answer displayed under **Generated Answer**.

Example question:

```text
What is cold email generation?
```

The answer shown in the screenshot is an example output from the deployed application. Generated responses depend on the indexed document content and the language model response.

## Successful Execution and Deployment

The deployed application was tested successfully with the following execution flow:

- Streamlit Cloud started the application using `app.py`.
- Project dependencies were installed from `uv.lock`.
- The data loader found 2 PDF files and 2 TXT files.
- The loader reported 17 total document records.
- The `all-MiniLM-L6-v2` embedding model loaded.
- The FAISS index and metadata were loaded from `faiss_store/`.
- The Groq LLM initialized using `openai/gpt-oss-120b`.
- A question was submitted and a generated answer was displayed in the Streamlit UI.

## Notes and Limitations

- The deployed app currently uses the FAISS index and metadata already stored in `faiss_store/`.
- The current Streamlit interface accepts one question at a time and displays the generated answer.
- The retrieval call currently uses `top_k=3`.
- The application depends on a valid Groq API key.
- RAG answers are based on the indexed text returned by retrieval; they should be checked against the original documents for important use cases.
- Although the loader code includes CSV, Excel, Word, and JSON loaders, those formats have not been verified in the deployed execution described above.

## Future Improvements

Potential next improvements include:
- Displaying the retrieved source documents and page metadata with each answer.
- Allowing users to upload their own documents through the interface.
- Adding conversation history and multi-turn question answering.
- Improving error handling and application observability.
- Adding automated tests for document loading, retrieval, and answer generation.

## Author

**Chetan Bhagat**

- GitHub: https://github.com/Chetanbhagat21
- LinkedIn: https://www.linkedin.com/in/chetan-bhagat-3555b4318/

---

If you find this project useful, feel free to explore the repository and try the live demo.
