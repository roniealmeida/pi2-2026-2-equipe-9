# Backlog de Continuidade - AnalisaAI

Este documento registra os requisitos, melhorias e funcionalidades que **não foram implementados, não foram confirmados ou ficaram incompletos** durante a disciplina. Seu objetivo é orientar as futuras equipes responsáveis pela manutenção e evolução do sistema.

Cada item traz **descrição**, **justificativa**, **requisitos vinculados**, **origem da informação** e **prioridade sugerida**. As prioridades são uma proposta da equipe e devem ser validadas no alinhamento com o cliente (professores Liandro Torres e Marcelo Araujo, IFCE - Campus Crateús).

**Documentos de referência:** Documento de Requisitos, `docs/kt/requisitos.md`, Matriz de Rastreabilidade (v2.4), KT do Backend, KT do Frontend e KT de QA.

**Sumário**

1. [Como ler este backlog](#1-como-ler-este-backlog)
2. [Visão geral dos itens](#2-visão-geral-dos-itens)
3. [Detalhamento dos itens](#3-detalhamento-dos-itens)
4. [Pontos de decisão com o cliente](#4-pontos-de-decisão-com-o-cliente)

---

## 1. Como ler este backlog

**Prioridade sugerida**

| Prioridade | Significado |
|---|---|
| Alta | Pode afetar o funcionamento correto, a segurança ou a coerência das regras do sistema. Deve ser tratada primeiro. |
| Média | Melhora a qualidade, a cobertura de testes ou a manutenção, sem impedir o uso atual. |
| Baixa | Evolução futura ou ajuste de documentação. |

**Situação**

| Situação | Significado |
|---|---|
| Pendente | Identificado e ainda não tratado. |
| A confirmar | Não há evidência nos KTs de que foi implementado; a equipe precisa verificar. |
| Futuro | Ideia de evolução, fora do escopo da disciplina. |

## 2. Visão geral dos itens

| ID | Item | Tipo | Requisitos | Prioridade sugerida | Situação |
|---|---|---|---|---|---|
| B01 | Reexecutar o teste CT-005 e corrigir o campo opcional do cadastro | Correção | RF001 | Alta | Pendente |
| B02 | Definir a regra de cadastro de técnico | Decisão de regra | RF001, RN04 | Alta | Pendente |
| B03 | Confirmar e documentar os requisitos de segurança e desempenho | Verificação | RNF008, RNF009, RNF010 | Alta | A confirmar |
| B04 | Formalizar o perfil Superadministrador na API | Decisão de regra | RF009, RN04 | Média | Pendente |
| B05 | Impedir solicitações de análise duplicadas | Funcionalidade | RF003, RN10, RNF012 | Média | Pendente |
| B06 | Escrever e executar os casos de teste das suítes ST-02 a ST-05 | Testes | RF006, RF007, RF009, RF010, RF011 | Média | Pendente |
| B07 | Criar testes para os requisitos sem caso documentado | Testes | RF003, RF005, RF008, RF016, RF017 | Média | Pendente |
| B08 | Ampliar os testes automatizados de interface | Testes | Todos | Média | Pendente |
| B09 | Detalhar métricas do painel e o escopo de configurações administrativas | Funcionalidade | RF010, RF016 | Média | A confirmar |
| B10 | Documentar o serviço de IA em uso e sua configuração | Manutenção | RF005 | Média | Pendente |
| B11 | Estudar o uso da base de espécies pela IA (RAG) | Melhoria | RF005, RF012 a RF015 | Baixa | Futuro |
| B12 | Avaliar o treinamento (fine-tuning) do modelo | Melhoria | RF005 | Baixa | Futuro |
| B13 | Alinhar a documentação ao sistema entregue | Documentação | Documento de Requisitos, KT do Frontend | Baixa | Pendente |

## 3. Detalhamento dos itens

### B01 - Reexecutar o teste CT-005 e corrigir o campo opcional do cadastro

- **Descrição:** o caso CT-005 verifica se o cadastro é concluído com o campo opcional (nome da fazenda) vazio. Ele falhou na execução inicial, com o cadastro sendo recusado, e ainda não foi reexecutado.
- **Justificativa:** o nome da fazenda é opcional pelo requisito. Se o sistema o exige, há um defeito que impede cadastros válidos.
- **Requisitos vinculados:** RF001, RN-U11.
- **Origem:** KT de QA.
- **Prioridade sugerida:** Alta. **Situação:** Pendente.

### B02 - Definir a regra de cadastro de técnico

- **Descrição:** os documentos divergem. O backend permite que o técnico se cadastre e fique pendente de aprovação. A regra de negócio RN04 e a observação da tela `CadastroTecnico` indicam que a criação seria restrita ao Superadministrador. É preciso escolher uma regra, aplicá-la no backend e no frontend e atualizar os documentos.
- **Justificativa:** a regra define quem pode revisar análises e aprovar espécies. Sem decisão, o comportamento do sistema e a documentação ficam inconsistentes.
- **Requisitos vinculados:** RF001, RN04, RN-U02.
- **Origem:** KT do Backend, KT do Frontend e Documento de Requisitos.
- **Prioridade sugerida:** Alta. **Situação:** Pendente.

### B03 - Confirmar e documentar os requisitos de segurança e desempenho

- **Descrição:** os KTs não registram evidência de implementação de três requisitos não funcionais: operação offline com fila local e sincronização (RNF008), bloqueio temporário de conta após tentativas erradas de login (RNF009) e processamento assíncrono das análises (RNF010). A equipe deve verificar cada um e, se não estiverem implementados, incluí-los no planejamento.
- **Justificativa:** o RNF009 protege as contas contra ataques de força bruta; o RNF010 evita que a tela trave durante a análise; o RNF008 atende produtores em campo com internet instável.
- **Requisitos vinculados:** RNF008, RNF009, RNF010.
- **Origem:** Documento de Requisitos (ausência de evidência nos KTs).
- **Prioridade sugerida:** Alta. **Situação:** A confirmar.

### B04 - Formalizar o perfil Superadministrador na API

- **Descrição:** o frontend e o Documento de Requisitos tratam o Superadministrador como perfil próprio, mas o KT do Backend cita apenas três papéis (administrador, produtor e técnico). Definir como o Superadministrador é representado e quais permissões exclusivas a API valida.
- **Justificativa:** o cadastro de administradores e a gestão de contas internas dependem desse perfil. A autorização definitiva é feita pela API.
- **Requisitos vinculados:** RF009, RN04, RNF004.
- **Origem:** KT do Backend e KT do Frontend.
- **Prioridade sugerida:** Média. **Situação:** Pendente.

### B05 - Impedir solicitações de análise duplicadas

- **Descrição:** a duplicidade está comprovada para usuários (telefone único) e espécies, mas não há prevenção para o reenvio repetido da mesma imagem, nem para o acionamento duplo do botão de envio.
- **Justificativa:** solicitações duplicadas geram custo adicional com o serviço de IA e poluem o histórico.
- **Requisitos vinculados:** RF003, RN10, RNF012.
- **Origem:** Matriz de Rastreabilidade (v2.4).
- **Prioridade sugerida:** Média. **Situação:** Pendente.

### B06 - Escrever e executar os casos de teste das suítes ST-02 a ST-05

- **Descrição:** o plano de testes prevê suítes de configurações do usuário (ST-02), histórico (ST-03), gerenciamento de usuários (ST-04) e monitoramento (ST-05), mas não há casos escritos nem resultados.
- **Justificativa:** são funcionalidades implementadas, porém sem evidência de teste.
- **Requisitos vinculados:** RF006, RF007, RF009, RF010, RF011.
- **Origem:** KT de QA e Casos de teste reexecutados.
- **Prioridade sugerida:** Média. **Situação:** Pendente.

### B07 - Criar testes para os requisitos sem caso documentado

- **Descrição:** não há casos de teste de QA para o envio de imagem (RF003), os cenários de incerteza e de falha da identificação (RF005), o logout (RF008), a gestão de espécies e configurações (RF016) e a tela de apresentação (RF017).
- **Justificativa:** reduz o risco de regressões nas próximas versões.
- **Requisitos vinculados:** RF003, RF005, RF008, RF016, RF017.
- **Origem:** Matriz de Rastreabilidade (v2.4).
- **Prioridade sugerida:** Média. **Situação:** Pendente.

### B08 - Ampliar os testes automatizados de interface

- **Descrição:** hoje apenas o CT-001 (telefone já cadastrado) é automatizado com Selenium e Pytest; os demais casos são manuais. Automatizar os casos aprovados em 06/12/2026 (CT-002 a CT-004, CT-006 a CT-012).
- **Justificativa:** torna a reexecução rápida e repetível a cada mudança.
- **Requisitos vinculados:** RF001, RF002, RF004.
- **Origem:** KT de QA.
- **Prioridade sugerida:** Média. **Situação:** Pendente.

### B09 - Detalhar métricas do painel e o escopo de configurações administrativas

- **Descrição:** o painel administrativo existe no frontend e o backend registra logs, mas não há descrição das métricas exibidas (envios, falhas, percentual de erro por período) nem do que o Superadministrador pode configurar.
- **Justificativa:** o RF010 e o RF016 foram previstos no Documento de Requisitos e precisam ser verificados e documentados.
- **Requisitos vinculados:** RF010, RF016, RNF011.
- **Origem:** KT do Frontend e KT do Backend.
- **Prioridade sugerida:** Média. **Situação:** A confirmar.

### B10 - Documentar o serviço de IA em uso e sua configuração

- **Descrição:** o backend integra o Gemini e permite o uso do OpenAI, mas os documentos não dizem qual é o padrão em produção, qual modelo é usado nem como trocar de provedor.
- **Justificativa:** a análise depende de um serviço externo, e a equipe de manutenção precisa saber qual chave, modelo e custo estão envolvidos.
- **Requisitos vinculados:** RF005, RNF002, RNF007.
- **Origem:** KT do Backend.
- **Prioridade sugerida:** Média. **Situação:** Pendente.

### B11 - Estudar o uso da base de espécies pela IA (RAG)

- **Descrição:** avaliar o uso das espécies aprovadas como contexto na análise: o sistema recuperaria as fichas relacionadas à imagem e as enviaria à IA junto com o pedido.
- **Justificativa:** pode aumentar a confiabilidade dos resultados, conectando a IA ao conhecimento validado do projeto. A tecnologia é nova para a equipe e exige estudo.
- **Requisitos vinculados:** RF005, RF012 a RF015.
- **Origem:** proposta de evolução do projeto.
- **Prioridade sugerida:** Baixa. **Situação:** Futuro.

### B12 - Avaliar o treinamento (fine-tuning) do modelo

- **Descrição:** estudar se imagens e fichas aprovadas podem servir para adaptar o modelo ao contexto da região.
- **Justificativa:** pode especializar o modelo, mas é complexo e exige grande quantidade de dados validados.
- **Requisitos vinculados:** RF005.
- **Origem:** proposta de evolução do projeto.
- **Prioridade sugerida:** Baixa. **Situação:** Futuro.

### B13 - Alinhar a documentação ao sistema entregue

- **Descrição:** o Documento de Requisitos (PDF) ainda descreve o ciclo de espécies como "pendente, revisado e validado", enquanto o backend usa "pendente" e "aprovada". O KT do Frontend referencia a Matriz de Rastreabilidade v2.1, e a versão atual é a v2.4.
- **Justificativa:** documentos consistentes evitam que novas equipes sigam regras que o sistema não aplica.
- **Requisitos vinculados:** RF012 a RF015, RN06, RN07.
- **Origem:** comparação entre os documentos do projeto.
- **Prioridade sugerida:** Baixa. **Situação:** Pendente.

## 4. Pontos de decisão com o cliente

Os itens abaixo dependem de alinhamento com o cliente antes de entrarem no planejamento.

| Decisão | Itens |
|---|---|
| Quem pode cadastrar técnicos | B02 |
| Prioridade entre correções, testes e novas funcionalidades | B01 a B10 |
| Interesse em evoluir o uso da IA (RAG e treinamento) | B11, B12 |

