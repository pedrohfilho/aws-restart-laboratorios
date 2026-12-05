# Trabalhar com arquivos (backup com tar e registro do backup)

## Objetivo e ambiente

Compactar a pasta `CompanyA` inteira, anotar quando o backup foi feito e mover o arquivo para a pasta da equipe de IA. Instância Amazon Linux por SSH. Duração prevista: cerca de 30 minutos.

## Comandos usados

| Comando | Para que serve |
|---|---|
| `ls -R CompanyA` | Confere a estrutura |
| `tar -csvpzf backup.CompanyA.tar.gz CompanyA` | Cria o arquivo compactado |
| `touch SharedFolders/backups.csv` | Cria o arquivo de registro |
| `echo "..." \| sudo tee SharedFolders/backups.csv` | Grava o texto no arquivo e mostra na tela |
| `cat SharedFolders/backups.csv` | Lê o registro |
| `mv ../backup.CompanyA.tar.gz IA/` | Move o backup |

## Passo a passo

1. Em `/home/ec2-user`, conferir a pasta e criar o backup com `tar`; verificar com `ls`.
2. Entrar em `CompanyA`, criar `SharedFolders/backups.csv` e registrar data, hora e nome do arquivo.
3. Mover o backup para `IA/` e conferir com `ls . IA`.

## Pontos de atenção

- No `tar`: `c` cria, `v` mostra os arquivos, `z` comprime com gzip, `p` preserva permissões e `f` indica o nome, por isso vem por último.
- `tee` sem `-a` sobrescreve o arquivo; para acumular o histórico de backups usar `tee -a`.
- Para restaurar: `tar -xzvf arquivo.tar.gz`.

## O que aprendi

- Um único `.tar.gz` guarda a estrutura inteira e facilita copiar para outro lugar.
- Registrar os backups mostra quando foi o último e evita repetir sem necessidade.
- O operador `|` passa a saída de um comando para o próximo.
