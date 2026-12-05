# Usuários e grupos (useradd, passwd, groupadd e sudo)

## Objetivo e ambiente

Criar usuários com senha inicial, organizar grupos por área da empresa e entrar com um desses usuários para ver na prática o que o `sudo` permite. Instância Amazon Linux por SSH. Duração prevista: cerca de 45 minutos.

## Comandos usados

| Comando | Para que serve |
|---|---|
| `sudo useradd <usuario>` | Cria o usuário |
| `sudo passwd <usuario>` | Define a senha |
| `sudo cat /etc/passwd \| cut -d: -f1` | Lista só os nomes de usuário |
| `sudo groupadd <grupo>` | Cria o grupo |
| `sudo usermod -a -G <grupo> <usuario>` | Acrescenta o usuário a um grupo |
| `cat /etc/group` | Mostra grupos e membros |
| `su <usuario>` | Troca de usuário |
| `sudo cat /var/log/secure` | Registro de autenticação e uso do `sudo` |

## Passo a passo

1. Criar os dez usuários da tabela do laboratório (por exemplo `arosalez`, `jdoe`, `mjackson`), cada um com a senha inicial fornecida no roteiro. Conferir em `/etc/passwd`.
2. Criar os grupos `Sales`, `HR`, `Finance`, `Personnel`, `CEO`, `Shipping` e `Managers`.
3. Distribuir os usuários conforme o cargo; alguns entram em mais de um grupo. Adicionar o `ec2-user` aos grupos.
4. Conferir com `cat /etc/group`.
5. `su arosalez` e tentar `touch myFile.txt` na pasta do `ec2-user`: permissão negada.
6. Tentar com `sudo`: o usuário não está no `sudoers` e a tentativa é registrada.
7. `exit` e abrir `/var/log/secure` para ver o registro.

## Pontos de atenção

- Usar sempre `-a` junto com `-G`; sem ele, o `usermod` substitui os grupos anteriores.
- Ao digitar senha nada aparece na tela, é normal.
- Gerente também é pessoal, mas nem todo pessoal é gerente.
- Senha inicial igual para todos só serve em laboratório; na vida real deve ser trocada no primeiro acesso.

## O que aprendi

- Cada usuário novo ganha um grupo próprio, e os grupos extras servem para dar permissão por função.
- Poder de administrador deve ficar com poucos: quem não está no `sudoers` não executa como root.
- O `/var/log/secure` registra as tentativas, o que ajuda em auditoria.
