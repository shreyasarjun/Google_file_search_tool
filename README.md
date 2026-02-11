# 📂 Google File Search Tool (Gemini RAG)

A simple Streamlit application that allows you to upload a PDF document and chat with it using **Google Gemini File Search**.

This project demonstrates how to build a Retrieval-Augmented Generation (RAG) system using Gemini’s File Search Store — without using internet search.

---

## 🚀 Features

- Upload PDF documents
- Automatically create a Gemini File Search Store
- Ask questions directly from the document
- Answers generated only from uploaded knowledge base
- Clean Streamlit UI
- Modular project structure

---

## 🛠 Tech Stack

- Python 3.11+
- Google Gemini (`google-genai`)
- Streamlit
- python-dotenv

---

## 📁 Project Structure

google_gemini_rag/
│
├── app.py # Streamlit UI
├── rag/
│ ├── gemini_client.py # Gemini client setup
│ ├── file_store.py # File upload & store logic
│ └── rag_chat.py # Question answering logic
│
├── .env
├── requirements.txt
└── README.md



---

## 🔐 Setup Instructions

### 1️⃣ Clone the repository

```bash
git clone <your-repo-url>
cd google_gemini_rag


streamlit run app.py


