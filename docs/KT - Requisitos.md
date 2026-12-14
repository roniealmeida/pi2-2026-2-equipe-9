# Requisitos - Transferência de Conhecimento (KT)

Esta seção apresenta o escopo entregue, as regras de negócio, os perfis de acesso e os principais termos do **AnalisaAI**, para que uma pessoa que nunca teve contato com o projeto consiga entender o que o sistema faz e como ele foi pensado.

Para o detalhamento de fluxos, cenários de aceitação e rotas previstos, consulte o **Documento de Requisitos** do projeto. Para os detalhes técnicos de implementação do servidor (arquitetura, pastas, testes e como adicionar rotas), consulte o **KT do Backend** (`KT_BACKEND`). Para o mapeamento de telas, rotas e perfis do frontend, consulte o **KT do Frontend**. Para a execução dos testes manuais e automatizados e seus resultados, consulte o **KT de QA**. Para a explicação dos termos em linguagem simples, consulte o **Glossário do AnalisaAI** (`docs/Glossario_AnalisaAI.md`).

> Quando houver diferença entre o Documento de Requisitos e esta seção, **prevalece o que está descrito aqui**, pois ela reflete o sistema como foi entregue.

**Sumário**

1. [Visão geral](#1-visão-geral)
2. [Escopo entregue](#2-escopo-entregue)
3. [Regras de negócio](#3-regras-de-negócio)
4. [Perfis de acesso](#4-perfis-de-acesso)
5. [Glossário resumido](#5-glossário-resumido)

---

## 1. Visão geral

O AnalisaAI é uma plataforma web que permite a produtores rurais enviar a foto de uma planta encontrada na propriedade e receber informações sobre ela: nome, animal mais suscetível à intoxicação, riscos para humanos, sintomas comuns e ações imediatas recomendadas. A identificação é feita por um modelo de inteligência artificial (LLM), acessado por meio de uma API.

O projeto atende a dúvidas de produtores rurais do sertão de Crateús sobre a identidade e a periculosidade de plantas da região, apresentadas pelos professores Liandro Torres e Marcelo Araujo (IFCE - Campus Crateús).

Todo resultado gerado pela IA é uma **orientação preliminar**: o diagnóstico definitivo e a conduta clínica devem ser confirmados por um Médico Veterinário. Esse aviso é exibido junto aos resultados.

Além da identificação por IA, o sistema mantém uma **base de espécies da flora**, alimentada por técnicos e aprovada antes de ser exibida aos usuários.

**Visão técnica resumida:** o servidor (backend) foi feito em Python com Django e Django REST Framework, expõe uma API REST ao frontend, usa PostgreSQL como banco de dados, autenticação por token JWT e integração com Google Gemini (com possibilidade de uso do OpenAI) para a análise das imagens. O frontend (pasta `web/`) controla as rotas públicas e protegidas e adapta o menu ao perfil do usuário.

## 2. Escopo entregue

### 2.1 Funcionalidades

A coluna "Situação" indica onde a funcionalidade foi confirmada nos KTs (frontend e backend). Pontos que ainda dependem de confirmação da equipe estão marcados com `[CONFIRMAR]`.

| Código | Funcionalidade | Perfis | Resumo na versão final | Situação |
|---|---|---|---|---|
| RF001 | Cadastro de usuários | Visitante (produtor ou técnico), Superadministrador (administradores) | Telas de cadastro de produtor (com consentimento LGPD), de técnico e de administrador. Técnicos ficam pendentes de aprovação. A senha é armazenada com hash. O telefone deve ser único e com DDD; a senha tem de 6 a 8 caracteres, com confirmação idêntica; o aceite dos Termos é obrigatório e o nome da fazenda é opcional. | Implementado (frontend e backend); regra do cadastro de técnico `[CONFIRMAR]`; ver testes na seção 2.4 |
| RF002 | Login | Todos os perfis | Autenticação por credenciais, com token JWT no cabeçalho `Authorization` (Bearer). Usuários inativos ou bloqueados não entram. Rotas protegidas redirecionam quem não está logado para o login. | Implementado (frontend e backend) |
| RF003 | Envio de imagens | Produtor, Técnico, Superadministrador | Envio da foto para análise a partir das telas iniciais do produtor e do técnico. Exige autenticação. | Implementado (frontend e backend) |
| RF004 | Validação da imagem | Produtor, Técnico, Superadministrador | Valida formato (JPEG e PNG), tamanho (até 10 MB), resolução mínima de 300x300 px e se a imagem contém uma planta. | Implementado e testado (frontend e backend) |
| RF005 | Identificação das plantas | Produtor, Técnico, Superadministrador | A imagem é enviada ao serviço de IA configurado. O resultado (completo, parcial, não identificado ou erro) é armazenado e exibido nas telas de resultado e retorno. | Implementado (frontend e backend) |
| RF006 | Configuração de perfil | Produtor, Técnico, Superadministrador | Editar perfil, alterar senha e, para o produtor, cadastrar e editar propriedades. | Implementado (frontend e backend) |
| RF007 | Histórico | Todos os perfis autenticados | O produtor vê o **Histórico**; técnico, administrador e superadministrador veem **Plantas Submetidas**. | Implementado (frontend e backend) |
| RF008 | Logout | Todos os perfis autenticados | Ação "Sair" no menu lateral. | Implementado (frontend) |
| RF009 | Gerenciar usuários | Administrador, Superadministrador | Listar usuários e alterar seus status. O cadastro de administradores é exclusivo do Superadministrador. | Implementado (frontend e backend) |
| RF010 | Monitoramento | Administrador, Superadministrador | Painel administrativo; o backend registra as falhas de análise e as requisições da API (logs). | Implementado (painel e logs); métricas exibidas `[CONFIRMAR]` |
| RF011 | Recuperação de senha/PIN | Todos os perfis | Tela pública de recuperação de credenciais e tela de alterar senha. | Implementado (frontend) |
| RF012 | Cadastro de espécies | Técnico, Superadministrador | Envio de espécies para cadastro a partir da tela inicial do técnico. A espécie enviada fica pendente de aprovação. | Implementado (frontend e backend) |
| RF013 | Revisão e aprovação de espécies | Técnico (com permissão), Administrador, Superadministrador | **Fila de Trabalho** para revisar cadastros. Quem enviou a espécie não pode aprovar a própria submissão. | Implementado (frontend e backend) |
| RF014 | Revisão técnica de análises | Técnico, Superadministrador | Tela de revisão de diagnóstico: o técnico registra a espécie e sua opinião. Cada solicitação recebe no máximo uma revisão, e só se o resultado for completo ou parcial. | Implementado (frontend e backend) |
| RF015 | Consulta de espécies | Todos os perfis autenticados | Somente espécies aprovadas aparecem na listagem. | Implementado (frontend e backend) |
| RF016 | Gestão de espécies e configurações | Administrador, Superadministrador | Funções do painel administrativo. | Implementado (frontend); detalhes `[CONFIRMAR]` |
| RF017 | Tela de apresentação | Todos, inclusive visitantes | Página inicial pública que apresenta a plataforma. Rotas inexistentes redirecionam para ela. | Implementado (frontend) |

### 2.2 Requisitos não funcionais

| Código | Requisito | Meta |
|---|---|---|
| RNF001 | Tempo de resposta | Cadastro, login e telas em até 3 segundos |
| RNF002 | Análise da imagem | Resultado em até 10 segundos |
| RNF003 | Disponibilidade | Mínimo de 99% ao mês |
| RNF004 | Controle de acesso | Acesso por perfil; tentativas negadas são registradas em log |
| RNF005 | Responsividade | Celulares e computadores, largura mínima de 360 px |
| RNF006 | Compatibilidade de imagens | JPG/PNG, até 10 MB, mínimo de 300x300 px |
| RNF007 | Falha na IA | Mensagem de erro em até 5 segundos |
| RNF008 | Operação offline | Fila local de envios, sincronizada quando a conexão volta |
| RNF009 | Força bruta | Bloqueio temporário da conta após tentativas erradas (ex.: 15 min após 5 erros) |
| RNF010 | Processamento assíncrono | Análise em segundo plano, sem travar a interface |
| RNF011 | Logs | Registro de eventos relevantes, sem senhas, PINs ou códigos |
| RNF012 | Duplicidade | Evitar cadastros e solicitações duplicadas |
| RNF013 | Rastreabilidade | Autor, data e histórico de mudanças de cada espécie |
| RNF014 | Validação de formulários | No cliente e no servidor, com mensagens por campo |
| RNF015 | Câmera no celular | Permissão, câmera traseira, orientação e mensagens claras |

Esses valores são as metas definidas nos requisitos. O backend conta com 114 testes automatizados, executados com sucesso (`python manage.py test`). Os requisitos de imagem (RNF006) também foram verificados nos testes manuais de QA (CT-009 a CT-012, aprovados em 06/12/2026).

### 2.3 Telas e rotas do frontend

**Rotas públicas (sem login)**

| Tela | Rota | Requisito |
|---|---|---|
| LandingPage | `/` | RF017 |
| Login | `/login` | RF002 |
| EsqSenha | `/esqSenha` | RF011 |
| Cadastrar | `/cadastro` | RF001 |
| OpcoesCad (escolha do perfil) | `/opcoesCadastro` | RF001 |
| CadastroProdutor | `/cadastroProdutor` | RF001 (com consentimento LGPD) |
| CadastroTecnico | `/cadastroTecnico` | RF001 |

**Rotas protegidas (exigem login)**

| Tela | Rota | Perfis | Requisitos |
|---|---|---|---|
| Home | `/home` | Produtor, Superadministrador | RF003, RF004, RF005, RF015 |
| HomeTecnico | `/homeTecnico` | Técnico, Superadministrador | RF003, RF004, RF012, RF015 |
| EditarPerfil | `/editar-perfil` | Produtor, Técnico, Superadministrador | RF006 |
| AlterarSenha | `/alterar-senha` | Produtor, Técnico, Superadministrador | RF006, RF011 |
| Propriedade | `/propriedade` | Produtor, Superadministrador | RF001, RF006 |
| Historico | `/historico` | Produtor ("Histórico"); Técnico, Administrador e Superadministrador ("Plantas Submetidas") | RF007, RF015 |
| Resultado | `/resultado/:id` | Produtor, Técnico, Superadministrador | RF005, RF015 |
| Retorno | `/retorno/:id` | Produtor, Técnico, Superadministrador | RF005, RF007 |
| TecnicoFilaTrabalho | `/fila-trabalho` | Técnico, Administrador, Superadministrador | RF013, RF014 |
| TecnicoRevisaoDiagnostico | `/revisao-diagnostico` | Técnico, Superadministrador | RF013, RF014 |
| Admin | `/admin` | Administrador, Superadministrador | RF009, RF010, RF016 |
| CadastroAdmin | `/cadastroAdmin` | Administrador (rota); exclusivo do Superadministrador pela regra de negócio | RF001, RF009 |
| ListUsers | `/listUsers` | Administrador, Superadministrador | RF009 |

**Como funciona o controle de acesso no frontend**

- Rotas protegidas usam o componente `ProtectedRoute`, que exige sessão autenticada (token ativo) e, se não houver, redireciona para `/login` guardando a rota de origem.
- O menu lateral muda conforme o perfil: a tela inicial é `/admin` (Administrador e Superadministrador), `/homeTecnico` (Técnico) ou `/home` (Produtor). O atalho **Fila de Trabalho** aparece só para técnicos e administradores.
- O frontend só organiza a navegação; a **autorização definitiva** por perfil é validada pela API, por meio do token JWT.

### 2.4 Cobertura de testes (QA)

Os testes de QA foram feitos em duas rodadas: execução inicial (14/10 a 08/11/2026) e reexecução em **06/12/2026**. Os testes manuais cobrem os casos listados abaixo; o único caso automatizado (Selenium + Pytest) é o CT-001. Detalhes de execução, pré-requisitos e mensagens esperadas estão no KT de QA.

| Requisito | Casos de teste | Resultado na reexecução de 06/12/2026 |
|---|---|---|
| RF001 - Cadastro | CT-001 (telefone já cadastrado), CT-002 (senha curta), CT-003 (senhas diferentes), CT-004 (campo obrigatório vazio), CT-008 (formato do telefone) | Todos aprovados. O CT-001 foi aprovado nos formatos manual e automatizado. |
| RF001 - Campo opcional vazio | CT-005 | Falhou na execução inicial (o cadastro era recusado com campo opcional vazio) e **ainda não foi reexecutado**. |
| RF002 - Login | CT-006 (senha incorreta), CT-007 (telefone incorreto) | Aprovados |
| RF004 - Validação de imagem | CT-009 (formato), CT-010 (tamanho), CT-011 (resolução), CT-012 (imagem sem planta) | Aprovados |
| RF006 e RF011 - Configurações do usuário | Suíte ST-02 | Suíte prevista; casos e resultados não detalhados no KT de QA |
| RF007 - Histórico | Suíte ST-03 | Suíte prevista; casos e resultados não detalhados no KT de QA |
| RF009 - Gerenciar usuários | Suíte ST-04 | Suíte prevista; casos e resultados não detalhados no KT de QA |
| RF010 - Monitoramento | Suíte ST-05 | Suíte prevista; casos e resultados não detalhados no KT de QA |
| Demais requisitos | RF003, RF005, RF008 e RF012 a RF017 | Sem casos descritos no KT de QA |

## 3. Regras de negócio

### 3.1 Regras implementadas na versão final

**Usuários e autenticação**

| Código | Regra |
|---|---|
| RN-U01 | Existem três papéis de usuário: administrador, produtor e técnico. |
| RN-U02 | O cadastro permite produtores e técnicos. Técnicos cadastrados ficam **pendentes de aprovação**. |
| RN-U03 | A senha é armazenada com hash. |
| RN-U04 | O login verifica as credenciais e a situação do usuário. Usuários inativos ou bloqueados não podem entrar. |
| RN-U05 | Administradores podem gerenciar usuários e alterar seus status. |
| RN-U06 | Técnicos aprovados com autorização podem aprovar outros técnicos. |
| RN-U07 | Produtores podem cadastrar informações de suas propriedades. |
| RN-U08 | O telefone deve ser único e estar em formato válido, com DDD. Telefone já cadastrado exibe a mensagem "Telefone já existe". |
| RN-U09 | O aceite dos Termos de Uso e da Política de Privacidade é obrigatório no cadastro. |
| RN-U10 | A senha deve ter de 6 a 8 caracteres, com confirmação idêntica. A tela mostra um indicador (por exemplo, "Senha válida (6/8 caracteres)"). |
| RN-U11 | Campos obrigatórios do cadastro não podem ficar vazios; a tela pede para corrigir os campos destacados em vermelho. O nome da fazenda é opcional. |

**Análise de plantas**

| Código | Regra |
|---|---|
| RN-A01 | O usuário precisa estar autenticado para solicitar uma análise. |
| RN-A02 | A imagem é validada quanto a formato, tamanho e dimensões. São aceitas imagens JPEG e PNG, com no máximo 10 MB e resolução mínima de 300x300 px. |
| RN-A03 | O resultado da análise pode ser completo, parcial, não identificado ou erro. |
| RN-A04 | Os resultados são armazenados e associados à solicitação. |
| RN-A05 | Em caso de falha, o sistema registra informações do erro. |
| RN-A06 | Todo resultado da IA é uma orientação preliminar e traz o aviso de responsabilidade. |
| RN-A07 | A imagem deve conter uma planta. Caso contrário, o sistema informa que não foi possível identificar e que a imagem enviada não corresponde a uma planta. |

**Revisão técnica**

| Código | Regra |
|---|---|
| RN-R01 | Somente técnicos ativos e aprovados podem revisar análises. |
| RN-R02 | A revisão só é permitida para análises concluídas com resultado completo ou parcial. |
| RN-R03 | Uma solicitação não pode receber mais de uma revisão técnica. |
| RN-R04 | A revisão pode registrar a espécie identificada pelo técnico e sua opinião técnica, e fica associada à solicitação. |

**Espécies da flora**

| Código | Regra |
|---|---|
| RN-F01 | Somente técnicos ativos e aprovados podem enviar espécies para cadastro. |
| RN-F02 | Uma espécie enviada fica pendente de aprovação. |
| RN-F03 | Apenas administradores ativos ou técnicos aprovados com permissão de aprovação podem revisar os cadastros. |
| RN-F04 | Quem enviou a espécie não pode aprovar a própria submissão. |
| RN-F05 | Somente espécies aprovadas são disponibilizadas na listagem para usuários autenticados. |

### 3.2 Regras previstas nos requisitos ainda sem confirmação

As regras RN01 (telefone único), RN03 (aceite dos Termos) e RN05 (senha mínima) do Documento de Requisitos foram confirmadas nos testes de QA e estão descritas acima (RN-U08, RN-U09 e RN-U10). Na versão final, a senha tem **no máximo 8 caracteres**, limite que não constava no Documento de Requisitos.

| Código | Regra | Situação |
|---|---|---|
| RN10 | Evitar duplicidade de usuários, espécies e solicitações de análise. | Usuários: confirmado (telefone único). Espécies e análises: `[CONFIRMAR]` |

## 4. Perfis de acesso

### 4.1 Descrição dos perfis

| Perfil | Tipo | Descrição |
|---|---|---|
| Visitante | Externo | Pessoa sem login. Acessa as telas públicas: apresentação, login, recuperação de senha e cadastro. |
| Produtor (Cliente) | Externo | Envia fotos e consulta resultados, histórico e espécies. Cadastra informações de suas propriedades. Faz o próprio cadastro. |
| Técnico | Interno | Cadastra espécies, revisa análises da IA e participa da aprovação de espécies. Só atua depois de **aprovado**; alguns técnicos aprovados têm também permissão para aprovar espécies e outros técnicos. |
| Administrador | Interno | Gerencia usuários e seus status e acompanha o painel administrativo. Revisa cadastros de espécies pela Fila de Trabalho. |
| Superadministrador | Interno | Acesso amplo a todas as telas. É o único que cadastra administradores. |

> O KT do backend cita três papéis (administrador, produtor e técnico), enquanto o frontend também trata o Superadministrador. `[CONFIRMAR]` como o Superadministrador é representado na API. Também `[CONFIRMAR]` se o cadastro de técnico é livre, com aprovação posterior (descrito no backend), ou restrito ao Superadministrador (observação da tela `CadastroTecnico` no KT do frontend).

### 4.2 Permissões por funcionalidade

Legenda: ✔ pode usar; — não pode usar.

| Funcionalidade | Visitante | Produtor | Técnico | Administrador | Superadministrador |
|---|:-:|:-:|:-:|:-:|:-:|
| Ver apresentação, entrar e recuperar senha | ✔ | ✔ | ✔ | ✔ | ✔ |
| Cadastrar-se (produtor ou técnico) | ✔ | — | — | — | — |
| Cadastrar administradores | — | — | — | — | ✔ |
| Editar perfil e alterar senha | — | ✔ | ✔ | — | ✔ |
| Cadastrar propriedades | — | ✔ | — | — | ✔ |
| Enviar foto e receber análise | — | ✔ | ✔ | — | ✔ |
| Ver histórico (Histórico ou Plantas Submetidas) | — | ✔ | ✔ | ✔ | ✔ |
| Consultar espécies aprovadas | — | ✔ | ✔ | ✔ | ✔ |
| Cadastrar espécies | — | — | ✔ | — | ✔ |
| Fila de Trabalho (revisar e aprovar espécies, exceto as próprias) | — | — | ✔ (com permissão) | ✔ | ✔ |
| Revisar diagnóstico da IA (revisão técnica) | — | — | ✔ | — | ✔ |
| Painel administrativo, gestão de usuários e monitoramento | — | — | — | ✔ | ✔ |
| Sair do sistema | — | ✔ | ✔ | ✔ | ✔ |

> A matriz segue as rotas do frontend e as regras do backend. A decisão final é sempre da API, por meio do token JWT.

### 4.3 Restrições importantes

- Técnicos recém-cadastrados ficam **pendentes** e não podem revisar análises nem enviar espécies até serem aprovados.
- Usuários inativos ou bloqueados não conseguem entrar no sistema.
- Quem envia uma espécie **não pode** aprová-la.
- Cada análise recebe no máximo **uma** revisão técnica, e apenas as concluídas com resultado completo ou parcial.
- Somente espécies **aprovadas** aparecem na listagem.
- As funcionalidades de análise exigem usuário autenticado (token JWT); quem não está logado é redirecionado para o login.
- O Administrador não acessa as telas de envio de fotos nem de edição de perfil, e o cadastro de administradores é exclusivo do Superadministrador.

## 5. Glossário resumido

| Termo | Significado |
|---|---|
| AnalisaAI | Nome da plataforma de identificação de plantas tóxicas. |
| API | Ponte de comunicação entre sistemas; o frontend conversa com o backend por uma API, e o backend usa outra para enviar a foto à IA. |
| Aviso de responsabilidade (disclaimer) | Aviso de que o resultado da IA é orientação preliminar e deve ser confirmado por um Médico Veterinário. |
| Backend | Parte do sistema que roda no servidor: regras de negócio, banco de dados e integração com a IA. |
| Base de espécies (flora) | Conjunto de fichas de espécies mantido pelo sistema; só as aprovadas aparecem na listagem. |
| JWT (token) | Código de identificação enviado a cada requisição para provar que o usuário está autenticado. |
| LGPD | Lei Geral de Proteção de Dados (Lei nº 13.709/2018), que protege os dados pessoais. |
| LLM | Tipo de IA que entende linguagem e imagens; analisa a foto e descreve a planta. |
| Log | Registro automático de eventos do sistema (acessos, envios, erros, ações). |
| PIN / Senha | Credencial de acesso. O PIN usa só números. |
| Planta tóxica | Planta capaz de causar doença ou morte em animais de criação ou pessoas. |
| Revisão técnica | Conferência de uma análise da IA por um técnico aprovado, que pode indicar a espécie correta e registrar sua opinião. |
| Técnico aprovado | Técnico cujo cadastro foi aprovado e que está ativo; só ele revisa análises e envia espécies. |
| Status da análise | Resultado de uma análise: completo, parcial, não identificado ou erro. |
| Upload | Envio de um arquivo, como uma foto, para o sistema. |

Para a lista completa de termos, veja `docs/Glossario_AnalisaAI.md`.
