import { useEffect, useState } from "react";
import "./App.css";

function App() {
  const [input, setInput] = useState("");
  const [chat, setChat] = useState(() => {
    const saved = localStorage.getItem("chat_history");
    return saved ? JSON.parse(saved) : [];
  });

  useEffect(() => {
    localStorage.setItem("chat_history", JSON.stringify(chat));
  }, [chat]);

  const sendMessage = async () => {
    if (!input.trim()) return;

    const updatedMessages = [...chat, { role: "user", content: input }];

    const res = await fetch("http://localhost:8000/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ messages: updatedMessages })
    });

    const data = await res.json();
    setChat([...updatedMessages, { role: "assistant", content: data.response }]);
    setInput("");
  };

  const clearChat = () => {
    localStorage.removeItem("chat_history");
    setChat([]);
  };

  return (
    <div className="container">
      <h1>LangGraph Chatbot 🤖</h1>

      <button onClick={clearChat} style={{ marginBottom: "10px" }}>
        🗑️ Clear Chat History
      </button>

      <div className="chat-box">
        {chat.map((msg, i) => (
          <div key={i}>
            <p><strong>{msg.role === "user" ? "You" : "Bot"}:</strong> {msg.content}</p>
          </div>
        ))}
      </div>

      <div className="input-area">
        <input
          type="text"
          placeholder="Type your message..."
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={(e) => e.key === "Enter" && sendMessage()}
        />
        <button onClick={sendMessage}>Send</button>
      </div>
    </div>
  );
}

export default App;
