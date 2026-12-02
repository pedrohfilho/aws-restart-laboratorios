# Endurecimento de sistemas com o Patch Manager (AWS Systems Manager)

> **Status: rascunho antecipado.** Escrito a partir das instruções do laboratório, antes de executá-lo. Ao fazer o laboratório, validar os passos e preencher "O que observei".

## Objetivo e ambiente

Manter servidores atualizados é difícil quando há centenas de máquinas. Neste laboratório uso o **Patch Manager**, recurso do AWS Systems Manager, para aplicar atualizações em instâncias Linux com a linha de base padrão, criar uma linha de base personalizada para Windows, aplicá-la por grupo de patches e verificar a conformidade. O ambiente já vem com seis instâncias EC2: três Linux e três Windows. Duração prevista: cerca de 60 minutos.

## Serviços e conceitos

| O que | Para que serve |
|---|---|
| Systems Manager, Fleet Manager | Lista as instâncias gerenciadas |
| Patch Manager | Verifica e instala atualizações nas instâncias |
| Linha de base de patches (patch baseline) | Regras de quais atualizações são aprovadas ou rejeitadas |
| Grupo de patches e tag `Patch Group` | Liga um conjunto de instâncias a uma linha de base |
| Run Command e documento SSM | Mecanismo usado por baixo para executar o patch |
| Relatório de conformidade | Mostra quais instâncias estão atualizadas |

## Passo a passo previsto

**Tarefa 1: Linux com a linha de base padrão**
1. No Systems Manager, abrir **Fleet Manager** e conferir as seis instâncias. Opcional: abrir os detalhes de `Linux-1`.
2. Em **Patch Manager**, escolher **Patch now** (linha de base `AWS-AmazonLinux2DefaultPatchBaseline`).
3. Configurar: operação **Scan and install**, reinício **Reboot if needed**, instâncias **somente as que eu especificar**, por tag `Patch Group` = `LinuxProd`. As instâncias Linux já vêm com essa tag.
4. **Patch now** e acompanhar o status das três instâncias.

**Tarefa 2: linha de base personalizada para Windows**
1. Em **Patch baselines**, **Create patch baseline** com o nome `WindowsServerSecurityUpdates`, sistema **Windows**, sem marcar como padrão.
2. Primeira regra: produto `WindowsServer2019` (desmarcando "All"), severidade **Critical**, classificação **SecurityUpdates**, aprovação automática em 3 dias, relatório **Critical**.
3. Segunda regra: mesmo produto, severidade **Important**, classificação **SecurityUpdates**, 3 dias, relatório **High**.
4. Criar a linha de base. Depois, com ela selecionada, **Ações > Modify patch groups** e adicionar o grupo `WindowsProd`.

**Tarefa 3: aplicar nas instâncias Windows**
1. No **EC2 > Instâncias**, adicionar a tag `Patch Group` = `WindowsProd` em `Windows-1`, `Windows-2` e `Windows-3`.
2. Voltar ao Patch Manager, **Patch now** com a mesma configuração, agora com a tag `WindowsProd`.
3. Abrir o link do **Execution ID**, depois o **Output** de uma instância em andamento e expandir a saída para ver o `PatchGroup: WindowsProd`.

**Tarefa 4: verificar conformidade**
1. No **Dashboard** do Patch Manager, o resumo deve mostrar **Compliant: 6**.
2. Em **Compliance reporting**, as seis instâncias devem estar **Compliant**. Rolar para ver as contagens de não conformidade, a data da última operação e o ID da linha de base.
3. Abrir o Node ID de uma instância Windows e, na aba **Patch**, ver os patches instalados e o horário.

**Fim:** **End Lab** e confirmar.

## Dificuldades prováveis

- **Erro Access Denied ao iniciar.** Fechar a caixa de erro e iniciar de novo.
- **A linha de base criada não aparece.** Pode estar na segunda página da lista; usar a busca.
- **Esquecer de tirar o "All" dos produtos.** A regra precisa ficar só com `WindowsServer2019`.
- **Instâncias sem aparecer para patch.** A tag precisa ter exatamente a chave `Patch Group` e o valor correto (`LinuxProd` ou `WindowsProd`).
- **Demora.** O patch com reinício leva alguns minutos; atualizar a página até as três instâncias concluírem.

## O que observei

_(preencher ao executar)_

## O que aprendi (previsto)

- Uma linha de base de patches define o que é aprovado e quando; existe uma padrão por sistema e dá para criar a própria.
- Grupos de patches, feitos por tag, ligam instâncias a uma linha de base.
- O Patch Manager usa o Run Command por baixo e mostra a conformidade de todas as instâncias em um só painel.
- Manter sistemas atualizados reduz a superfície de ataque, e isso se escala com automação.
