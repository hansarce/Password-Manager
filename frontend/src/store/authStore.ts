import { create } from "zustand"
import { User } from "../types"

interface AuthState {
  user: User | null
  token: string | null
  isAuthenticated: boolean

  // Actions
  setAuth: (user: User, token: string) => void
  logout: () => void
}

export const useAuthStore = create<AuthState>((set) => ({
  // Initial state — read from localStorage so
  // user stays logged in after page refresh
  user: JSON.parse(localStorage.getItem("user") || "null"),
  token: localStorage.getItem("access_token"),
  isAuthenticated: !!localStorage.getItem("access_token"),

  setAuth: (user, token) => {
    // Save to localStorage for persistence
    localStorage.setItem("access_token", token)
    localStorage.setItem("user", JSON.stringify(user))

    set({ user, token, isAuthenticated: true })
  },

  logout: () => {
    // Clear everything
    localStorage.removeItem("access_token")
    localStorage.removeItem("user")

    set({ user: null, token: null, isAuthenticated: false })
  },
}))