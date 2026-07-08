/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        // Your VAULTIX dark theme colors
        background: "#111111",
        surface: "#1a1a1a",
        card: "#222222",
        border: "#2a2a2a",
        accent: "#22c55e",  // green for password strength
      },
      fontFamily: {
        sans: ["Inter", "system-ui", "sans-serif"],
      }
    },
  },
  plugins: [],
}