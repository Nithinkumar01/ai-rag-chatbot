import StatCard from '../components/ui/StatCard';

export default function DashboardPage() {
  return (
    <div className="page">
      <div className="page-header">
        <div>
          <h1>Dashboard</h1>
          <p>Overview of users, chats, documents and system health.</p>
        </div>
      </div>

      <div className="stats-grid">
        <StatCard label="Total Users" value="12,540" change="+12% this month" />
        <StatCard label="Chats Today" value="3,280" change="+8% from yesterday" />
        <StatCard label="Documents" value="842" change="+24 uploaded" />
        <StatCard label="Success Rate" value="98.2%" change="Stable" />
      </div>

      <div className="grid-2">
        <div className="card chart-card">
          <h3>Weekly Conversations</h3>
          <div className="fake-chart">
            <div style={{ height: '42%' }}></div>
            <div style={{ height: '58%' }}></div>
            <div style={{ height: '64%' }}></div>
            <div style={{ height: '60%' }}></div>
            <div style={{ height: '76%' }}></div>
            <div style={{ height: '68%' }}></div>
            <div style={{ height: '72%' }}></div>
          </div>
        </div>

        <div className="card activity-card">
          <h3>Recent Activity</h3>
          <ul className="activity-list">
            <li><span>User uploaded a PDF</span><small>2 min ago</small></li>
            <li><span>New conversation started</span><small>8 min ago</small></li>
            <li><span>Admin changed settings</span><small>20 min ago</small></li>
            <li><span>System backup completed</span><small>1 hour ago</small></li>
          </ul>
        </div>
      </div>
    </div>
  );
}
