# Matriz de Autorização por Perfil (REQ-04)

**Projeto:** AnalisaAI — Identificação de Plantas Tóxicas  
**Instituição:** Universidade Federal do Ceará (UFC) — Campus Crateús / IFCE — Campus Crateús  
**Semestre:** 2026.2  
**Versão do Documento:** v2.0 (Atualizado em 03/12/2026)  

---

## 1. Visão Geral

Este documento detalha o mapeamento de **controle de acesso (RBAC — Role-Based Access Control)** do sistema **AnalisaAI**. O objetivo é especificar as permissões e restrições de cada perfil de usuário sobre as **telas (interfaces)** e **rotas da API (endpoints REST)** da aplicação, garantindo total alinhamento com a *Matriz de Rastreabilidade e Arquitetura de Requisitos*.

---

## 2. Perfis de Acesso

1. **Cliente (Produtor Rural):** Perfil externo focado na visualização da apresentação inicial do sistema, captura/upload de fotos de plantas tóxicas, consulta de resultados de análises, histórico de consultas, consulta à base oficial de espécies validadas e gestão do próprio perfil.
2. **Técnico Agrícola (Interno):** Perfil interno responsável pela curadoria técnica da base de conhecimento. Pode enviar imagens, cadastrar novas espécies, revisar e corrigir identificações realizadas pela inteligência artificial e validar registros antes de sua publicação oficial. Suas contas são criadas exclusivamente pelo Superadministrador.
3. **Administrador (Interno):** Perfil de gestão responsável por listar, buscar, bloquear e desbloquear usuários, além de monitorar as métricas de uso e os registros de auditoria (logs) da plataforma no painel administrativo.
4. **Superadministrador (Super Admin):** Perfil de mais alto nível no ecossistema, detentor de acesso completo a todas as funcionalidades operacionais, técnicas e administrativas do sistema, além de permissão exclusiva para gerenciar contas de Administradores e Técnicos Agrícolas, editar/excluir espécies da base e configurar parâmetros globais da plataforma.

---

## 3. Matriz de Autorização (Telas x Rotas x Perfis)

| RF | Módulo / Funcionalidade | Interface / Tela | Rota / Endpoint (API REST) | Cliente | Técnico Agrícola | Administrador | Superadmin |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| **RF017** | **Apresentação do Sistema** | Tela de Apresentação (*Onboarding*) | Acesso Inicial / Público | ✅ Permitido | ✅ Permitido | ✅ Permitido | ✅ Permitido |
| **RF001** | **Cadastro de Clientes** | Tela Inicial / Form. Cadastro | `POST /api/v1/users/register` | ✅ Permitido *(Público)* | ❌ Negado | ❌ Negado | ❌ Negado |
| **RF002** | **Autenticação (Login)** | Tela de Login | `POST /api/v1/auth/login` | ✅ Permitido | ✅ Permitido | ✅ Permitido | ✅ Permitido |
| **RF011** | **Recuperação de Senha/PIN** | Tela de Recuperação de Senha | `POST /api/v1/auth/recover-password` | ✅ Permitido | ✅ Permitido | ✅ Permitido | ✅ Permitido |
| **RF008** | **Logout (Encerrar Sessão)** | Opção "Sair" do Menu | `POST /api/v1/auth/logout` | ✅ Permitido | ✅ Permitido | ✅ Permitido | ✅ Permitido |
| **RF006** | **Configuração de Perfil** | Tela "Meu Perfil" | `PUT /api/v1/users/profile` | ✅ Permitido | ✅ Permitido | ❌ Negado | ✅ Permitido |
| **RF003 / RF004** | **Envio e Validação de Imagens** | Tela de Upload e Pré-visualização | `POST /api/v1/plants/analyze` | ✅ Permitido | ✅ Permitido | ❌ Negado | ✅ Permitido |
| **RF005** | **Resultado da Análise (IA)** | Tela de Resultado da Identificação | `GET /api/v1/plants/analyze/{id}` | ✅ Permitido | ✅ Permitido | ❌ Negado | ✅ Permitido |
| **RF007** | **Histórico de Consultas** | Tela "Meu Histórico" | `GET /api/v1/plants/history` | ✅ Permitido | ❌ Negado | ❌ Negado | ✅ Permitido |
| **RF015** | **Consulta de Espécies** | Catálogo / Detalhes da Espécie | `GET /api/v1/species`<br>`GET /api/v1/species/{id}` | ✅ Permitido *(Apenas validadas)* | ✅ Permitido | ❌ Negado | ✅ Permitido |
| **RF012** | **Cadastro de Espécies** | Área Técnica — Nova Espécie | `POST /api/v1/species` | ❌ Negado | ✅ Permitido | ❌ Negado | ✅ Permitido |
| **RF013** | **Revisão e Validação de Espécies** | Área Técnica — Fila de Validação | `PATCH /api/v1/species/{id}/status` | ❌ Negado | ✅ Permitido | ❌ Negado | ✅ Permitido |
| **RF014** | **Revisão de Identificações da IA** | Área Técnica — Auditoria da IA | `GET /api/v1/technician/analyses`<br>`PUT /api/v1/technician/analyses/{id}/review` | ❌ Negado | ✅ Permitido | ❌ Negado | ✅ Permitido |
| **RF009** | **Gestão de Usuários** | Painel Admin — Usuários | `GET /api/v1/admin/users`<br>`PATCH /api/v1/admin/users/{id}/status` | ❌ Negado | ❌ Negado | ✅ Permitido | ✅ Permitido |
| **RF010** | **Monitoramento e Logs** | Dashboard de Métricas e Logs | `GET /api/v1/admin/metrics`<br>`GET /api/v1/admin/logs` | ❌ Negado | ❌ Negado | ✅ Permitido | ✅ Permitido |
| **RF001 / RF009** | **Gestão de Contas Internas** | Painel Superadmin — Equipe Interna | `POST /api/v1/superadmin/users`<br>`DELETE /api/v1/superadmin/users/{id}` | ❌ Negado | ❌ Negado | ❌ Negado | ✅ Permitido *(Exclusivo)* |
| **RF016** | **Edição/Exclusão de Espécies e Configurações Globais** | Painel Superadmin — Base e Sistema | `PUT /api/v1/species/{id}`<br>`DELETE /api/v1/species/{id}`<br>`GET /api/v1/superadmin/settings`<br>`PUT /api/v1/superadmin/settings` | ❌ Negado | ❌ Negado | ❌ Negado | ✅ Permitido *(Exclusivo)* |

---

## 4. Regras de Segurança e Negócio Aplicadas

- **RN04 (Restrição de Criação de Contas Internas):** Administradores e Técnicos Agrícolas não podem se cadastrar publicamente; apenas o **Superadministrador** autenticado pode criar, editar privilégios ou revogar perfis internos via painel de gestão (`/superadmin/users`).
- **RN07 (Visibilidade da Base Oficial):** Clientes têm acesso de consulta (`GET /api/v1/species`) exclusivamente a registros de espécies cujo status esteja marcado como `validado`.
- **RNF004 (Controle de Acesso baseado em RBAC):** O middleware de autenticação da API valida o token JWT e o papel (`role`) do usuário, bloqueando automaticamente (HTTP `403 Forbidden`) qualquer tentativa de acesso não autorizado às rotas `/technician/*`, `/admin/*`, `/superadmin/*` ou às operações de escrita em `/species/*`.
- **RNF011 (Auditoria e Logs):** Todas as ações críticas de alteração de status de usuários, validação de espécies e configurações do Superadministrador geram registros de auditoria sem exposição de credenciais sensíveis.
- **Sessões Sensíveis:** A alteração de dados cadastrais sensíveis (ex.: senha ou PIN de 6 caracteres conforme **RN05**) exige validação da credencial atual.

---

## 5. Registro de Alterações

| Versão | Data | Descrição das Alterações |
| :--- | :--- | :--- |
| **v1.0** | — | Versão inicial contemplando os perfis Cliente, Administrador e Superadministrador. |
| **v2.0** | 03/12/2026 | Inclusão do perfil **Técnico Agrícola**; mapeamento completo das rotas de espécies, revisão de IA, logs e configurações globais (`RF001` a `RF017`); adição da **Tela de Apresentação (`RF017`)**; atualização das permissões do **Superadministrador** e alinhamento com `RN04`, `RN07`, `RNF004` e `RNF011`. |
