# Gerenciar serviços e monitorar a instância (systemctl, top e CloudWatch)

## Objetivo e ambiente

Iniciar e parar o servidor web Apache (`httpd`) e observar o efeito de uma carga pesada na instância, pelo terminal e pelo Amazon CloudWatch. Amazon Linux 2. Duração prevista: cerca de 30 minutos.

## Comandos usados

| Comando | Para que serve |
|---|---|
| `sudo systemctl status httpd.service` | Mostra o estado do serviço |
| `sudo systemctl start httpd.service` | Inicia |
| `sudo systemctl stop httpd.service` | Para |
| `top` | Uso de CPU e memória por processo |
| `./stress.sh & top` | Gera carga em segundo plano e abre o `top` |

## Passo a passo

1. Ver o status do `httpd` (carregado, mas inativo), iniciar e conferir de novo.
2. Abrir `http://<ip-publico>` no navegador e depois parar o serviço.
3. Rodar `top` para ver a situação normal.
4. Rodar o `stress.sh` (dura cerca de seis minutos) e ver o processo ocupando a CPU.
5. No console, abrir **CloudWatch > Dashboards > Automatic dashboards > EC2** e localizar o pico.
6. Esperar alguns minutos e ver a CPU voltar a cair.

## Pontos de atenção

- `loaded` quer dizer instalado; `active` quer dizer em execução.
- Para o serviço subir junto com a máquina é preciso `systemctl enable`.
- O CloudWatch básico agrega a cada cinco minutos, então o gráfico atrasa.
- O `&` deixa o script rodando em segundo plano.

## O que aprendi

- O `systemctl` é a forma padrão de controlar serviços.
- O `top` mostra o momento; o CloudWatch guarda o histórico e permite criar alarmes.
