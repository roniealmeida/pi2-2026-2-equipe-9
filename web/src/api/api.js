import axios from "axios";
import useAuthStore from "../stores/authStore";

const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL || "/api",
});

api.interceptors.request.use((config) => {
  // Se for FormData (upload de arquivo), remove o Content-Type para o navegador definir o boundary automaticamente
  if (typeof FormData !== "undefined" && config.data instanceof FormData) {
    if (config.headers?.delete) {
      config.headers.delete("Content-Type");
    } else if (config.headers) {
      delete config.headers["Content-Type"];
    }
  }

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