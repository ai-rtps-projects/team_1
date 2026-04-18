import React, { useState } from "react";

const API_URL = "http://127.0.0.1:8000/api/chat";

export default function ChatWidget() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");

  const send = async () => {
    if (!input) return;

    const userMsg = { role: "user", content: input };
    setMessages([...messages, userMsg]);

    const res = await fetch(API_URL, {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({ message: input })
    });

    const data = await res.json();

    setMessages(prev => [
      ...prev,
      { role: "bot", content: data.reply }
    ]);

    setInput("");
  };

  return (
    <div>
      <h2>AdityaMart Chatbot</h2>

      <div style={{height: "300px", overflowY: "scroll"}}>
        {messages.map((m, i) => (
          <p key={i}><b>{m.role}:</b> {m.content}</p>
        ))}
      </div>

      <input value={input} onChange={e => setInput(e.target.value)} />
      <button onClick={send}>Send</button>
    </div>
  );
}
