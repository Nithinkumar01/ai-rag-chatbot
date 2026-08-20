export default function SettingsPage() {
  return (
    <div className="page">
      <div className="page-header">
        <div>
          <h1>Settings</h1>
          <p>Manage profile and application preferences.</p>
        </div>
      </div>

      <div className="card settings-card">
        <div className="form-group">
          <label>Full Name</label>
          <input className="input" defaultValue="Nithin Kumar" />
        </div>

        <div className="form-group">
          <label>Email</label>
          <input className="input" defaultValue="nithin@gmail.com" />
        </div>

        <div className="form-group">
          <label>Theme</label>
          <select className="input">
            <option>Light</option>
            <option>Dark</option>
          </select>
        </div>

        <button className="primary-btn">Save Changes</button>
      </div>
    </div>
  );
}
