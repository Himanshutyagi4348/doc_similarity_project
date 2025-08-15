# 🧠 Document Similarity Engine using Hugging Face Embeddings

This project demonstrates how to build a lightweight **Document Similarity Engine** using **Hugging Face embedding models** and **cosine similarity** to semantically match queries to the most relevant documents.

---

## 🚀 Overview

Given a list of documents and a user query, this project:
- Converts both documents and the query into high-dimensional embeddings using a pre-trained model.
- Calculates cosine similarity between the query and each document.
- Returns the document that is most semantically similar to the query.

This is a fundamental use case in **search engines**, **recommendation systems**, **chatbots**, and **context-aware assistants**.

---

## 🛠️ Tech Stack

- 🧠 **Model**: `sentence-transformers/all-MiniLM-L6-v2` from Hugging Face
- 🔍 **Similarity Metric**: Cosine Similarity (`sklearn`)
- 🐍 **Language**: Python
- 🧰 **Libraries**:
  - `langchain_huggingface`
  - `scikit-learn`
  - `numpy`
  - `dotenv` (for environment management)

---

## 📂 Project Structure

```bash
📁 doc_similarity_project/
│
├── .env                      # API keys or environment variables
├── doc_similarity.py         # Main Python script
├── requirements.txt          # List of dependencies
└── README.md                 # Project documentation

📌 How It Works

Initialize the embedding model

Embed your documents

Embed your user query

Compute cosine similarity

Return the best matching document and its similarity score

Query: who is the best batsman
Most similar document: virat kohli is the best batsman
Similarity score: 0.8735

🔍 Future Improvements

Add top-K document retrieval

Use vector databases like FAISS for large-scale similarity

Add a Streamlit UI for interactive demos

Experiment with multilingual or domain-specific embeddings

📎 Resources

Hugging Face Transformers

Sentence Transformers

LangChain Documentation
