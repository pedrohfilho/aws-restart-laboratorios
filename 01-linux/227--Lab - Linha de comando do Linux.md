# Linha de comando do Linux (informações do sistema e histórico)

## Objetivo e ambiente

Descobrir informações sobre o sistema e a sessão atual e reaproveitar comandos pelo histórico do Bash, em uma instância Amazon Linux acessada por SSH. Duração prevista: cerca de 30 minutos.

## Comandos usados

| Comando | Para que serve |
|---|---|
| `whoami` | Mostra o usuário atual |
| `hostname -s` | Nome curto da máquina |
| `uptime -p` | Há quanto tempo o sistema está ligado, em formato legível |
| `who -H -a` | Quem está conectado, com cabeçalhos e detalhes |
| `TZ=America/New_York date` | Data e hora em outro fuso |
| `cal -j`, `cal -s`, `cal -m` | Calendário juliano, começando no domingo ou na segunda |
| `id ec2-user` | IDs de usuário e grupos |
| `history` | Lista os comandos já digitados |
| `Ctrl+R` | Busca no histórico |
| `!!` | Repete o último comando |

## Passo a passo

1. Conectar por SSH como no laboratório anterior.
2. Digitar `whoa` e apertar **Tab** para completar `whoami`.
3. Executar `hostname -s`, `uptime -p` e `who -H -a`.
4. Comparar `date` nos fusos de Nova York e Los Angeles.
5. Testar `cal -j`, `cal -s` e `cal -m`; depois `id ec2-user`.
6. `history`, `Ctrl+R` procurando `TZ`, **Tab** para editar o comando encontrado.
7. `date` seguido de `!!`.

## Pontos de atenção

- Se o relógio do sistema estiver errado, os fusos também saem errados.
- `!!` executa de imediato; conferir qual foi o último comando antes de usar com `sudo`.
- O histórico guarda o que foi digitado, então senha não deve ir na linha de comando.

## O que aprendi

- Os primeiros comandos de qualquer diagnóstico respondem quem sou, em qual máquina estou e há quanto tempo ela está no ar.
- **Tab**, `Ctrl+R` e `!!` poupam digitação e evitam erro.
- A variável `TZ` muda o fuso só para aquele comando.
