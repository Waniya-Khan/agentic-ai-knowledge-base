# Agentic AI Knowledge Base — RAG Pipeline

A Retrieval-Augmented Generation (RAG) application built from a custom knowledge base of technical documents about **Agentic AI and Intelligent AI Agents**.

The system retrieves relevant document chunks, generates answers using an LLM, and provides source citations. When the knowledge base does not contain sufficient information, the system refuses to guess.

## 1. Project Overview

This project implements a RAG pipeline without using a RAG framework.

The pipeline includes:

1. Loading Markdown documents from the local knowledge base.
2. Splitting documents into overlapping text chunks.
3. Generating vector embeddings for each chunk.
4. Storing embeddings and metadata in a JSON index.
5. Converting user questions into embeddings.
6. Retrieving relevant chunks using cosine similarity.
7. Generating answers using the Groq API.
8. Returning citations containing the source filename and chunk ID.
9. Refusing to answer unsupported questions.

## 2. Knowledge Base

The project contains 12 Markdown documents covering:

- Agentic AI fundamentals
- AI agent architecture
- Agent planning and reasoning
- Tool and function calling
- Multi-agent systems
- Model Context Protocol (MCP)
- Agent memory and context
- Retrieval-Augmented Generation
- Agent evaluation
- Agent security
- LangGraph
- Agent workflows

The documents contain project-specific summaries compiled from public technical documentation and articles. Source references and URLs are included in the individual Markdown files.

## 3. Technologies Used

- Python
- uv — Python project and dependency management
- FastEmbed — text embeddings
- BAAI/bge-small-en-v1.5 — embedding model
- Groq API — answer generation
- openai/gpt-oss-20b — language model
- python-dotenv — environment variable management
- NumPy-compatible embedding vectors and Python cosine similarity
- JSON — embedding index storage

## 4. RAG Pipeline

The application follows this workflow:

User Question → Question Embedding → Similarity Search → Relevant Chunks → LLM Answer Generation → Citation Validation → Final Answer

### Document Loading

Markdown files are loaded from the `docs/` directory.

### Text Chunking

The selected configuration is:

- Chunk size: 800 characters
- Chunk overlap: 150 characters

The overlap helps preserve context between neighboring chunks.

### Embeddings

The project uses `BAAI/bge-small-en-v1.5` through FastEmbed. Each text chunk is converted into a 384-dimensional vector.

### Retrieval

The question is embedded using the same model. Cosine similarity is calculated between the question vector and document vectors.

The system retrieves the five highest-ranked chunks and adds up to three consecutive chunks from the document containing the top-ranked result.

### Answer Generation

The retrieved context is sent to the Groq API using `openai/gpt-oss-20b`.

The model is instructed to:
- Answer using only the supplied context.
- Avoid inventing facts.
- Include relevant supporting citations.
- Return a refusal when the answer is not covered.

The application validates returned citations against the chunks actually retrieved.

### Unsupported Questions

A minimum similarity threshold of 0.50 is used.

If the highest similarity score is below the threshold, the application returns:

"The answer is not covered in the knowledge base."

The application returns an empty citation list for this refusal.

## 5. Chunk Size Comparison — Track B

Two chunking configurations were evaluated using four answerable test questions and one unsupported question.

| Configuration | Chunk Size | Overlap | Total Chunks | Expected-Source Hits |
|---|---:|---:|---:|---:|
| A | 800 | 150 | 82 | 4/4 (100%) |
| B | 400 | 75 | 156 | 4/4 (100%) |

Both configurations retrieved the expected source document within the top five results for all four answerable test questions.

The evaluation uses an **expected-source retrieval hit rate**. It measures whether the expected source document appears among the top five retrieved results; it does not measure exact passage-level accuracy.

The unsupported Mars question was also tested. Both configurations correctly identified it as unsupported.

Configuration A (800 characters with 150-character overlap) was selected because it achieved the same expected-source hit rate with fewer chunks.

## 6. Project Structure

```text
agentic-ai-knowledge-base/
│
├── docs/
│   ├── 01_agentic_ai_fundamentals.md
│   ├── 02_agent_architecture.md
│   ├── 03_agent_planning_and_reasoning.md
│   ├── 04_tool_and_function_calling.md
│   ├── 05_multi_agent_systems.md
│   ├── 06_model_context_protocol.md
│   ├── 07_agent_memory_and_context.md
│   ├── 08_retrieval_augmented_generation.md
│   ├── 09_agent_evaluation.md
│   ├── 10_agent_security.md
│   ├── 11_langgraph.md
│   └── 12_agent_workflows.md
│
├── rag/
│   ├── document_loader.py
│   ├── chunker.py
│   ├── embeddings.py
│   ├── retriever.py
│   └── generator.py
│
├── data/
│   ├── embeddings.json
│   ├── track_b_800_150.json
│   ├── track_b_400_75.json
│   └── track_b_results.json
│
├── ask.py
├── build_index.py
├── compare_chunk_sizes.py
├── examples.md
├── pyproject.toml
├── uv.lock
├── .gitignore
└── README.md
```

## 7. Installation and Setup

### Requirements

- Python 3.14
- uv
- A Groq API key

### Clone the repository

```powershell
git clone YOUR_GITHUB_REPOSITORY_URL
cd agentic-ai-knowledge-base
```

### Install dependencies

```powershell
uv sync
```

### Configure the API key

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Never commit your `.env` file or expose your API key.

### Build the knowledge base index

```powershell
uv run build_index.py
```

This loads the Markdown documents, creates chunks, generates embeddings, and saves the index to `data/embeddings.json`.

The committed index can also be used directly without rebuilding it, provided the documents and index are unchanged.

## 8. Running the Application

Ask a question using:

```powershell
uv run ask.py "What are agentic AI systems?"
```

Other example questions:

```powershell
uv run ask.py "What are the main components of an AI agent architecture?"

uv run ask.py "How do AI agents use tools?"

uv run ask.py "What is the Model Context Protocol and why is it useful?"
```

Test the refusal behavior:

```powershell
uv run ask.py "What is the capital city of Mars?"
```

Expected refusal:

```text
The answer is not covered in the knowledge base.
```

## 9. Running Track B Comparison

Run:

```powershell
uv run compare_chunk_sizes.py
```

The script compares the two chunking configurations and evaluates retrieval against the selected test questions.

## 10. Tested Examples

Five tested examples, including the unsupported-question refusal, are documented in:

`examples.md`

They cover:
1. Agentic AI fundamentals
2. AI agent architecture
3. Tool and function calling
4. Model Context Protocol
5. Unsupported question refusal

## 11. Security

- API keys are stored in `.env`.
- `.env` is excluded through `.gitignore`.
- The virtual environment is excluded from Git.
- Python cache files are excluded.
- Returned citations are checked against retrieved chunks.

## 12. Limitations

- Answers depend on the information available in the local documents.
- Retrieval quality depends on document content, chunking, and similarity ranking.
- The similarity threshold may need adjustment for a different knowledge base.
- LLM responses can occasionally fail or be incomplete; the application includes error handling.
- Citation validation confirms that cited chunks were retrieved, but does not independently prove that every citation fully supports every claim.

## 13. Conclusion

This project demonstrates an end-to-end custom RAG pipeline using a local technical knowledge base, vector embeddings, cosine similarity retrieval, LLM-based answer generation, citation validation, and unsupported-question refusal.

The implementation also includes a comparison of two chunking configurations to evaluate retrieval behavior and justify the selected configuration.