# Gerenciar processos (ps, top e cron)

## Objetivo e ambiente

Gerar uma lista de processos em arquivo, acompanhar o sistema com `top` e agendar uma tarefa com `cron`. Instância Amazon Linux por SSH. Duração prevista: cerca de 45 minutos.

## Comandos usados

| Comando | Para que serve |
|---|---|
| `sudo ps -aux` | Lista todos os processos |
| `grep -v root` | Remove as linhas que contêm `root` |
| `sudo tee SharedFolders/processes.csv` | Salva e mostra o resultado |
| `top` / `top -hv` | Monitor em tempo real / ajuda e versão |
| `sudo crontab -e` / `sudo crontab -l` | Edita / lista as tarefas agendadas |

## Passo a passo

1. Em `companyA`: `sudo ps -aux | grep -v root | sudo tee SharedFolders/processes.csv` e conferir com `cat`.
2. `top`, observar o resumo de tarefas (em execução, dormindo, paradas, zumbi) e sair com `q`.
3. `sudo crontab -e`: definir `SHELL`, `PATH`, `MAILTO` e a linha que roda a auditoria dos `.csv`, gravando em `SharedFolders/filteredAudit.csv`.
4. Salvar com `Esc` e `:wq`; conferir com `sudo crontab -l`.

## Pontos de atenção

- Os cinco campos do cron são minuto, hora, dia do mês, mês e dia da semana.
- O objetivo fala em uma vez por dia, mas `0 * * * *` roda **de hora em hora**. Uma vez por dia seria `0 0 * * *`.
- O enunciado pede para tirar também os processos com `[ ]`, mas o comando só filtra `root`; para os dois: `grep -v -e root -e '\['`.
- O cron não parte da minha pasta atual, então o ideal é usar caminhos completos.

## O que aprendi

- `ps` é uma foto dos processos e `top` é o acompanhamento ao vivo.
- O `cron` automatiza tarefas repetidas, e vale conferir se a expressão faz mesmo o que se pretende.
