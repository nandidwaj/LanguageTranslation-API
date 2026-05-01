# 🌍 LangChain Translation API

A simple end-to-end LLM application that translates text into any target language using **LangChain**, **Groq (LLM)**, **FastAPI**, and **Streamlit**.

---

## 🚀 Features

* 🔗 Built using LangChain Expression Language (LCEL)
* ⚡ Fast inference using Groq (LLaMA 3.1 model)
* 🌐 REST API powered by FastAPI
* 🎯 Interactive UI with Streamlit
* 🔄 Dynamic language translation support

---

## 🏗️ Project Architecture

User Input (Streamlit UI)
↓
FastAPI Endpoint (/chain/invoke)
↓
LangChain Pipeline (Prompt → Model → Parser)
↓
Translated Output

---

## 📂 Project Structure

```
project/
│
├── app.py                # FastAPI backend
├── client.py             # Streamlit frontend
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/nandidwaj/langchain-translation-api.git
cd langchain-translation-api
```

### 2. Create virtual environment

```bash
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔐 Environment Variables

Create a `.env` file and add:

```
GROQ_API_KEY=your_api_key_here
```

---

## ▶️ Running the Application

### Start FastAPI Server

```bash
python app.py
```

Server runs at:

```
http://127.0.0.1:8000
```

---

### Start Streamlit UI

```bash
streamlit run client.py
```

---

## 📡 API Endpoint

### POST `/chain/invoke`

#### Request Body:

```json
{
  "input": {
    "language": "French",
    "text": "Hello"
  }
}
```

#### Response:

```json
{
  "output": "Bonjour"
}
```

---

## 🧠 Tech Stack

* LangChain
* Groq (LLaMA 3.1)
* FastAPI
* Streamlit
* Python