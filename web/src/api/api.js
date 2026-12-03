
import axios from "axios";
import useAuthStore from "../stores/authStore";

const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL || "/api",
  headers: {
    "Content-Type": "application/json",
  },
});

api.interceptors.request.use((config) => {
  const url = config.url?.replace(/^\/+/, "").split("?")[0];
  const metodo = config.method?.toLowerCase();

  const ehLogin = url?.includes("users/login");
  const ehCadastro = url === "users/" && metodo === "post";

  // Login e cadastro são operações públicas.
  // Não devem enviar um token antigo ou expirado.
  if (ehLogin || ehCadastro) {
    return config;
  }

  const token = useAuthStore.getState().token;

  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }

  return config;
});

export default api;
