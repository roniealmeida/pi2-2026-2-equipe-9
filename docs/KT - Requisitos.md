# Requisitos - Transferência de Conhecimento (KT)

Esta seção apresenta o escopo entregue, as regras de negócio, os perfis de acesso e os principais termos do **AnalisaAI**, para que uma pessoa que nunca teve contato com o projeto consiga entender o que o sistema faz e como ele foi pensado.

Para o detalhamento completo (fluxos, cenários de aceitação e rotas), consulte o **Documento de Requisitos** do projeto. Para a explicação dos termos em linguagem simples, consulte o **Glossário do AnalisaAI** (`docs/Glossario_AnalisaAI.md`).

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

Além da identificação por IA, o sistema mantém uma **base de conhecimento de espécies**, alimentada por técnicos agrícolas e validada antes de ser exibida aos produtores.

## 2. Escopo entregue

### 2.1 Funcionalidades

> Confirme na coluna "Situação" o que está efetivamente implementado na versão final antes de publicar.

| Código | Funcionalidade | Perfis | Resumo | Situação |
|---|---|---|---|---|
| RF001 | Cadastro de usuários | Cliente; Superadministrador (contas internas) | Cadastro de clientes em duas etapas, com aceite dos Termos de Uso (LGPD). Contas internas são criadas apenas pelo Superadministrador. | [CONFIRMAR] |
| RF002 | Login | Todos os perfis autenticados | Autenticação por telefone e senha/PIN, com sessão mantida no dispositivo. | [CONFIRMAR] |
| RF003 | Envio de imagens | Cliente, Técnico Agrícola | Envio de foto por câmera, galeria ou arquivo, com pré-visualização. A análise é assíncrona. | [CONFIRMAR] |
| RF004 | Validação da imagem | Cliente, Técnico Agrícola | Aceita JPG/PNG, até 10 MB, mínimo de 300x300 px. | [CONFIRMAR] |
| RF005 | Identificação das plantas | Cliente, Técnico Agrícola | Resultado da IA com nome da planta, animal mais suscetível, riscos, sintomas, ações recomendadas e aviso de responsabilidade. | [CONFIRMAR] |
| RF006 | Configuração de perfil | Cliente, Técnico Agrícola | Edição de dados cadastrais e alteração de senha/PIN. | [CONFIRMAR] |
| RF007 | Histórico | Cliente | Lista das análises, do mais recente para o mais antigo, com filtro por período. | [CONFIRMAR] |
| RF008 | Logout | Todos os perfis autenticados | Encerramento seguro da sessão. | [CONFIRMAR] |
| RF009 | Gerenciar usuários | Administrador, Superadministrador | Listar, buscar e bloquear/desbloquear clientes. Gestão de contas internas só pelo Superadministrador. | [CONFIRMAR] |
| RF010 | Monitoramento | Administrador, Superadministrador | Dashboard de envios e falhas e consulta de logs. | [CONFIRMAR] |
| RF011 | Recuperação de senha/PIN | Todos os perfis | Recuperação por código de verificação enviado ao telefone. | [CONFIRMAR] |
| RF012 | Cadastro de espécies | Técnico Agrícola, Superadministrador | Cadastro de fichas de espécies na Área do Técnico, sempre com status pendente. | [CONFIRMAR] |
| RF013 | Revisão e validação de espécies | Técnico Agrícola, Superadministrador | Ciclo pendente, revisado e validado. | [CONFIRMAR] |
| RF014 | Revisão de identificações da IA | Técnico Agrícola | O técnico confirma ou corrige o resultado da IA; o histórico do cliente mostra "Revisada por técnico". | [CONFIRMAR] |
| RF015 | Consulta de espécies | Cliente, Técnico Agrícola, Superadministrador | Busca e detalhamento de espécies. O cliente vê apenas as validadas. | [CONFIRMAR] |
| RF016 | Gestão de espécies e configurações | Superadministrador | Edição, inativação e remoção de espécies; acesso às configurações administrativas. | [CONFIRMAR] |
| RF017 | Tela de apresentação | Todos, inclusive visitantes | Tela inicial que explica o propósito do sistema e leva ao login/cadastro. | [CONFIRMAR] |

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

## 3. Regras de negócio

| Código | Regra | Descrição |
|---|---|---|
| RN01 | Unicidade de contato | O telefone é único no sistema e é o identificador de login. |
| RN02 | Validação de imagem | São rejeitados arquivos acima de 10 MB, fora de JPG/PNG ou com resolução menor que 300x300 px. |
| RN03 | Consentimento (LGPD) | O cadastro de clientes só é concluído com o aceite dos Termos de Uso e da Política de Privacidade. |
| RN04 | Criação de contas internas | Contas de Administrador e Técnico Agrícola não têm auto-cadastro; só o Superadministrador cria e gerencia. |
| RN05 | Segurança de credenciais | Senha ou PIN com no mínimo 6 caracteres. |
| RN06 | Ciclo de validação de espécies | Todo registro segue pendente, revisado e validado. Registro novo é pendente; se reprovado, volta a pendente com justificativa. |
| RN07 | Informação de técnico não é verdade automática | Somente registros validados compõem a base oficial e aparecem para os clientes. |
| RN08 | Cadastro mínimo de espécie | Exige nome (popular ou científico) e ao menos uma imagem válida. |
| RN09 | Espécie sem identificação definitiva | Pode ser cadastrada, sinalizada como "identificação não definitiva", e fica pendente até a revisão. |
| RN10 | Prevenção de duplicidade | Evita duplicar usuários, espécies e solicitações de análise por envios repetidos. |

## 4. Perfis de acesso

### 4.1 Descrição dos perfis

| Perfil | Tipo | Descrição |
|---|---|---|
| Visitante | Externo | Pessoa ainda não autenticada. Vê a tela de apresentação e pode ir para login ou cadastro. |
| Cliente (Produtor Rural) | Externo | Usa o sistema no campo para enviar fotos e consultar resultados, histórico e espécies. Faz o próprio cadastro. |
| Técnico Agrícola | Interno | Contribui com a base de conhecimento: cadastra, revisa e valida espécies e corrige identificações da IA. Conta criada pelo Superadministrador. |
| Administrador | Interno | Gestão operacional: consulta clientes, bloqueia/desbloqueia usuários e acompanha o uso do sistema. Conta criada pelo Superadministrador. |
| Superadministrador | Interno | Acesso irrestrito. É o único que cria e gerencia contas internas, gerencia espécies e acessa as configurações administrativas. |

### 4.2 Permissões por funcionalidade

Legenda: ✔ pode usar; — não pode usar. O Superadministrador tem acesso irrestrito ao sistema.

| Funcionalidade | Visitante | Cliente | Técnico Agrícola | Administrador | Superadministrador |
|---|:-:|:-:|:-:|:-:|:-:|
| Ver tela de apresentação (RF017) | ✔ | ✔ | ✔ | ✔ | ✔ |
| Cadastrar-se (RF001) | ✔ | — | — | — | — |
| Criar contas internas (RF001) | — | — | — | — | ✔ |
| Login, logout e recuperar senha (RF002, RF008, RF011) | — | ✔ | ✔ | ✔ | ✔ |
| Editar perfil (RF006) | — | ✔ | ✔ | — | ✔ |
| Enviar foto e receber análise (RF003 a RF005) | — | ✔ | ✔ | — | ✔ |
| Ver histórico de análises (RF007) | — | ✔ | — | — | ✔ |
| Consultar espécies validadas (RF015) | — | ✔ | ✔ | — | ✔ |
| Consultar espécies pendentes e revisadas (RF015) | — | — | ✔ | — | ✔ |
| Cadastrar espécies (RF012) | — | — | ✔ | — | ✔ |
| Revisar e validar espécies (RF013) | — | — | ✔ | — | ✔ |
| Revisar identificações da IA (RF014) | — | — | ✔ | — | ✔ |
| Listar, buscar e bloquear/desbloquear clientes (RF009) | — | — | — | ✔ | ✔ |
| Alterar privilégios ou remover contas internas (RF009) | — | — | — | — | ✔ |
| Monitoramento e logs (RF010) | — | — | — | ✔ | ✔ |
| Gerenciar espécies e configurações administrativas (RF016) | — | — | — | — | ✔ |

### 4.3 Restrições importantes

- Contas internas (Administrador e Técnico Agrícola) **nunca** são criadas por auto-cadastro; somente o Superadministrador cria, altera ou remove (RN04).
- O Administrador **não** pode criar, alterar privilégios nem remover contas internas; a tentativa é negada e registrada em log.
- O Cliente só enxerga espécies com status **validado** (RN07).
- Funcionalidades administrativas só são acessíveis a Administrador e Superadministrador; a Área do Técnico, apenas a Técnico Agrícola e Superadministrador. Acessos não autorizados são negados e registrados em log (RNF004).
- Contas bloqueadas não conseguem entrar no sistema.

## 5. Glossário resumido

| Termo | Significado |
|---|---|
| AnalisaAI | Nome da plataforma de identificação de plantas tóxicas. |
| API | Ponte de comunicação entre sistemas; o AnalisaAI usa uma para enviar a foto à IA e receber o resultado. |
| Aviso de responsabilidade (disclaimer) | Aviso de que o resultado da IA é orientação preliminar e deve ser confirmado por um Médico Veterinário. |
| Base de conhecimento | Conjunto de fichas de espécies mantido pelo sistema; só as validadas fazem parte da base oficial. |
| Cache local | Espaço no aparelho onde as fotos ficam guardadas quando não há internet, até serem enviadas. |
| Dashboard | Tela com números e gráficos sobre o uso do sistema. |
| LGPD | Lei Geral de Proteção de Dados (Lei nº 13.709/2018), que protege os dados pessoais. |
| LLM | Tipo de IA que entende linguagem e imagens; analisa a foto e descreve a planta. |
| Log | Registro automático de eventos do sistema (acessos, envios, erros, ações administrativas). |
| PIN / Senha | Credencial de acesso, com no mínimo 6 caracteres. O PIN usa só números. |
| Planta tóxica | Planta capaz de causar doença ou morte em animais de criação ou pessoas. |
| Processamento assíncrono | Análise feita em segundo plano, sem travar a tela; o usuário é avisado quando termina. |
| Status de validação | Etapa de uma ficha de espécie: pendente, revisado ou validado. |
| Status da análise | Situação de uma análise de foto: em processamento, identificada, parcialmente identificada, não identificada ou falha. |
| Timeout | Quando uma resposta demora além do tempo máximo e a operação é interrompida. |
| Token (código de verificação) | Código temporário enviado ao telefone para recuperar senha ou PIN. |
| Upload | Envio de um arquivo, como uma foto, para o sistema. |

Para a lista completa de termos, veja `docs/Glossario_AnalisaAI.md`.
