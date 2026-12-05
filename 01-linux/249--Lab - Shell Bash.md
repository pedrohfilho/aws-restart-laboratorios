# O shell Bash (alias e variável PATH)

## Objetivo e ambiente

Criar um atalho para backup e entender como o sistema encontra os programas pela variável `PATH`. Instância Amazon Linux por SSH. Duração prevista: cerca de 30 minutos.

## Comandos usados

| Comando | Para que serve |
|---|---|
| `alias backup='tar -cvzf '` | Cria o atalho `backup` |
| `backup backup_companyA.tar.gz CompanyA` | Usa o atalho |
| `./hello.sh` / `./bin/hello.sh` | Executa informando o caminho |
| `echo $PATH` | Mostra as pastas de busca |
| `PATH=$PATH:/home/ec2-user/CompanyA/bin` | Acrescenta uma pasta |

## Passo a passo

1. Criar o alias e fazer o backup de `CompanyA`; conferir com `ls`.
2. Executar `hello.sh` de dentro de `bin` e depois pela pasta de cima, com o caminho.
3. Chamar só `hello.sh` fora da pasta: `command not found`.
4. Ver o `PATH`, acrescentar a pasta `bin` e executar de novo.

## Pontos de atenção

- Alias e mudança no `PATH` valem só na sessão; para ficarem fixos, colocar no `~/.bashrc`.
- Sempre manter o `$PATH` antigo ao acrescentar pasta, senão os comandos do sistema deixam de ser encontrados.
- A pasta atual não é procurada automaticamente, por isso o `./`.

## O que aprendi

- Alias economiza digitação em comandos repetidos.
- O Linux procura executáveis na ordem das pastas do `PATH`.
