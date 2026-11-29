import { useEffect, useState, useMemo } from "react";
import { useNavigate } from "react-router-dom";
import api from "../../api/api";
import useAuthStore from "../../stores/authStore";
import MenuLateral from "../MenuLateral/MenuLateral";
import logoClara from "../../assets/images/Logo-AnalisaAI.png";
import "./Admin.css";

const userStatusLabels = {
  0: "Inativo",
  1: "Ativo",
  2: "Bloqueado",
};

const userRoleLabels = {
  produtor: "Agricultor(a)",
  agricultor: "Agricultor(a)",
  tecnico: "Técnico(a)",
  admin: "Administrador(a)",
  superadmin: "Superadministrador(a)",
};

function formatRole(userItem) {
  const rawRole = String(
    userItem.role || userItem.type || userItem.user_type || ""
  ).toLowerCase();
  if (userRoleLabels[rawRole]) return userRoleLabels[rawRole];
  if (rawRole) return rawRole.charAt(0).toUpperCase() + rawRole.slice(1);
  return "Agricultor(a)";
}

function formatPhone(userItem) {
  return (
    userItem.phone ||
    userItem.telefone ||
    userItem.cellphone ||
    "(XX) XXXXX-XXXX"
  );
}

export default function Admin() {
  const navigate = useNavigate();
  const { user } = useAuthStore();

  const [menuAberto, setMenuAberto] = useState(false);
  const [users, setUsers] = useState([]);
  const [searchTerm, setSearchTerm] = useState("");
  const [loading, setLoading] = useState(true);
  const [updatingId, setUpdatingId] = useState(null);
  const [error, setError] = useState("");

  useEffect(() => {
    async function fetchUsers() {
      setLoading(true);
      setError("");

      try {
        const params = user?.id ? { requested_by: user.id } : {};
        const response = await api.get("users/", { params });
        setUsers(Array.isArray(response.data) ? response.data : []);
      } catch (err) {
        console.error(err);
        setError("Não foi possível carregar os usuários.");
      } finally {
        setLoading(false);
      }
    }

    fetchUsers();
  }, [user?.id]);

  const filteredUsers = useMemo(() => {
    const query = searchTerm.trim().toLowerCase();
    if (!query) return users;

    return users.filter((item) => {
      const name = String(item.name || "").toLowerCase();
      const phone = String(formatPhone(item)).toLowerCase();
      return name.includes(query) || phone.includes(query);
    });
  }, [users, searchTerm]);

  async function handleToggleStatus(userItem) {
    const isCurrentlyActive = Number(userItem.status) === 1;
    const nextStatus = isCurrentlyActive ? 2 : 1;

    setUpdatingId(userItem.id);
    setUsers((prev) =>
      prev.map((item) =>
        item.id === userItem.id ? { ...item, status: nextStatus } : item
      )
    );

    try {
      await api.patch(`users/${userItem.id}/`, {
        status: nextStatus,
        ...(user?.id ? { requested_by: user.id } : {}),
      });
    } catch (err) {
      console.error(err);
      setUsers((prev) =>
        prev.map((item) =>
          item.id === userItem.id ? { ...item, status: userItem.status } : item
        )
      );
      setError("Não foi possível atualizar o status do usuário.");
    } finally {
      setUpdatingId(null);
    }
  }

  return (
    <div className="admin-container">
      <header id="cabecalho" className="cabecalho-confirmacao">
        <div className="cabecalho-esquerda">
          <button
            type="button"
            className="botao-menu-confirmacao"
            onClick={() => setMenuAberto(true)}
            aria-label="Abrir menu"
          >
            <span></span>
            <span></span>
            <span></span>
          </button>

          <div
            className="logo-confirmacao"
            onClick={() => navigate("/home")}
            style={{ cursor: "pointer" }}
          >
            <img
              className="logo-texto"
              src={logoClara}
              alt="AnalisaAI"
              style={{ height: "30px", width: "auto" }}
            />
          </div>
        </div>
      </header>

      <main className="admin-content">
        <h1 className="admin-page-title">GERENCIAMENTO DE USUÁRIOS</h1>

        <div className="admin-toolbar">
          <div className="admin-search-box">
            <input
              type="text"
              className="admin-search-input"
              placeholder="Pesquise por nome ou telefone..."
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
            />
            <span className="admin-search-icon" aria-hidden="true">
              <svg
                width="18"
                height="18"
                viewBox="0 0 24 24"
                fill="none"
                stroke="currentColor"
                strokeWidth="2.3"
              >
                <circle cx="11" cy="11" r="7" />
                <line x1="20" y1="20" x2="16.2" y2="16.2" />
              </svg>
            </span>
          </div>

          <button
            type="button"
            className="btn-new-admin"
            onClick={() => navigate("/cadastroAdmin")}
          >
            <span>Novo administrador</span>
            <svg
              width="17"
              height="17"
              viewBox="0 0 24 24"
              fill="none"
              stroke="currentColor"
              strokeWidth="2.2"
            >
              <path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2" />
              <circle cx="9" cy="7" r="4" />
              <line x1="19" y1="8" x2="19" y2="14" />
              <line x1="16" y1="11" x2="22" y2="11" />
            </svg>
          </button>
        </div>

        {error && <p className="error-message">{error}</p>}

        <div className="admin-table-wrapper">
          <table className="admin-users-table">
            <thead>
              <tr>
                <th>Nome/Telefone</th>
                <th>Perfil</th>
                <th>Status</th>
                <th>Ações</th>
              </tr>
            </thead>
            <tbody>
              {loading ? (
                <tr>
                  <td colSpan="4" className="admin-empty-row">
                    Carregando usuários...
                  </td>
                </tr>
              ) : filteredUsers.length > 0 ? (
                filteredUsers.map((userItem) => {
                  const isActive = Number(userItem.status) === 1;
                  const statusText =
                    userStatusLabels[userItem.status] ||
                    (isActive ? "Ativo" : "Bloqueado");

                  return (
                    <tr key={userItem.id} className="user-row">
                      <td>
                        <div className="user-identity">
                          <span className="user-name">
                            {userItem.name || "Sem nome"}
                          </span>
                          <span className="user-phone">
                            {formatPhone(userItem)}
                          </span>
                        </div>
                      </td>
                      <td>
                        <span className="user-role">
                          {formatRole(userItem)}
                        </span>
                      </td>
                      <td>
                        <span
                          className={`status-badge ${
                            isActive ? "ativo" : "bloqueado"
                          }`}
                        >
                          <span className="status-dot" />
                          {statusText}
                        </span>
                      </td>
                      <td>
                        <button
                          type="button"
                          className={`status-toggle ${
                            isActive ? "ativo" : "bloqueado"
                          }`}
                          onClick={() => handleToggleStatus(userItem)}
                          disabled={updatingId === userItem.id}
                          aria-label={
                            isActive ? "Bloquear usuário" : "Ativar usuário"
                          }
                          title={
                            isActive ? "Bloquear usuário" : "Ativar usuário"
                          }
                        >
                          <span className="status-toggle-thumb">
                            {isActive ? "✓" : "✕"}
                          </span>
                        </button>
                      </td>
                    </tr>
                  );
                })
              ) : (
                <tr>
                  <td colSpan="4" className="admin-empty-row">
                    Nenhum usuário encontrado.
                  </td>
                </tr>
              )}
            </tbody>
          </table>
        </div>
      </main>

      <MenuLateral menuAberto={menuAberto} setMenuAberto={setMenuAberto} />
    </div>
  );
}