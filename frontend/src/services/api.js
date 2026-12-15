import axios from "axios";

const configuredBaseURL =
  import.meta.env.VITE_API_BASE_URL || "https://ecoguardian-ai-3fsj.onrender.com";
const apiBaseURL = `${configuredBaseURL
  .replace(/\/+$/, "")
  .replace(/\/api$/i, "")}/api/`;

const API = axios.create({
  baseURL: apiBaseURL,
});

export default API;
