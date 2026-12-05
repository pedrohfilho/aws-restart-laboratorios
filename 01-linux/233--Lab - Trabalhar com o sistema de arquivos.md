# Trabalhar com o sistema de arquivos (pastas, cópia, movimentação e exclusão)

## Objetivo e ambiente

Montar a estrutura de pastas da empresa fictícia `CompanyA` e depois reorganizá-la. Instância Amazon Linux por SSH. Duração prevista: cerca de 30 minutos.

## Comandos usados

| Comando | Para que serve |
|---|---|
| `pwd` / `cd` | Mostra e troca a pasta atual |
| `mkdir A B C` | Cria várias pastas |
| `touch arquivo` | Cria arquivo vazio |
| `ls -laR` | Lista tudo, incluindo subpastas |
| `cp -r origem destino` | Copia pasta com o conteúdo |
| `mv origem destino` | Move ou renomeia |
| `rm arquivo` | Apaga arquivo |
| `rmdir pasta` | Apaga pasta vazia |

## Passo a passo

**Criar**
1. Em `/home/ec2-user`, criar `CompanyA` com `Finance`, `HR` e `Management`.
2. Criar os arquivos `.csv` de cada pasta com `touch`, usando também caminhos relativos (`touch Management/Managers.csv`).
3. Conferir com `ls -laR`.

**Reorganizar**
1. `cp -r Finance HR`.
2. `rmdir Finance` falha porque a pasta não está vazia; apagar os arquivos e repetir.
3. `mv Management HR`.
4. Dentro de `HR`, criar `Employees` e mover `Assessments.csv` e `TrialPeriod.csv` para lá.

## Pontos de atenção

- `rm -r` apaga a pasta inteira sem lixeira; conferir o caminho antes.
- O roteiro tem um erro de digitação na extensão de um arquivo (`.csvv` ou `.cvs`); o certo é `.csv`.
- `../` volta um nível; `ls` depois de cada passo evita surpresa.

## O que aprendi

- Caminho relativo e absoluto levam ao mesmo lugar, mas o relativo depende de onde estou.
- `cp` precisa de `-r` para pastas; `mv` não.
- `rmdir` é uma proteção: só remove pasta vazia.
