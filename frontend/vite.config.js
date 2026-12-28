import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

// In dev, /api requests are proxied to the FastAPI backend so no CORS setup is needed.
export default defineConfig({
  plugins: [react()],
  server: {
    proxy: {
      // 127.0.0.1 rather than localhost: Docker Desktop on Windows can stall IPv6 connections.
      "/api": "http://127.0.0.1:8000",
    },
  },
});
