export default function Navbar() {
  return (
    <header className="navbar">
      <div>
        <div className="navbar-title">AI Support Dashboard</div>
        <div className="navbar-subtitle">React + Vite + FastAPI</div>
      </div>
      <div className="navbar-actions">
        <button className="ghost-btn">Dark</button>
        <button className="primary-btn">Logout</button>
      </div>
    </header>
  );
}
