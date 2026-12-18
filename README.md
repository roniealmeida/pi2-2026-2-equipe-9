# AnalisaAI

Plataforma web que ajuda produtores rurais da região de Crateús a **identificar plantas potencialmente tóxicas** para animais de criação a partir de fotografias, com uso de inteligência artificial (Google Gemini) e revisão de técnicos agrícolas.

Projeto Integrador II (PI-II) - Universidade Federal do Ceará (UFC), Campus Crateús - Semestre 2026.2 - Equipe 9.

---

## Sumário

1. [Funcionalidades](#1-funcionalidades)
2. [Perfis de acesso](#2-perfis-de-acesso)
3. [Tecnologias](#3-tecnologias)
4. [Estrutura do repositório](#4-estrutura-do-repositório)
5. [Como executar](#5-como-executar)
6. [Hospedagem](#6-hospedagem)
7. [Documentação](#7-documentação)
8. [Equipe e cliente](#8-equipe-e-cliente)

---

## 1. Funcionalidades

- **Cadastro, login, logout e recuperação de senha ou PIN** para produtores, técnicos e administradores.
- **Configuração de perfil** e cadastro de propriedades pelo produtor.
- **Envio de fotos de plantas** pela câmera, galeria ou arquivo, com validação de formato (JPG/PNG), tamanho (até 10 MB) e resolução mínima (300x300 px).
- **Identificação da planta por IA**, com nome, animal mais suscetível, riscos para humanos, sintomas, ações recomendadas e aviso de responsabilidade (a orientação é preliminar e deve ser confirmada por um Médico Veterinário).
- **Histórico de análises**, com filtro por período.
- **Revisão técnica**: técnicos aprovados revisam e corrigem as identificações feitas pela IA, em uma fila de trabalho.
- **Base de espécies da flora**: cadastro, consulta e aprovação de espécies, com nome popular, nome científico e imagens.
- **Painel administrativo**: gerenciamento de usuários e de seus status, aprovação de técnicos e monitoramento do uso do sistema.
- **Tela de apresentação** do sistema para visitantes.

## 2. Perfis de acesso

| Perfil | O que pode fazer |
|---|---|
| Visitante | Ver a tela de apresentação, entrar, recuperar a senha e se cadastrar. |
| Produtor (Cliente) | Enviar fotos, ver resultados e histórico, consultar espécies e cadastrar propriedades. |
| Técnico Agrícola | Cadastrar espécies, revisar análises da IA e aprovar cadastros (com permissão). Só atua depois de aprovado. |
| Administrador | Gerenciar usuários e seus status, acompanhar o painel e revisar cadastros de espécies. |
| Superadministrador | Acesso amplo ao sistema, incluindo o cadastro de administradores. |

A autorização definitiva por perfil é feita pela API, por meio de token JWT. Detalhes na [Matriz de autorização por perfil](https://github.com/roniealmeida/pi2-2026-2-equipe-9/blob/main/docs/Matriz_de_autoriza%C3%A7%C3%A3o_perfil.md).

## 3. Tecnologias

| Camada | Tecnologias |
|---|---|
| Backend | Python, Django, Django REST Framework, autenticação JWT (PyJWT), drf-spectacular (documentação da API) |
| Frontend | React, Vite, Zustand, Axios |
| Banco de dados | PostgreSQL (Supabase); SQLite na execução dos testes |
| Inteligência artificial | Google Gemini, com possibilidade de uso do OpenAI |
| Contêineres | Docker e Docker Compose |
| Testes | Testes automatizados do Django (backend); Selenium e Pytest (interface); testes manuais de QA |

## 4. Estrutura do repositório

```text
pi2-2026-2-equipe-9/
├── api/    # Backend (Django REST Framework)
├── web/    # Frontend (React + Vite)
├── tests/  # Testes automatizados de interface (Selenium + Pytest)
└── docs/   # Documentação, requisitos, modelagem, testes e KTs
```

O backend é organizado em aplicações: `users` (usuários e propriedades), `analysis` (análises, histórico e revisões técnicas), `flora` (espécies), `core` (autenticação, integração com IA e logs) e `config` (configurações do projeto). Mais detalhes no [KT do Backend](https://github.com/roniealmeida/pi2-2026-2-equipe-9/blob/main/docs/KT_BACKEND_02.md) e no [KT do Frontend](https://github.com/roniealmeida/pi2-2026-2-equipe-9/blob/main/docs/KT%20-%20FRONTEND.md).

## 5. Como executar

### 5.1 Backend

Na pasta `api`:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

O servidor fica em `http://127.0.0.1:8000/`. Copie o arquivo `.env.exemple` para `.env` e preencha as variáveis (banco de dados, autenticação e chaves dos serviços de IA). Não envie o `.env` ao repositório.

A documentação interativa da API fica em `/api/docs/` (Swagger UI), `/api/redoc/` (ReDoc) e `/api/schema/` (OpenAPI).

Para executar os testes do backend:

```bash
python manage.py test
```

### 5.2 Frontend

Na pasta `web`:

```bash
npm install
npm run dev
```

O frontend fica, por padrão, em `http://localhost:5173`.

### 5.3 Docker Compose

O projeto possui um `docker-compose.yml` que sobe os três serviços: frontend (porta 5173), backend (porta 8000) e banco PostgreSQL 15 (porta 5432), com volumes para persistência. Execute na pasta que contém o arquivo:

```bash
docker compose up --build
```

## 6. Hospedagem

| Componente | Serviço |
|---|---|
| Frontend | Vercel |
| Backend | Render |
| Banco de dados PostgreSQL | Supabase |

O cliente usa o sistema apenas acessando uma URL pelo navegador.

## 7. Documentação

Toda a documentação está na pasta [`docs/`](https://github.com/roniealmeida/pi2-2026-2-equipe-9/tree/main/docs).

### 7.1 Requisitos e visão geral

* [Documento de Requisitos (PDF)](https://github.com/roniealmeida/pi2-2026-2-equipe-9/blob/main/docs/Documento_de_Requisitos_%282%29.pdf) - glossário, perfis de acesso, regras de negócio (RN01 a RN10), requisitos funcionais (RF001 a RF017) com cenários Dado/Quando/Então, requisitos não funcionais e mapeamento de rotas.
* [Matriz de Rastreabilidade](https://github.com/roniealmeida/pi2-2026-2-equipe-9/blob/main/docs/Matriz_de_Rastreabilidade.md) - vínculo entre requisitos, implementação e testes.
* [Glossário do AnalisaAI](https://github.com/roniealmeida/pi2-2026-2-equipe-9/blob/main/docs/Glossario_AnalisaAI.md) - termos técnicos explicados em linguagem simples.
* [Documento de Visão](https://github.com/roniealmeida/pi2-2026-2-equipe-9/blob/main/docs/documento-visao.md)
* [Regras de Negócio](https://github.com/roniealmeida/pi2-2026-2-equipe-9/blob/main/docs/regras-negocio.md)
* [Relatório de Análise de Requisitos (PDF)](https://github.com/roniealmeida/pi2-2026-2-equipe-9/blob/main/docs/Relat%C3%B3rioDeAn%C3%A1liseDeRequisitos.pdf)

### 7.2 Autorização e autenticação

* [Matriz de autorização por perfil](https://github.com/roniealmeida/pi2-2026-2-equipe-9/blob/main/docs/Matriz_de_autoriza%C3%A7%C3%A3o_perfil.md)
* [Regras de Negócio de Autorização](https://github.com/roniealmeida/pi2-2026-2-equipe-9/blob/main/docs/Regras%20de%20Negocio%20de%20Autoriza%C3%A7%C3%A3o.md)
* [Mensagens de autenticação](https://github.com/roniealmeida/pi2-2026-2-equipe-9/blob/main/docs/mensagens_autenticacao.md)

### 7.3 Modelagem e arquitetura

* [Documento de Casos de Uso (PDF)](https://github.com/roniealmeida/pi2-2026-2-equipe-9/blob/main/docs/Documento%20Casos%20de%20Uso.pdf)
* [Modelo Entidade-Relacionamento](https://github.com/roniealmeida/pi2-2026-2-equipe-9/blob/main/docs/modelo-er.md)
* [Contrato de API e mapeamento de endpoints](https://github.com/roniealmeida/pi2-2026-2-equipe-9/blob/main/docs/api.md)
* [Análise de índices do banco](https://github.com/roniealmeida/pi2-2026-2-equipe-9/blob/main/docs/analise_indices_banco.md)

### 7.4 Protótipos, design e usabilidade

* [Wireframes iniciais](https://github.com/roniealmeida/pi2-2026-2-equipe-9/blob/main/docs/wireframes.pdf)
* [Wireframes revisados](https://github.com/roniealmeida/pi2-2026-2-equipe-9/blob/main/docs/wireframes_revisados.pdf)
* [Mapeamento das telas aos requisitos - Sprint 02](https://github.com/roniealmeida/pi2-2026-2-equipe-9/blob/main/docs/Mapeamento%20das%20Telas%20aos%20Req.%20Func.%20-%20Sprint%2002.pdf)
* [Protótipo de alta fidelidade (Figma, arquivo .fig)](https://github.com/roniealmeida/pi2-2026-2-equipe-9/blob/main/docs/Telas%20Alta%20Fidelidade%20-%20Sprint%202.fig)
* [Teste de usabilidade - Sprint 2](https://github.com/roniealmeida/pi2-2026-2-equipe-9/blob/main/docs/Teste%20de%20Usabilidade%20%E2%80%93%20Sprint%202.pdf)
* [Teste do protótipo](https://github.com/roniealmeida/pi2-2026-2-equipe-9/blob/main/docs/TestedoProt%C3%B3tipo.pdf)

### 7.5 Garantia de qualidade e testes

* [Template de casos de teste (padrão)](https://github.com/roniealmeida/pi2-2026-2-equipe-9/blob/main/docs/Template_Casos_de_Teste_1.pdf)
* [Template de lista de testes (TestLink)](https://github.com/roniealmeida/pi2-2026-2-equipe-9/blob/main/docs/Template_Casos_de_Teste_TestLink%20(1)_260930_154907%20(1).PDF%20(1).pdf)

**Casos de teste executados**

* [Sprint 2](https://github.com/roniealmeida/pi2-2026-2-equipe-9/blob/main/docs/Casos_teste_executadosDaSprint2.PDF.docx.pdf)
* [Sprint 3](https://github.com/roniealmeida/pi2-2026-2-equipe-9/blob/main/docs/Casos_teste_ExecutadosDaSprint3.docx.pdf)
* [Sprint 4 - perfis essenciais](https://github.com/roniealmeida/pi2-2026-2-equipe-9/blob/main/docs/Casos_de_teste_Sprint4_perfil-essenciais.pdf)
* [Casos de teste novos](https://github.com/roniealmeida/pi2-2026-2-equipe-9/blob/main/docs/Casos_de_teste_novos_AnalisaAI.pdf)
* [Casos de teste reexecutados (06/12/2026)](https://github.com/roniealmeida/pi2-2026-2-equipe-9/blob/main/docs/Casos_teste_reexecutados.pdf)

**Relatórios**

* [Relatório da sessão de testes com o cliente](https://github.com/roniealmeida/pi2-2026-2-equipe-9/blob/main/docs/Relat%C3%B3rio%20da%20Sess%C3%A3o%20de%20Testes%20com%20o%20Cliente%20%E2%80%93%20AnalisaAi.pdf)
* [KT de QA - execução de testes manuais e automatizados](https://github.com/roniealmeida/pi2-2026-2-equipe-9/blob/main/docs/KT%20%E2%80%93%20Documenta%C3%A7%C3%A3o%20de%20QA%20execu%C3%A7%C3%A3o%20de%20testes%20manuais%20e%20automatizados.pdf)

### 7.6 Transferência de conhecimento (KT)

* [KT de Requisitos](https://github.com/roniealmeida/pi2-2026-2-equipe-9/blob/main/docs/KT%20-%20Requisitos.md) ([PDF](https://github.com/roniealmeida/pi2-2026-2-equipe-9/blob/main/docs/KT_Requisitos.pdf))
* [KT do Backend](https://github.com/roniealmeida/pi2-2026-2-equipe-9/blob/main/docs/KT_BACKEND_02.md) ([PDF](https://github.com/roniealmeida/pi2-2026-2-equipe-9/blob/main/docs/KT_BACKEND_02.pdf))
* [KT do Frontend](https://github.com/roniealmeida/pi2-2026-2-equipe-9/blob/main/docs/KT%20-%20FRONTEND.md) ([PDF](https://github.com/roniealmeida/pi2-2026-2-equipe-9/blob/main/docs/KT%20-%20FRONTEND.pdf))

### 7.7 Entrega e continuidade

* [Backlog de Continuidade](https://github.com/roniealmeida/pi2-2026-2-equipe-9/blob/main/docs/Backlog%20-%20AnalisaAI.md) ([PDF](https://github.com/roniealmeida/pi2-2026-2-equipe-9/blob/main/docs/Backlog_Continuidade_AnalisaAI.pdf)) - pendências, melhorias e evoluções para as próximas equipes.
* [Ata de entrega do sistema (PDF)](https://github.com/roniealmeida/pi2-2026-2-equipe-9/blob/main/docs/ATA_ENTREGA_SISTEMA.pdf)

## 8. Equipe e cliente

**Equipe 9**

* Allan Cristtian Soares Fialho
* Ana Cecilia Marinho de Paiva
* Antonio Geovani Cardoso Loureiro
* Cauã Farias de Oliveira
* Davi Kelton Rodrigues Lima
* Maria Eduarda Gomes Araújo
* Raniel Batista Sousa
* Ronie de Souza Almeida

**Cliente:** professores Liandro Torres e Marcelo Araujo, do Instituto Federal do Ceará (IFCE) - Campus Crateús, para uso nos cursos de Zootecnia.
