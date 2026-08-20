import Table from '../components/ui/Table';

const columns = ['Name', 'Email', 'Role', 'Status','kumar'];
const rows = [
  ['Nithin', 'nithin@gmail.com', 'Admin', 'Active','()()('],
  ['Rahul', 'rahul@gmail.com', 'User', 'Active','099090'],
  ['Priya', 'priya@gmail.com', 'User', 'Inactive','9090'],
  ['Sana', 'sana@gmail.com', 'Moderator', 'Active','09090'],
];

export default function UsersPage() {
  return (
    <div className="page">
      <div className="page-header">
        <div>
          <h1>Users</h1>
          <p>Manage application users and roles.</p>
        </div>
        <button className="primary-btn">Add User</button>
      </div>

      <div className="card toolbar">
        <input className="input" placeholder="Search users..." />
        <button className="ghost-btn">Filter</button>
     	<button className="input"/>
	 </div>

      <Table columns={columns} rows={rows} />
    </div>
  );
}
