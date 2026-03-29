# 🚀 LLM FastAPI API

A simple and secure API to interact with an AI model using FastAPI and Ollama.

## 🔧 Features

* FastAPI backend
* API key authentication
* Credit-based usage system
* Local LLM integration (Ollama)

## 📦 Tech Stack

* Python
* FastAPI
* Ollama
* Requests

## ⚙️ Setup

```bash
pip install -r requirements.txt
```

Create `.env` file:

```
API_KEY=your-secret-key
```

Run server:

```bash
uvicorn main:app --reload
```

## 🧪 Test API

```bash
python test-api.py
```

## 🔐 Security

* Uses API key authentication
* Credits system to limit usage
* `.env` file for secrets (not uploaded)

## 📌 Endpoint

POST `/generate`

Example:

```
http://127.0.0.1:8000/generate?prompt=Hello
```
---- Made for learning and building AI APIs 🚀
