# Documentação Técnica — Frontend (AnalisaAI)

**Instituição:** Universidade Federal do Ceará (UFC) — Campus de Crateús  
**Documento:** Knowledge Transfer (KT) | Projeto Integrador II (2026.2) | Equipe 9  
**Escopo:** Mapeamento de Telas, Rotas, Perfis Autorizados e Requisitos Funcionais Atendidos  
**Referências:** Matriz de Rastreabilidade e Arquitetura de Requisitos (v2.1) e Matriz de Autorização por Perfil — REQ-04 (v2.0)

---

## 1. Visão Geral do Roteamento e Controle de Acesso

O mapeamento de interfaces e permissões no frontend (`web/src/routes/AppRoutes.jsx`) é estruturado em três níveis:

* **Rotas Públicas:** Acessíveis sem autenticação prévia para apresentação inicial da plataforma (`LandingPage`), autenticação (`Login`), recuperação de credenciais (`EsqSenha`) e fluxos de cadastro (`Cadastrar`, `OpcoesCad`, `CadastroProdutor` e `CadastroTecnico`).
* **Rotas Protegidas (`ProtectedRoute`):** Envolvidas pelo componente `web/src/components/ProtectedRoute.jsx`, que exige sessão autenticada (`isAuthenticated` ou token ativo no estado global / `localStorage`), redirecionando usuários não autenticados para `/login` com preservação da rota de origem.
* **Navegação Dinâmica por Perfil (`MenuLateral` e RBAC):** O componente `web/src/pages/MenuLateral/MenuLateral.jsx` adapta o destino da tela inicial (`/admin` para Administrador/Superadmin, `/homeTecnico` para Técnico Agrícola e `/home` para Produtor Rural), exibe o atalho **Fila de Trabalho** (`/fila-trabalho`) apenas para perfis técnicos/administrativos e alterna o rótulo de `/historico` entre *Histórico* (Produtor) e *Plantas Submetidas* (Técnico/Admin). A autorização definitiva por papel (RBAC) é validada pelos middlewares da API REST via token JWT.
* **Rota de Fallback (`*`):** Redireciona qualquer URL inexistente para `/` (`LandingPage`)[cite: 1, 2].

---

## 2. Mapeamento de Telas, Rotas, Perfis e Requisitos Atendidos

### 2.1. Telas Públicas (Acesso sem Autenticação)

| Tela (Componente) | Rota | Perfis Autorizados | Requisitos Atendidos |
| :--- | :--- | :--- | :--- |
| `LandingPage` | `/` | Visitante / Público geral | RF017 |
| `Login` | `/login` | Visitante (Cliente, Técnico, Admin, Superadmin) | RF002 |
| `EsqSenha` | `/esqSenha` | Visitante (Cliente, Técnico, Admin, Superadmin) | RF011 |
| `Cadastrar` | `/cadastro` | Visitante / Cliente (Produtor Rural) | RF001 |
| `OpcoesCad` | `/opcoesCadastro` | Visitante (seleção de perfil) | RF001 |
| `CadastroProdutor` | `/cadastroProdutor` | Visitante / Cliente (Produtor Rural) | RF001 (com consentimento LGPD) |
| `CadastroTecnico` | `/cadastroTecnico` | Visitante / Técnico Agrícola *(criação restrita a Superadmin na API)* | RF001[cite: 1, 2] |

### 2.2. Telas Protegidas e Componentes Transversais (Autenticação Obrigatória)

| Tela / Componente | Rota | Perfis Autorizados | Requisitos Atendidos |
| :--- | :--- | :--- | :--- |
| `Home` | `/home` | Cliente (Produtor Rural), Superadmin | RF003, RF004, RF005, RF015 |
| `HomeTecnico` | `/homeTecnico` | Técnico Agrícola, Superadmin | RF003, RF004, RF012, RF015 |
| `EditarPerfil` | `/editar-perfil` | Cliente, Técnico Agrícola, Superadmin | RF006 |
| `AlterarSenha` | `/alterar-senha` | Cliente, Técnico Agrícola, Superadmin | RF006, RF011 |
| `Propriedade` | `/propriedade` | Cliente (Produtor Rural), Superadmin | RF001, RF006 |
| `Historico` | `/historico` | Cliente (*Histórico*); Técnico, Admin e Superadmin (*Plantas Submetidas*) | RF007, RF015 |
| `Resultado` | `/resultado/:id` | Cliente, Técnico Agrícola, Superadmin | RF005, RF015 |
| `Retorno` | `/retorno/:id` | Cliente, Técnico Agrícola, Superadmin | RF005, RF007 |
| `TecnicoFilaTrabalho` | `/fila-trabalho` | Técnico Agrícola, Admin, Superadmin | RF013, RF014 |
| `TecnicoRevisaoDiagnostico` | `/revisao-diagnostico` | Técnico Agrícola, Superadmin | RF013, RF014 |
| `Admin` | `/admin` | Administrador, Superadmin | RF009, RF010, RF016 |
| `CadastroAdmin` | `/cadastroAdmin` | Administrador (rota), Superadmin *(exclusivo na regra de negócio)* | RF001, RF009 |
| `ListUsers` | `/listUsers` | Administrador, Superadmin | RF009 |
| `MenuLateral` *(componente)* | Navegação / Ação `"Sair"` | Todos os perfis autenticados | RF008 (Logout) |
| `Fallback (*)` | `*` → `/` | Público / Todos os usuários | RF017 (redirecionamento padrão)[cite: 2, 3] |

---

## 3. Legenda dos Requisitos Funcionais Referenciados

* **RF001:** Cadastro de Usuários
* **RF002:** Login no Sistema
* **RF003:** Realizar Envio de Imagens
* **RF004:** Validação de Formato e Tamanho
* **RF005:** Identificação das Plantas (IA)
* **RF006:** Configuração de Perfil
* **RF007:** Listagem de Histórico
* **RF008:** Logout do Sistema
* **RF009:** Gerenciar Usuários
* **RF010:** Monitoramento do Uso do Sistema
* **RF011:** Recuperação de Senha ou PIN
* **RF012:** Cadastro de Espécies
* **RF013:** Revisão e Validação de Espécies
* **RF014:** Revisão de Identificações da IA
* **RF015:** Consulta de Informações sobre Espécies
* **RF016:** Gerenciamento de Espécies e Configurações
* **RF017:** Exibição de Tela de Apresentação do Sistema[cite: 3]

---

> *Este documento foi devidamente revisado e validado por **Ronie de Souza Almeida**, garantindo a precisão técnica e o alinhamento com a implementação atual do sistema.*[cite: 3]
