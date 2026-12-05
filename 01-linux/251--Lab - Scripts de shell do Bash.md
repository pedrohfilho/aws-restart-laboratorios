# Scripts de shell do Bash (backup automatizado)

## Objetivo e ambiente

Escrever um script que gera o backup compactado da pasta `CompanyA` com a data no nome. Instância Amazon Linux por SSH. Duração prevista: cerca de 25 minutos.

## Script

```bash
#!/bin/bash
DAY="$(date +%Y_%m_%d)"
BACKUP="/home/$USER/backups/$DAY-backup-CompanyA.tar.gz"
tar -csvpzf $BACKUP /home/$USER/CompanyA
```

## Passo a passo

1. `touch backup.sh` e `chmod 755 backup.sh`.
2. `vi backup.sh`, escrever o script e salvar com `:wq`.
3. Executar com `./backup.sh`.
4. Conferir com `ls backups/`.

## Pontos de atenção

- A pasta `backups` precisa existir; um `mkdir -p "/home/$USER/backups"` no script evita erro.
- A mensagem `Removing leading '/' from member names` é um aviso normal do `tar`.
- Rodar duas vezes no mesmo dia sobrescreve o arquivo; acrescentar hora e minuto resolve.
- Com `sudo` ou no cron, `$USER` pode mudar; caminho fixo é mais seguro.

## O que aprendi

- A linha `#!/bin/bash` diz qual interpretador usar.
- `$(comando)` guarda o resultado em uma variável.
- Um script como esse pode ser agendado no `cron` para fazer o backup todo dia.
