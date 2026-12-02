# Instalar e configurar a AWS CLI em uma instância Red Hat

> **Status: rascunho antecipado.** Escrito a partir das instruções do laboratório, antes de executá-lo. Ao fazer o laboratório, validar os passos e preencher "O que observei".

## Objetivo e ambiente

Instalar a AWS CLI em uma instância EC2 Red Hat (que não vem com a CLI), conectar a CLI à conta com uma chave de acesso e usá-la para consultar o IAM. No fim há um desafio: baixar a política `lab_policy` pela CLI, sem o console. Duração prevista: cerca de 45 minutos.

## Serviços e comandos

| Comando ou serviço | Para que serve |
|---|---|
| SSH (`ssh -i labsuser.pem ec2-user@<ip>`) / PuTTY com `.ppk` | Entrar na instância |
| `chmod 400 labsuser.pem` | Restringe a permissão da chave (obrigatório para o SSH) |
| `curl ... -o awscliv2.zip` | Baixa o instalador |
| `unzip -u awscliv2.zip` | Descompacta |
| `sudo ./aws/install` | Instala a CLI |
| `aws --version`, `aws help` | Confere a instalação |
| `aws configure` | Grava chave de acesso, chave secreta, região e formato |
| `aws iam list-users` | Lista usuários IAM (teste da CLI) |
| `aws iam list-policies --scope Local` | Lista políticas gerenciadas pelo cliente |
| `aws iam get-policy-version` | Traz o JSON de uma versão de política |

## Passo a passo previsto

**Tarefa 1: conectar por SSH**
1. No Vocareum, **Details > Show**. Windows: **Download PPK** (`labsuser.ppk`); macOS/Linux: **Download PEM** (`labsuser.pem`). Anotar o `PublicIP`.
2. Windows: abrir o PuTTY e configurar a sessão com o `.ppk`. macOS/Linux: na pasta do arquivo, `chmod 400 labsuser.pem` e `ssh -i labsuser.pem ec2-user@<ip>`; responder `yes` na primeira conexão.

**Tarefa 2: instalar a CLI**
1. `curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip"`.
2. `unzip -u awscliv2.zip`.
3. `sudo ./aws/install`.
4. `aws --version` mostra a versão; `aws help` abre a ajuda (sair com `q`).

**Tarefa 3: ver o IAM no console**
1. **IAM > Users > awsstudent**: na aba de permissões, abrir a `lab_policy` e ver o JSON.
2. Em **Security credentials**, localizar o ID da chave de acesso do usuário.

**Tarefa 4: configurar a CLI**
1. `aws configure`.
2. Informar a chave de acesso e a chave secreta (em **Details > Show** no Vocareum), região `us-west-2` e formato `json`.

**Tarefa 5: testar**
1. `aws iam list-users`. Resposta esperada: JSON com os usuários da conta.

**Desafio:** baixar a `lab_policy` só com a CLI.
- `aws iam list-policies --scope Local` para achar a política do cliente (ARN e versão padrão).
- `aws iam get-policy-version --policy-arn <arn da lab_policy> --version-id v1 > lab_policy.json` para salvar o JSON em arquivo.

**Fim:** **End Lab** e confirmar.

## Dificuldades prováveis

- **Chave `.pem` com permissão aberta.** O SSH recusa; rodar `chmod 400`.
- **Windows sem `chmod`.** Usar PuTTY com o `.ppk`.
- **Mensagens de permissão negada no console do IAM.** O lab avisa que podem ser ignoradas.
- **Colar a chave secreta errada** em `aws configure`. Se der erro de autenticação, rodar `aws configure` de novo.
- **Região.** Usar `us-west-2`, conforme o lab.
- **`<ip-address>` e `<arn>`** são placeholders; trocar sem os sinais `<` e `>`.
- **Não publicar** a chave de acesso nem a secreta.

## O que observei

_(preencher ao executar)_

## O que aprendi (previsto)

- A CLI permite controlar a AWS por linha de comando e automatizar tarefas.
- Ela autentica com chave de acesso e chave secreta; o console usa usuário e senha.
- Dá para instalar a CLI em qualquer Linux e usá-la com `--scope`, `get-policy-version` e redirecionamento (`>`) para extrair configurações.
- Consultar a documentação da CLI faz parte do trabalho.
