# 🛍️ ShopAssist

### AI-Powered Customer Support Assistant

ShopAssist is a full-stack AI customer support application built to simulate an intelligent e-commerce support assistant.

It allows customers to communicate with an AI assistant, ask questions, and receive helpful responses about shopping and customer support.

🌐 **Live Demo:** https://shop-assist-ai-demo.onrender.com

---

## ✨ Features

- 🤖 AI-powered customer support
- 💬 Real-time chat interface
- 🧠 Conversation-aware architecture
- 👤 Anonymous browser sessions
- 🗄️ SQLite database for conversations and messages
- 🔐 Environment-based API key configuration
- 🎨 Responsive modern UI
- ⚡ Fast AI responses using Groq
- ☁️ Deployed to Render
- 🚀 Production server powered by Gunicorn

---

## 🛠️ Tech Stack

### Frontend

- HTML5
- CSS3
- JavaScript

### Backend

- Python
- Flask
- Gunicorn

### AI

- Groq API
- Llama / Groq-supported language model

### Database

- SQLite

### Deployment

- GitHub
- Render

---

## 🏗️ Project Structure

```text
ShopAssist/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── database/
│   ├── __init__.py
│   └── database.py
│
├── static/
│   ├── script.js
│   └── style.css
│
└── templates/
    └── index.html
