export default function ConversationsPage() {
  return (
    <div className="page">
      <div className="page-header">
        <div>
          <h1>Conversations</h1>
          <p>Review AI chat conversations.</p>
        </div>
      </div>

      <div className="chat-layout">
        <div className="card chat-list">
          <div className="chat-item active">Order issue</div>
          <div className="chat-item">Pricing question</div>
          <div className="chat-item">Document upload</div>
          <div className="chat-item">Account access</div>
        </div>

        <div className="card chat-window">
          <div className="message user">Hi, I need help with my order.</div>
          <div className="message bot">Sure, please share your order number.</div>
          <div className="message user">#45321</div>
          <div className="message bot">Thanks. I found the order and it is currently in transit.</div>

          <div className="chat-input">
            <input className="input" placeholder="Type a reply..." />
            <button className="primary-btn">Send</button>
          </div>
        </div>
      </div>
    </div>
  );
}
