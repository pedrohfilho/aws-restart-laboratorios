# Gerenciar permissões de arquivo (chown e chmod)

## Objetivo e ambiente

Ajustar dono, grupo e permissões das pastas da empresa de acordo com a função de cada pessoa. Instância Amazon Linux por SSH, usando os usuários e grupos criados antes. Duração prevista: cerca de 35 minutos.

## Comandos usados

| Comando | Para que serve |
|---|---|
| `sudo chown -R dono:grupo pasta` | Troca dono e grupo, incluindo o conteúdo |
| `sudo chmod g+w arquivo` | Modo simbólico: dá escrita ao grupo |
| `sudo chmod 764 arquivo` | Modo absoluto (numérico) |
| `ls -l` / `ls -laR pasta` | Confere as permissões |

## Passo a passo

1. `chown -R mjackson:Personnel` na pasta `companyA`.
2. `chown -R ljuan:HR HR` e `chown -R mmajor:Finance HR/Finance`.
3. Criar `symbolic_mode_file` e aplicar `chmod g+w`.
4. Criar `absolute_mode_file` e aplicar `chmod 764`.
5. `chown -R eowusu:Shipping Shipping` e `chown -R nwolf:Sales Sales`.
6. Validar tudo com `ls -l` e `ls -laR`.

## Pontos de atenção

- Os valores são leitura 4, escrita 2 e execução 1. Em `764`: dono `rwx`, grupo `rw-`, outros `r--`.
- `-R` altera tudo que está dentro; conferir a pasta antes.
- O Linux diferencia maiúsculas: o nome do grupo e da pasta precisam estar exatos.

## O que aprendi

- Permissão tem três públicos: dono, grupo e outros.
- O modo simbólico muda um detalhe; o numérico define o conjunto inteiro.
- Dar acesso por grupo é mais fácil de manter do que usuário por usuário.
