# Gerenciamento de software (yum e instalação da AWS CLI)

## Objetivo e ambiente

Atualizar o sistema com o gerenciador de pacotes, desfazer uma instalação pelo histórico e instalar e configurar a AWS CLI. Instância Linux por SSH. Duração prevista: cerca de 35 minutos.

## Comandos usados

| Comando | Para que serve |
|---|---|
| `sudo yum -y check-update` | Consulta atualizações |
| `sudo yum update --security` | Aplica só as de segurança |
| `sudo yum -y upgrade` | Atualiza os pacotes |
| `sudo yum install httpd -y` | Instala o Apache |
| `sudo yum history list` / `info <id>` | Lista e detalha as transações |
| `sudo yum -y history undo <id>` | Desfaz uma transação |
| `python3 --version` / `pip3 --version` | Verifica Python e pip |
| `curl ... -o awscliv2.zip`, `unzip`, `sudo ./aws/install` | Instala a AWS CLI |
| `aws configure` | Define região e formato de saída |
| `aws ec2 describe-instance-attribute --instance-id <id> --attribute instanceType` | Consulta o tipo da instância |

## Passo a passo

1. Consultar e aplicar atualizações e instalar o `httpd`.
2. Em `yum history list`, anotar o ID da instalação, ver os detalhes e desfazer.
3. Baixar o instalador oficial da AWS CLI, descompactar, instalar e testar com `aws help`.
4. `aws configure`: chaves em branco, região `us-west-2`, saída `json`.
5. Colar as credenciais temporárias do laboratório em `~/.aws/credentials`.
6. Pegar o ID do `Command Host` no console e consultar o tipo da instância (`t3.micro`).

## Pontos de atenção

- Credenciais nunca vão para o repositório, nem as temporárias.
- Conferir o ID da transação antes do `undo`.
- O arquivo de credenciais fica na pasta do usuário que vai rodar a CLI; usar `sudo` para editar pode criar o arquivo com dono errado.

## O que aprendi

- O gerenciador de pacotes guarda histórico, o que permite voltar atrás.
- Atualização de segurança pode ser aplicada separadamente.
- Com a AWS CLI dá para consultar recursos da conta pelo terminal.
