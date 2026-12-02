# Crie a sua VPC e inicie um servidor web

Neste laboratório construí uma rede personalizada na AWS para um cliente: uma VPC com sub-redes públicas e privadas em duas zonas de disponibilidade, um grupo de segurança e uma instância EC2 executando um servidor web dentro dessa VPC.

## O que eu queria praticar

Criar uma VPC e suas sub-redes, configurar um grupo de segurança e iniciar uma instância EC2 dentro da nova rede.

## O que construí

| Recurso | Nome | Configuração |
|---|---|---|
| VPC | Lab VPC | CIDR `10.0.0.0/16`, sem IPv6, tenancy padrão |
| Sub-rede pública 1 | Public Subnet 1 | `10.0.0.0/24`, na zona `us-west-2a` |
| Sub-rede privada 1 | Private Subnet 1 | `10.0.1.0/24`, na zona `us-west-2a` |
| Sub-rede pública 2 | Public Subnet 2 | `10.0.2.0/24`, em uma segunda zona |
| Sub-rede privada 2 | Private Subnet 2 | `10.0.3.0/24`, em uma segunda zona |
| Tabelas de rotas | Public Route Table e Private Route Table | A pública sai pelo gateway de internet, e a privada pelo gateway NAT |
| Gateway de internet | Criado pelo assistente | Anexado à Lab VPC |
| Gateway NAT | Criado pelo assistente | Em 1 zona de disponibilidade |
| Grupo de segurança | Web Security Group | Entrada HTTP liberada para qualquer origem IPv4 |
| Instância EC2 | Web Server 1 | Amazon Linux 2, `t3.micro`, par de chaves `vockey`, em uma sub-rede pública com IP público automático |

## Ordem em que fiz

1. Criei a VPC pelo assistente **VPC e muito mais**, que já criou de uma vez a VPC, as duas primeiras sub-redes, as tabelas de rotas, o gateway de internet e o gateway NAT.
2. Criei a `Public Subnet 2` e a `Private Subnet 2`, escolhendo a Lab VPC na lista de VPCs.
3. Associei cada sub-rede nova à tabela de rotas correspondente: a pública à `Public Route Table` e a privada à `Private Route Table`.
4. Criei o grupo de segurança `Web Security Group`, na Lab VPC, com uma regra de entrada HTTP.
5. Executei a instância `Web Server 1` na Lab VPC, em uma sub-rede pública, com IP público habilitado e o grupo de segurança criado, e colei um script em **Dados do usuário**.
6. Esperei a instância mostrar `2/2 checks passed` e abri o **DNS IPv4 público** dela no navegador.

## O script de dados do usuário

O script em **Dados do usuário** roda automaticamente na primeira vez que a instância inicia. Ele instala o Apache e o PHP, baixa os arquivos da aplicação do laboratório e os descompacta em `/var/www/html`, ativa o Apache para iniciar junto com o sistema (`chkconfig httpd on`) e o inicia (`service httpd start`). Com isso, o servidor web ficou pronto sem eu precisar conectar na instância para instalar nada.

## Resultado

Concluí as cinco tarefas do laboratório. A instância passou nas verificações de status e abri a página do servidor web pelo DNS IPv4 público.

## O que aprendi

- **O que torna uma sub-rede pública é a rota.** A sub-rede pública tem uma rota para o gateway de internet, e a privada não tem. Isso confirma o que vi no laboratório anterior de VPC.
- **O assistente poupa trabalho.** No laboratório anterior criei cada recurso manualmente. Aqui o assistente **VPC e muito mais** criou a VPC, as sub-redes, as tabelas de rotas e os gateways de uma só vez, e eu só ajustei os nomes e os blocos de endereço.
- **O gateway NAT dá saída para a sub-rede privada.** As instâncias na sub-rede privada podem acessar a internet por ele, mas a internet não consegue iniciar uma conexão com elas.
- **Duas zonas de disponibilidade dão alta disponibilidade.** Ter sub-redes em mais de uma zona permite distribuir os recursos, para que a falha de uma zona não derrube tudo.
- **O grupo de segurança define quem entra.** Como só liberei HTTP, a instância aceita acesso ao site, mas não aceita conexão SSH.
- **Os dados do usuário automatizam a configuração.** Colocar a instalação do servidor em um script no lançamento deixa o ambiente reproduzível e evita configurar cada máquina à mão.
- **O IP público é necessário para o acesso pela internet.** A instância precisa de IP público automático, além da rota correta, para abrir pelo navegador.
