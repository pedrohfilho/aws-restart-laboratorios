# Introdução ao AWS IAM: política de senha, usuários, grupos e permissões

> **Status: rascunho antecipado.** Escrito a partir das instruções do laboratório, antes de executá-lo. Ao fazer o laboratório, validar os passos e preencher "O que observei".

## Objetivo e ambiente

Explorar o AWS Identity and Access Management (IAM): definir uma política de senha para a conta, conhecer usuários e grupos já criados, colocar cada usuário no grupo certo e testar, entrando como cada um, o efeito das permissões. O ambiente traz três usuários (`user-1`, `user-2`, `user-3`), três grupos (`S3-Support`, `EC2-Support`, `EC2-Admin`) e uma instância EC2. Duração prevista: cerca de 60 minutos.

## Serviços e conceitos

| O que | Para que serve |
|---|---|
| IAM, Account settings | Política de senha válida para toda a conta |
| Usuário IAM | Identidade com credenciais próprias (senha de console, chaves) |
| Grupo de usuários | Reúne usuários que precisam das mesmas permissões |
| Política gerenciada | Política pronta (ex.: `AmazonEC2ReadOnlyAccess`, `AmazonS3ReadOnlyAccess`) |
| Política em linha (inline) | Política ligada a um único grupo ou usuário (`EC2-Admin-Policy`) |
| URL de login de usuários IAM | Endereço próprio da conta para entrar como usuário IAM |
| Janela anônima do navegador | Permite entrar como outro usuário sem sair do console principal |

Estrutura de uma política: `Effect` (permitir ou negar), `Action` (chamadas de API) e `Resource` (a quais recursos se aplica).

## Passo a passo previsto

**Tarefa 1: política de senha**
1. No IAM, abrir **Account settings** e **Change password policy**.
2. Subir o tamanho mínimo de 8 para **10** caracteres, marcar todas as opções (menos a que exige redefinição pelo administrador na expiração) e manter 90 dias de expiração e 5 senhas sem reutilizar.
3. **Save changes**.

**Tarefa 2: explorar usuários e grupos**
1. Em **Users**, abrir `user-1`: sem permissões, sem grupos, com senha de console.
2. Em **User groups**, abrir `EC2-Support` e ver a política `AmazonEC2ReadOnlyAccess`; expandir para ler o JSON.
3. Repetir com `S3-Support` (`AmazonS3ReadOnlyAccess`) e `EC2-Admin` (política em linha que permite descrever, iniciar e parar instâncias).

**Tarefa 3: colocar usuários nos grupos**

| Usuário | Grupo | Efeito |
|---|---|---|
| `user-1` | `S3-Support` | Somente leitura no S3 |
| `user-2` | `EC2-Support` | Somente leitura no EC2 |
| `user-3` | `EC2-Admin` | Ver, iniciar e parar instâncias EC2 |

Em cada grupo: aba **Users > Add users**, marcar o usuário, **Add users**. No fim, a lista de grupos deve mostrar **1** em cada coluna de usuários. Erros de "não autorizado" neste passo podem ser ignorados.

**Tarefa 4: entrar e testar**
1. No **Dashboard** do IAM, copiar a **Sign-in URL for IAM users**.
2. Abrir uma janela anônima, colar a URL e entrar como `user-1` (usuário e senha fornecidos no laboratório). No S3, listar buckets: funciona. No EC2, **Instances**: erro de não autorizado.
3. Sair e entrar como `user-2`. No EC2, vê a instância, mas **Stop instance** falha com erro. No S3, aparece "sem permissão para listar buckets".
4. Sair e entrar como `user-3`. No EC2, **Stop instance** funciona e a instância vai para **Stopping**.
5. Fechar a janela anônima.

**Fim:** **End Lab** e confirmar.

## Dificuldades prováveis

- **Esquecer de anotar a região** no início. Sem ela, a instância pode não aparecer ao entrar como `user-2` ou `user-3`.
- **Entrar na janela anônima já logado em outra conta.** Por isso a janela anônima, e sair de cada usuário antes de entrar no próximo.
- **Contagem diferente de 1 por grupo.** Revisar se cada usuário foi para o grupo certo.
- **Erros de "não autorizado" na conta do laboratório.** São esperados na Tarefa 3 e não atrapalham.
- **Digitar usuário ou senha errados.** Os valores vêm no texto do laboratório; não publicar aqui.

## O que observei

_(preencher ao executar)_

## O que aprendi (previsto)

- Permissões ficam melhor em grupos do que em usuários individuais.
- Um usuário novo do IAM começa sem nenhuma permissão (negação implícita).
- Políticas gerenciadas são prontas e atualizam todos que as usam; políticas em linha servem para casos pontuais.
- O princípio do menor privilégio: cada pessoa recebe só o que sua função exige.
- A política de senha vale para toda a conta.
