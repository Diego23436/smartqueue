import { defineConfig } from "vitest/config";
import react from "@vitejs/plugin-react";

export default defineConfig({
  plugins: [react()],
  server: {
    proxy: {
      "/api/office": {
        target: "http://localhost:5001",
        rewrite: (path) => path.replace(/^\/api\/office/, ""),
      },
      "/api/ticket": {
        target: "http://localhost:5002",
        rewrite: (path) => path.replace(/^\/api\/ticket/, ""),
      },
    },
  },
  test: {
    environment: "jsdom",
    globals: true,
    setupFiles: ["./src/setupTests.js"],
  },
});
