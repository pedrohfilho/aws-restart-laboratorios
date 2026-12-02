# Usar o AWS Systems Manager (Inventory, Run Command, Parameter Store e Session Manager)

> **Status: rascunho antecipado.** Escrito a partir das instruções do laboratório, antes de executá-lo. Ao fazer o laboratório, validar os passos e preencher "O que observei".

## Objetivo e ambiente

Conhecer quatro capacidades do AWS Systems Manager em uma instância EC2 chamada `Managed Instance` (que já tem o agente SSM): gerar inventário, instalar uma aplicação com Run Command, ligar um recurso da aplicação com Parameter Store e abrir um terminal com Session Manager, tudo sem SSH. Duração prevista: cerca de 30 minutos.

## Serviços e conceitos

| O que | Para que serve |
|---|---|
| Fleet Manager, Inventory | Coleta e lista software e configurações das instâncias |
| Associação (`Inventory-Association`) | Regra que roda o inventário de tempos em tempos |
| Run Command e documento "Install Dashboard App" | Executa um script em uma ou muitas instâncias, sem conexão remota |
| Parameter Store | Guarda configurações e segredos, em caminhos hierárquicos |
| Session Manager | Terminal no navegador, sem portas abertas, sem chaves SSH, com auditoria |
| Agente SSM | Registra a instância no serviço |

## Passo a passo previsto

**Tarefa 1: inventário**
1. **Systems Manager > Fleet Manager > Account management > Set up inventory**.
2. Nome `Inventory-Association`; alvos: selecionar manualmente `Managed Instance`; deixar o resto padrão e **Setup Inventory**. Deve aparecer "Setup inventory request succeeded".
3. Abrir o **Node ID > aba Inventory** e olhar os aplicativos instalados e os outros tipos de inventário.

**Tarefa 2: instalar a aplicação com Run Command**
1. **Run Command > Run command**.
2. Filtrar documentos por **Owner > Owned by me** (escolher na lista, sem digitar) e selecionar o documento "Install Dashboard App" (versão padrão).
3. **Target selection:** escolher instâncias manualmente e marcar `Managed Instance`.
4. Desmarcar o envio de saída para o S3; opcionalmente expandir **AWS command line interface command** para ver o equivalente em CLI.
5. **Run**. Em 1 a 2 minutos o status geral vira **Success** (usar o botão atualizar).
6. No Vocareum, **Details > Show** e copiar o `ServerIP`; abrir em outra aba. Aparece o painel **Widget Manufacturing Dashboard**.

**Tarefa 3: Parameter Store**
1. Manter a aba do painel aberta e, em **Parameter Store > Create parameter**, criar `/dashboard/show-beta-features`, descrição "Display beta features", valor `True` (tipo e camada padrão).
2. Atualizar a página do painel: agora aparecem **três gráficos** (o terceiro é o recurso em beta).
3. Opcional: apagar o parâmetro e atualizar; o terceiro gráfico some.

**Tarefa 4: Session Manager**
1. **Session Manager > Start session**, escolher `Managed Instance` e iniciar. Clicar na janela para ativar o cursor.
2. `ls /var/www/html` lista os arquivos da aplicação.
3. Descobrir a região pelos metadados da instância, exportar `AWS_DEFAULT_REGION` e rodar `aws ec2 describe-instances` para ver o JSON da instância.

**Fim:** **End Lab** e confirmar.

## Dificuldades prováveis

- **Digitar "Owner" e "Owned by me" na busca.** O lab avisa que não funciona; escolher pelas opções do filtro.
- **Documento não aparece.** Conferir o filtro e a região.
- **Status do comando demora.** Esperar 1 a 2 minutos e atualizar.
- **Painel não abre.** Usar `http://` com o `ServerIP`, e conferir que o comando terminou com sucesso.
- **Nome do parâmetro.** Tem de ser exatamente `/dashboard/show-beta-features`, com valor `True`.
- **Cursor não aparece no terminal.** Clicar dentro da janela da sessão.
- **Instância não aparece nas listas.** Deve ser a `Managed Instance`; se faltar, o agente SSM ainda não registrou.

## O que observei

_(preencher ao executar)_

## O que aprendi (previsto)

- O Systems Manager centraliza operação de muitas instâncias sem SSH.
- Run Command roda comandos em escala (por seleção manual ou por tags).
- Parameter Store separa configuração do código; dá para ligar recursos sem reimplantar.
- Session Manager é mais seguro que SSH: sem portas abertas e com registro de auditoria (CloudTrail).
