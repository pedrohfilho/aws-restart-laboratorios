# Introdução ao Amazon EC2: iniciar, monitorar, redimensionar e encerrar uma instância

> **Status: rascunho antecipado.** Escrito a partir das instruções do laboratório, antes de executá-lo. Ao fazer o laboratório, validar os passos e preencher "O que observei".

## Objetivo e ambiente

Passar pelo ciclo básico de uma instância do Amazon EC2: iniciar um servidor web com proteção contra encerramento, monitorar, liberar o acesso HTTP no grupo de segurança, redimensionar a instância e testar a proteção ao encerrar. Duração prevista: cerca de 45 minutos.

## Serviços e conceitos

| O que | Para que serve |
|---|---|
| Amazon EC2 | Servidores virtuais na nuvem, com capacidade ajustável |
| AMI (Amazon Linux 2023) | Modelo usado para criar a instância |
| Tipo de instância (`t3.micro`, `t3.small`) | Combinação de CPU e memória |
| Grupo de segurança | Firewall virtual da instância; controla o tráfego de entrada e saída |
| Dados do usuário (user data) | Script que roda quando a instância inicia |
| Amazon EBS | Disco da instância (volume raiz de 8 GiB) |
| Proteção contra encerramento | Impede encerrar a instância por engano |
| Amazon CloudWatch | Fornece as métricas da aba Monitoramento |

## Passo a passo previsto

**Tarefa 1: iniciar a instância**
1. No EC2, **Executar instância** e dar o nome `Web Server`.
2. Manter a AMI Amazon Linux 2023 e escolher o tipo `t3.micro`.
3. Em par de chaves, **Prosseguir sem um par de chaves**, porque não haverá login na instância.
4. Em rede, editar, escolher a **Lab VPC** e criar o grupo de segurança `Web Server security group`. Remover a regra de entrada padrão de SSH.
5. Manter o armazenamento padrão (8 GiB).
6. Em **Detalhes avançados**, ativar a **Proteção contra encerramento** e colar o script de dados do usuário. Ele instala o Apache (`httpd`), o habilita para iniciar sozinho, inicia e cria uma página `index.html` com "Hello From Your Web Server!".
7. **Executar instância** e esperar o estado **Em execução** com **2/2 verificações aprovadas**.

**Tarefa 2: monitorar**
1. Na aba **Verificações de status**, conferir a acessibilidade do sistema e da instância.
2. Na aba **Monitoramento**, ver as métricas do CloudWatch (monitoramento básico, a cada 5 minutos).
3. Em **Ações > Monitorar e solucionar problemas > Obter captura de tela da instância**, ver como estaria o console.

**Tarefa 3: liberar o acesso web**
1. Copiar o IPv4 público e abrir em outra aba. A página **não abre**, porque o grupo de segurança não tem regra para a porta 80.
2. Em **Grupos de segurança**, abrir o `Web Server security group`, **Editar regras de entrada** e adicionar: tipo **HTTP**, origem **IPv4 em qualquer lugar**.
3. Atualizar a aba do servidor. Deve aparecer "Hello From Your Web Server!".

**Tarefa 4: redimensionar**
1. **Estado da instância > Interromper instância** e esperar **Stopped**.
2. **Ações > Configurações da instância > Alterar tipo de instância** para `t3.small`.
3. Em **Volumes**, selecionar o volume, **Modificar volume** e passar de 8 para 10 GiB.
4. Voltar em **Instâncias** e **Iniciar instância**.

**Tarefa 5: proteção contra encerramento**
1. **Encerrar (excluir) instância**: deve falhar com mensagem vermelha, porque a proteção está ativa.
2. **Ações > Configurações da instância > Alterar proteção contra encerramento**, desmarcar e salvar.
3. Encerrar de novo; agora funciona.

**Fim:** **End Lab** e confirmar.

## Perguntas do laboratório e respostas previstas

- **Dá para acessar o servidor logo depois de iniciar?** Não. O grupo de segurança não permite entrada na porta 80 (HTTP) até a regra ser criada.

## Dificuldades prováveis

- **Erro Access Denied ao iniciar o laboratório.** Fechar a caixa de erro e escolher **Start Lab** de novo.
- **Só aparece o tipo `t3.micro` ou o limite de volume.** O laboratório avisa que outros tipos e volumes grandes podem estar restritos.
- **Página não abre mesmo com a regra.** Conferir que a regra é HTTP (porta 80), origem de qualquer lugar, e que o endereço é `http://` e não `https://`.
- **Esperar as verificações 2/2.** A instância leva alguns minutos; atualizar a lista.
- **Mudar o tipo com a instância ligada.** Só é possível com ela interrompida.

## O que observei

_(preencher ao executar)_

## O que aprendi (previsto)

- O ciclo de vida de uma instância: pendente, em execução, interrompida e encerrada. Parada não cobra instância, mas o EBS continua cobrando.
- O grupo de segurança bloqueia tudo por padrão; o tráfego precisa de regra de entrada.
- Dados do usuário permitem configurar a instância automaticamente na criação.
- Dá para trocar o tipo da instância e aumentar o disco depois de criada.
- A proteção contra encerramento evita apagar uma instância por engano.
