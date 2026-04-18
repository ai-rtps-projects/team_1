🛒 AdityaMart AI Customer Support Chatbot

👥 Team 1

- Abinaya S
- Adhithyan L
- Aditya Chaurasiya

---

📌 Project Overview

AdityaMart AI Chatbot is an intelligent customer support assistant built for an e-commerce platform.
It uses Google Gemini LLM, FastAPI backend, and React frontend to deliver real-time responses.

---

🎯 Objectives

- Provide 24/7 customer support
- Handle order tracking queries
- Answer FAQs using AI
- Deliver human-like conversation

---

🏗️ Tech Stack

- Frontend: React + Vite + Tailwind CSS
- Backend: FastAPI (Python)
- AI Model: Google Gemini
- Database: JSON Knowledge Base

---

⚙️ Features

- 🤖 AI-powered chatbot (Gemini)
- 📦 Order tracking via Order ID
- 💬 Natural language responses
- 🔁 Human agent fallback
- ⚡ FastAPI REST API

---

🔄 Workflow

1. User sends message
2. Backend checks for Order ID
3. If found → returns order details
4. Else → sends query to Gemini
5. Response displayed in UI

---

▶️ How to Run

Backend

cd backend
pip install fastapi uvicorn python-dotenv google-generativeai
uvicorn main:app --reload

Frontend

cd frontend
npm install
npm run dev

---

📊 Output

The chatbot provides:

- Order status
- Product details
- Refund policies
- Shipping info

---

⚠️ Limitations

- Uses static JSON data
- No real database integration
- Depends on Gemini API

---

🚀 Future Enhancements

- Database integration (MongoDB/MySQL)
- Multi-language support
- Voice chatbot
- Mobile app

---

✅ Result

The AdityaMart AI chatbot was successfully implemented and tested using FastAPI, React, and Gemini AI.
