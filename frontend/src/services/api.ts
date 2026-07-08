import axios from "axios"

// Base URL of your FastAPI backend
const BASE_URL = "http://127.0.0.1:8000/api/v1"

// Create axios instance with default config
const api = axios.create({
  baseURL: BASE_URL,
  headers: {
    "Content-Type": "application/json",
  },
})

// ── Request Interceptor ───────────────────
// Runs before every request
// Automatically adds the JWT token to every request
// So you never have to manually add it in each function
api.interceptors.request.use((config) => {
  const token = localStorage.getItem("access_token")
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})

// ── Response Interceptor ──────────────────
// Runs after every response
// If we get 401 (unauthorized), token expired
// Clear storage and redirect to login
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem("access_token")
      localStorage.removeItem("user")
      window.location.href = "/login"
    }
    return Promise.reject(error)
  }
)

export default api