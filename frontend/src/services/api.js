import axios from "axios";

const API = axios.create({
  baseURL: "https://ecoguardian-ai-3fsj.onrender.com/api/",
});

export default API;
