# Gerenciar arquivos de log (secure e lastlog)

## Objetivo e ambiente

Ler o log de autenticação e o registro de últimos acessos dos usuários. Instância Linux por SSH. Duração prevista: de 5 a 10 minutos.

## Comandos usados

| Comando | Para que serve |
|---|---|
| `sudo less /tmp/log/secure` | Lê o log de autenticação de exemplo |
| `q` | Sai do `less` |
| `sudo lastlog` | Último login de cada usuário |

## Passo a passo

1. Conferir a pasta com `pwd`.
2. Abrir o log com `less`, percorrer e sair.
3. Executar `sudo lastlog`.
4. Pensar no que esses dados respondem para a empresa (desafio).

## Pontos de atenção

- O caminho normal é `/var/log/secure`; o laboratório usa uma amostra em `/tmp/log/secure`.
- Dentro do `less`, `/Failed` procura tentativas que falharam.
- Logs podem conter dados sensíveis, como usuários e endereços.

## O que aprendi

- Muitas falhas de senha em sequência e vindas do mesmo endereço indicam tentativa de invasão.
- Contas que nunca fizeram login são candidatas a revisão ou remoção.
