# Laboratório 03 (Redes): Criar sub-redes e alocar endereços IP em uma Amazon VPC

**Objetivo:** criar uma VPC com uma sub-rede pública para atender ao pedido de um cliente, escolhendo os blocos CIDR a partir da quantidade de endereços IP de que ele precisa.

**Ambiente:** console da AWS (VPC), na região us-west-2.

## O cenário

Faço o papel de engenheiro de suporte de nuvem. O cliente, dono de uma startup, é novo na AWS e quer montar uma VPC com cerca de 15.000 endereços IP privados, um gateway de internet e uma sub-rede pública com pelo menos 50 endereços IP. Ele quer um bloco CIDR que comece com 192 e não lembra qual é o intervalo privado.

## Como escolhi os blocos CIDR

| Item | Valor | Por quê |
|---|---|---|
| Intervalo privado com 192 | `192.168.0.0/16` | É o intervalo privado da RFC 1918 que começa com 192 |
| CIDR da VPC | `192.168.0.0/18` | Um `/18` oferece 16.384 endereços, o que cobre os cerca de 15.000 pedidos |
| CIDR da sub-rede pública | `192.168.1.0/26` | Um `/26` oferece 64 endereços, e a AWS reserva 5 em cada sub-rede, então sobram 59, o suficiente para os 50 pedidos |

A sub-rede `192.168.1.0/26` fica dentro do intervalo da VPC `192.168.0.0/18`.

## O que fiz

1. No console da AWS, abri o serviço VPC e escolhi Criar VPC.
2. Em Recursos a serem criados, escolhi "VPC e muito mais".
3. Configurei a VPC:
   - Nome: `First`.
   - CIDR IPv4: `192.168.0.0/18`.
   - Sem bloco CIDR IPv6.
   - Tenancy padrão.
   - Uma zona de disponibilidade, uma sub-rede pública e nenhuma sub-rede privada.
   - CIDR da sub-rede pública em us-west-2a: `192.168.1.0/26`.
4. Escolhi Criar VPC e, depois da mensagem de sucesso, abri a VPC em Visualizar VPC.
5. Nos detalhes, conferi o ID, o estado, o CIDR IPv4 e o mapa de recursos.

## O que observei

O mapa de recursos mostra a VPC com a sua estrutura: uma sub-rede pública, duas tabelas de rotas, uma delas da sub-rede pública, e um gateway de internet. Nenhuma sub-rede privada foi criada, porque o cliente pediu apenas a parte pública. O gateway de internet e a tabela de rotas são os recursos que permitem que uma instância na sub-rede pública acesse a internet, desde que tenha IP público.

O mapa mostrou também um endpoint de gateway para o S3, que é um serviço de armazenamento de objetos. O texto do laboratório é mais antigo e pedia "Nenhum" em Endpoints da VPC, então essa diferença parece ser uma atualização do console desde que o laboratório foi escrito. Não atrapalhou, e consegui concluir tudo normalmente.

Nos detalhes da VPC, o bloqueio de acesso público estava desativado, e não havia firewall de rede associado.

**Por que existem sub-redes públicas e privadas?** A sub-rede pública abriga instâncias que acessam a internet e podem ser acessadas por ela, por meio de um IP público e de um gateway de internet. A sub-rede privada abriga instâncias que não são acessíveis pela internet. Para que elas saiam para a internet, é preciso um gateway NAT.

**Por que a VPC usa endereços IP privados?** Eles não são acessíveis pela internet, o que mantém a privacidade da VPC, dos recursos e da comunicação entre eles.

## Resposta ao cliente

Para a sua VPC, use o bloco `192.168.0.0/18`, que está no intervalo privado `192.168.0.0/16` e oferece 16.384 endereços. Para a sub-rede pública, use `192.168.1.0/26`, com 64 endereços, dos quais 59 ficam utilizáveis, pois a AWS reserva 5. Passo a passo: abra o serviço VPC, escolha Criar VPC e "VPC e muito mais", informe o nome e o CIDR, selecione uma zona de disponibilidade, uma sub-rede pública e nenhuma privada, informe o CIDR da sub-rede e crie a VPC.

## O que aprendi

- O CIDR define quantos endereços uma rede oferece: um `/18` tem 16.384 e um `/26` tem 64.
- A AWS reserva 5 endereços em cada sub-rede, então é preciso contar com isso ao dimensionar.
- O intervalo privado que começa com 192 é o `192.168.0.0/16`, da RFC 1918.
- A opção "VPC e muito mais" cria a VPC, a sub-rede, a tabela de rotas e o gateway de internet de uma vez, e o mapa de recursos mostra como eles se ligam.