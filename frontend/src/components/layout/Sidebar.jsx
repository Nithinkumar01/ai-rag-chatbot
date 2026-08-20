import { NavLink } from 'react-router-dom';

const links = [
  { to: '/dashboard', label: 'Dashboard' },
  { to: '/users', label: 'Users' },
  { to: '/conversations', label: 'Conversations' },
  { to: '/documents', label: 'Documents' },
  { to: '/settings', label: 'Settings' },
   { to: '/chatbot', label: 'chatbot' },
];

export default function Sidebar() {
  return (
    <aside className="sidebar">
      <div className="sidebar-brand">AI Dashboard</div>
      <nav className="sidebar-nav">
        {links.map(link => (
          <NavLink
            key={link.to}
            to={link.to}
            className={({ isActive }) => isActive ? 'sidebar-link active' : 'sidebar-link'}
          >
            {link.label}
          </NavLink>
        ))}
      </nav>
    </aside>
  );
}
