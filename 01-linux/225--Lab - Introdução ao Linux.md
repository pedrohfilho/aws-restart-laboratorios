# Introdução ao Linux (acesso por SSH e man pages)

## Objetivo e ambiente

Acessar uma instância Amazon Linux (`Command Host`, em uma sub-rede pública) por SSH e aprender a consultar a documentação do próprio sistema com o comando `man`. Duração prevista: cerca de 30 minutos.

## Comandos usados

| Comando | Para que serve |
|---|---|
| `ssh -i labsuser.pem ec2-user@<ip-publico>` | Conecta na instância pelo terminal (Mac/Linux) |
| `chmod 400 labsuser.pem` | Deixa a chave somente leitura, exigência do SSH |
| `man man` | Abre o manual do próprio comando `man` |
| `q` | Sai do manual |

## Passo a passo

**Tarefa 1: conectar**
1. **Start Lab** e esperar o status `ready`.
2. Em **Details > Show**, baixar a chave (`.ppk` para o PuTTY no Windows, `.pem` para Mac/Linux) e anotar o IP público.
3. Windows: abrir o PuTTY, informar o IP, carregar o `.ppk` e entrar como `ec2-user`.

**Tarefa 2: explorar as man pages**
1. `man man`.
2. Percorrer com as setas e identificar os cabeçalhos: `NAME`, `SYNOPSIS`, `DESCRIPTION`, `OPTIONS`, `EXAMPLES`, `FILES`, `SEE ALSO`.
3. Reparar nos números das seções descritos em `DESCRIPTION`.
4. `q` para sair.

## Pontos de atenção

- A chave de acesso é do laboratório e não vai para o repositório.
- Dentro do `man`, `/palavra` busca um texto e `n` vai para a próxima ocorrência.
- Com par de chaves não há senha.

## O que aprendi

- O Linux traz a própria documentação; `man comando` é o primeiro lugar para tirar dúvida.
- `SYNOPSIS` mostra a forma de uso e `OPTIONS` explica cada opção.
- O acesso remoto a um servidor é feito por SSH com par de chaves.
