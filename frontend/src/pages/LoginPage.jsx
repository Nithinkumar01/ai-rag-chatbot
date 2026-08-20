export default function LoginPage() {
  return (
    <div className="auth-page">
      <div className="card auth-card">
        <h1>Welcome back</h1>
        <p>Sign in to continue</p>
        <input className="input" placeholder="Email" />
        <input className="input" placeholder="Password" type="password" />
        <button className="primary-btn full">Login</button>
      </div>
    </div>
  );
}
