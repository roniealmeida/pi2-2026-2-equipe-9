# Regras de Negócio — AnalisaAI

## RN01 — Unicidade de Contato

**Regra:** Cada número de telefone cadastrado deve ser único no sistema, servindo como identificador principal para autenticação.

**Comportamento esperado:** O sistema deve rejeitar o cadastro de um telefone que já esteja associado a outra conta.

**Evidência de teste:** `test_cadastrar_usuario_com_telefone_duplicado` e `test_cadastrar_administrador_telefone_duplicado`, em `api/users/tests/test_integration_routes.py`.

## RN02 — Validação de Imagem

**Regra:** O sistema deve rejeitar imagens com mais de 10 MB, em formatos diferentes de JPG ou PNG, ou com resolução inferior a 300 × 300 pixels.

**Comportamento esperado:** Imagens que não atendam aos critérios devem ser rejeitadas antes do processamento da análise.

**Evidência:** `api/analysis/serializers/analysis_serializer.py` e `api/analysis/tests/test_image_validation.py`.

## RN03 — Obrigatoriedade de Consentimento (LGPD)

**Regra:** O cadastro de novos clientes exige o aceite explícito dos Termos de Uso e da Política de Privacidade.

**Comportamento esperado:** O cadastro deve ser rejeitado quando o campo de aceite estiver ausente ou for enviado como falso.

**Evidência de teste:** `test_cadastrar_usuario_sem_enviar_aceite_termos`, em `api/users/tests/test_integration_routes.py`.

**Observação:** A implementação valida o aceite durante o cadastro. Não se deve afirmar que o consentimento é armazenado separadamente no banco de dados.

## RN04 — Restrição de Criação de Contas Internas

**Regra:** Contas administrativas e de técnicos agrícolas não podem ser criadas por auto-cadastro público; sua criação e gerenciamento são restritos exclusivamente a usuários com perfil de Superadministrador por meio do painel de gestão.

**Comportamento esperado:** Uma requisição de criação ou gerenciamento de contas internas não autenticada ou realizada por um usuário sem perfil de Superadministrador deve ser rejeitada.

**Evidência de teste:** `test_cadastrar_administrador_sem_autenticacao` e `test_cadastrar_administrador_sem_permissao`, em `api/users/tests/test_integration_routes.py`.

## RN05 — Segurança de Credenciais

**Regra:** As senhas ou PINs numéricos cadastrados devem possuir obrigatoriamente no mínimo 6 caracteres para mitigar riscos de ataques de força bruta.

**Comportamento esperado:** O cadastro e o login devem rejeitar credenciais com menos de 6 caracteres.

**Evidências de teste:**
- `test_cadastrar_usuario_com_senha_muito_curta`;
- `test_cadastrar_administrador_com_senha_muito_curta`;
- `test_login_senha_muito_curta`.

Os testes estão em `api/users/tests/test_integration_routes.py`.

## RN06 — Ciclo de Validação de Espécies

**Regra:** Todo registro de espécie deve seguir o ciclo de status *pendente*, *revisado* e *validado*, nessa ordem. Registros novos são criados com o status *pendente*. Quando reprovado na validação, o registro retorna ao status *pendente*, acompanhado de justificativa.

**Comportamento esperado:** O sistema deve impedir transições de status fora da ordem prevista e exigir justificativa em caso de reprovação.

## RN07 — Informação de Técnico Não é Verdade Automática

**Regra:** Nenhuma informação cadastrada por técnico agrícola deve ser considerada verdadeira automaticamente. Somente registros com status *validado* compõem a base oficial e são exibidos aos clientes.

**Comportamento esperado:** Consultas realizadas por clientes devem filtrar e retornar apenas espécies com status *validado*.

## RN08 — Cadastro Mínimo de Espécie

**Regra:** O cadastro de uma espécie exige, no mínimo, o nome da espécie (popular ou científico) e ao menos uma imagem válida, conforme RN02.

**Comportamento esperado:** O sistema deve rejeitar o salvamento de uma espécie sem nome ou sem ao menos uma imagem válida.

## RN09 — Espécie sem Identificação Definitiva

**Regra:** É permitido cadastrar uma espécie sem identificação definitiva. Nesse caso, o registro deve ser sinalizado como "identificação não definitiva" e permanecer com o status *pendente* até sua revisão.

**Comportamento esperado:** O registro salvo com essa sinalização não deve ser exibido na base oficial enquanto não for revisado e validado.

## RN10 — Prevenção de Duplicidade

**Regra:** O sistema deve evitar cadastros duplicados de usuários (RN01) e de espécies (mesmo nome popular ou científico), bem como solicitações duplicadas de análise de imagem decorrentes de envios repetidos.

**Comportamento esperado:** Envios repetidos ou cadastros com chaves duplicadas devem ser bloqueados ou tratados de forma a não gerar registros redundantes.

## Validação geral

Após as alterações das regras de negócio, a suíte de testes foi executada com o comando:

`py manage.py test users.tests analysis.tests --settings=config.settings_test`

**Resultado registrado:** 78 testes executados, todos aprovados (`OK`).
