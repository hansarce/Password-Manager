import { BrowserRouter, Routes, Route, Navigate } from "react-router-dom"
import { useAuthStore } from "./store/authStore"

// Pages (we'll create these next)
import LoginPage from "./pages/LoginPage"
import DashboardPage from "./pages/DashboardPage"
import VaultPage from "./pages/VaultPage"
import GeneratorPage from "../frontend/src"
import SecurityCodesPage from "./pages/SecurityCodesPage"

// Layout (we'll create this next)
import AppLayout from "./components/layout/AppLayout"

// ── Protected Route ───────────────────────
// If user is not logged in, redirect to /login
function ProtectedRoute({ children }: { children: React.ReactNode }) {
  const { isAuthenticated } = useAuthStore()
  return isAuthenticated ? <>{children}</> : <Navigate to="/login" />
}

export default function App() {
  return (
    <BrowserRouter>
      <Routes>
        {/* Public route */}
        <Route path="/login" element={<LoginPage />} />

        {/* Protected routes — require login */}
        <Route
          path="/"
          element={
            <ProtectedRoute>
              <AppLayout />
            </ProtectedRoute>
          }
        >
          <Route index element={<Navigate to="/dashboard" />} />
          <Route path="dashboard" element={<DashboardPage />} />
          <Route path="vault" element={<VaultPage />} />
          <Route path="generator" element={<GeneratorPage />} />
          <Route path="codes" element={<SecurityCodesPage />} />
        </Route>
      </Routes>
    </BrowserRouter>
  )
}