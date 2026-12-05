# Editar arquivos (Vim e nano)

## Objetivo e ambiente

Praticar os dois editores de terminal mais comuns, começando pelo tutorial do Vim (`vimtutor`). Instância Amazon Linux por SSH. Duração prevista: cerca de 1 hora.

## Comandos usados

| Comando ou tecla | Para que serve |
|---|---|
| `vimtutor` | Tutorial interativo do Vim |
| `sudo yum install vim` | Instala o Vim, se faltar |
| `vim helloworld` | Cria ou abre o arquivo |
| `i` / `Esc` | Entra e sai do modo de inserção |
| `:w` / `:wq` / `:q!` | Salva / salva e sai / sai descartando |
| `dd` / `u` | Apaga a linha / desfaz |
| `nano cloudworld` | Cria ou abre o arquivo no nano |
| `Ctrl+O` / `Ctrl+X` | Salva / sai no nano |

## Passo a passo

1. `vimtutor` e fazer as primeiras lições; sair com `:q!`.
2. `vim helloworld`, `i`, escrever duas linhas, `Esc`, `:wq`.
3. Reabrir, acrescentar uma terceira linha, `Esc` e `:q!`.
4. Abrir de novo e comparar: a terceira linha não foi salva.
5. Testar `dd`, `u` e `:w`.
6. `nano cloudworld`, escrever, `Ctrl+O`, **Enter**, `Ctrl+X`; reabrir para conferir.

## Pontos de atenção

- No Vim, se o teclado "não escreve", provavelmente está no modo normal: apertar `i`.
- `:q!` joga fora tudo que não foi salvo.
- Os atalhos do nano aparecem no rodapé da tela (`^` significa Ctrl).

## O que aprendi

- O Vim trabalha com modos e é muito rápido depois que se pega o jeito; o nano é mais direto para quem está começando.
- Saber editar pelo terminal é necessário para mexer em configuração de servidor.
