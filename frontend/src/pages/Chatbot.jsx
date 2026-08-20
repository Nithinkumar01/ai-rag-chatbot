import { useEffect, useRef, useState } from "react";
import { sendChatMessage } from "../services/chatService";
import "../styles/Chatbot.css";

function Chatbot() {
  const [messages, setMessages] = useState([
    {
      id: 1,
      role: "assistant",
      content:
        "Hello! 👋 I'm your RAG assistant. Ask me anything about the documents you uploaded.",
    },
  ]);

  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);

  const messagesEndRef = useRef(null);
  const inputRef = useRef(null);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({
      behavior: "smooth",
    });
  }, [messages, loading]);

  useEffect(() => {
    inputRef.current?.focus();
  }, []);

  const handleSend = async () => {
    const question = input.trim();

    if (!question || loading) {
      return;
    }

    const userMessage = {
      id: Date.now(),
      role: "user",
      content: question,
    };

    setMessages((prev) => [...prev, userMessage]);
    setInput("");
    setLoading(true);

    try {
      const response = await sendChatMessage(question);

      const botMessage = {
        id: Date.now() + 1,
        role: "assistant",
        content:
          response.answer ||
          response.response ||
          response.message ||
          "I couldn't find an answer.",
      };

      setMessages((prev) => [...prev, botMessage]);
    } catch (error) {
      console.error("Chat error:", error);

      setMessages((prev) => [
        ...prev,
        {
          id: Date.now() + 1,
          role: "assistant",
          content:
            "Sorry, I couldn't connect to the RAG backend. Please check whether the backend is running.",
          error: true,
        },
      ]);
    } finally {
      setLoading(false);
      inputRef.current?.focus();
    }
  };

  const handleKeyDown = (event) => {
    if (event.key === "Enter" && !event.shiftKey) {
      event.preventDefault();
      handleSend();
    }
  };

  const clearChat = () => {
    setMessages([
      {
        id: Date.now(),
        role: "assistant",
        content:
          "Chat cleared. 👋 Ask me something about your documents.",
      },
    ]);
    inputRef.current?.focus();
  };

  const suggestions = [
    "Summarize the uploaded document",
    "What are the main topics?",
    "Explain this document in simple terms",
  ];

  const useSuggestion = (text) => {
    setInput(text);
    inputRef.current?.focus();
  };

  return (
    <div className="chatbot-page">
      <div className="chatbot-container">

        {/* Header */}
        <header className="chatbot-header">
          <div className="bot-title-section">
            <div className="bot-avatar">
              <span>✦</span>
            </div>

            <div>
              <h1>RAG Assistant</h1>
              <div className="bot-status">
                <span className="status-dot"></span>
                Online
              </div>
            </div>
          </div>

          <button
            className="clear-button"
            onClick={clearChat}
            title="Clear conversation"
          >
            <span>⌫</span>
            Clear
          </button>
        </header>

        {/* Messages */}
        <main className="chat-messages">

          {messages.length === 1 && (
            <div className="welcome-section">
              <div className="welcome-icon">✦</div>

              <h2>How can I help you?</h2>

              <p>
                Ask questions about your uploaded documents and
                I'll find the relevant information using RAG.
              </p>

              <div className="suggestion-grid">
                {suggestions.map((suggestion) => (
                  <button
                    key={suggestion}
                    className="suggestion-card"
                    onClick={() => useSuggestion(suggestion)}
                  >
                    <span>{suggestion}</span>
                    <span className="suggestion-arrow">→</span>
                  </button>
                ))}
              </div>
            </div>
          )}

          <div className="message-list">
            {messages.map((message) => (
              <div
                key={message.id}
                className={`message-row ${
                  message.role === "user"
                    ? "user-row"
                    : "assistant-row"
                }`}
              >
                {message.role === "assistant" && (
                  <div className="message-avatar bot-message-avatar">
                    ✦
                  </div>
                )}

                <div
                  className={`message-bubble ${
                    message.role === "user"
                      ? "user-message"
                      : "assistant-message"
                  } ${
                    message.error ? "error-message" : ""
                  }`}
                >
                  <div className="message-content">
                    {message.content}
                  </div>
                </div>

                {message.role === "user" && (
                  <div className="message-avatar user-message-avatar">
                    U
                  </div>
                )}
              </div>
            ))}

            {loading && (
              <div className="message-row assistant-row">
                <div className="message-avatar bot-message-avatar">
                  ✦
                </div>

                <div className="message-bubble assistant-message typing-bubble">
                  <span></span>
                  <span></span>
                  <span></span>
                </div>
              </div>
            )}

            <div ref={messagesEndRef}></div>
          </div>
        </main>

        {/* Input */}
        <footer className="chat-input-area">
          <div className="input-wrapper">

            <textarea
              ref={inputRef}
              value={input}
              onChange={(event) => setInput(event.target.value)}
              onKeyDown={handleKeyDown}
              placeholder="Ask something about your documents..."
              rows={1}
              disabled={loading}
            />

            <button
              className="send-button"
              onClick={handleSend}
              disabled={!input.trim() || loading}
              title="Send message"
            >
              {loading ? "..." : "↑"}
            </button>
          </div>

          <div className="input-footer">
            <span>
              Powered by your RAG pipeline
            </span>

            <span>
              Enter to send · Shift + Enter for new line
            </span>
          </div>
        </footer>

      </div>
    </div>
  );
}

export default Chatbot;
