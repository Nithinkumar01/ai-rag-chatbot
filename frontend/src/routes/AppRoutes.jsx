import { Routes, Route, Navigate } from 'react-router-dom'
import LoginPage from '../pages/LoginPage'
import DashboardPage from '../pages/DashboardPage'
import UsersPage from '../pages/UsersPage'
import ConversationsPage from '../pages/ConversationsPage'
import DocumentsPage from '../pages/DocumentsPage'
import SettingsPage from '../pages/SettingsPage'
import Chatbot from "../pages/Chatbot";
import MainLayout from '../components/layout/MainLayout'

export default function AppRoutes() {
  const isAuthenticated = true

  if (!isAuthenticated) {
    return (
      <Routes>
        <Route path="*" element={<LoginPage />} />
      </Routes>
    )
  }

  return (
    <MainLayout>
      <Routes>
        <Route path="/" element={<Navigate to="/dashboard" />} />
        <Route path="/dashboard" element={<DashboardPage />} />
        <Route path="/users" element={<UsersPage />} />
        <Route path="/conversations" element={<ConversationsPage />} />
        <Route path="/documents" element={<DocumentsPage />} />
        <Route path="/settings" element={<SettingsPage />} />
	<Route path="/chatbot" element={<Chatbot />} />

      </Routes>
    </MainLayout>
  )
}
