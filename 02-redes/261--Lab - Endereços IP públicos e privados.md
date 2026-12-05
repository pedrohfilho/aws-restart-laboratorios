# Laboratório 01 (Redes): Protocolos da Internet, endereços IP públicos e privados

**Objetivo:** investigar o cenário de um cliente, analisar a diferença entre endereço IP público e privado e explicar por que uma instância acessa a internet e a outra não.

**Ambiente:** console da AWS (EC2) e conexão SSH pelo PuTTY, com o usuário `ec2-user`.

## O cenário

Neste laboratório, faço o papel de engenheiro de suporte de nuvem. A cliente tem uma VPC com o CIDR `10.0.0.0/16` e duas instâncias EC2, a instância A e a instância B. As duas estão na mesma sub-rede pública, com a mesma configuração, mas a instância A não acessa a internet e a B acessa. A cliente também pergunta se pode usar um intervalo público, como `12.0.0.0/16`, em uma nova VPC.

## Conceitos

| Termo | O que é |
|---|---|
| VPC | Rede privada virtual da AWS, onde as instâncias ficam |
| CIDR | Notação que define o intervalo de endereços IP de uma rede, como `10.0.0.0/16` |
| IP privado | Endereço que só funciona dentro da VPC e não é alcançável pela internet |
| IP público | Endereço alcançável pela internet, que permite acesso de fora da VPC |
| RFC 1918 | Norma que reserva os intervalos de IP privados: `10.0.0.0/8`, `172.16.0.0/12` e `192.168.0.0/16` |

## O que fiz

1. No console da AWS, abri o EC2 e, em Instâncias, vi as duas instâncias do cenário.
2. Selecionei a instância A e, na aba Networking, anotei os endereços. Ela só tem IP privado, e o campo de IP público está vazio.
3. Fiz o mesmo com a instância B. Ela tem um IP privado e um IP público.
4. Comparei as duas: a mesma VPC, a mesma sub-rede e a mesma zona de disponibilidade. A diferença está só no endereço público.
5. Conectei na instância B pelo PuTTY, usando `ec2-user@` com o IP público e o arquivo `.ppk`, e o terminal abriu normalmente.
6. Na instância A, não tentei a conexão, porque ela só tem IP privado, que não é alcançável de fora da VPC. O laboratório descreve esse resultado.

## O que observei

As duas instâncias têm a mesma configuração e estão na mesma sub-rede, então a configuração das instâncias não é o problema, ao contrário do que a cliente suspeitava. O que separa as duas é o endereço IP público.

O IP privado só funciona dentro da VPC. Por isso, de fora dela, como do meu computador pelo PuTTY, só consegui conectar na instância que tem IP público. Para conectar por SSH, o endereço certo é o público.

O laboratório relaciona as camadas do modelo OSI com a infraestrutura da AWS para ajudar a investigar um problema de baixo para cima. Neste caso, o problema estava no endereçamento, na camada de rede.

## Resposta à cliente

A instância A não acessa a internet porque tem apenas um endereço IP privado, e esses endereços só funcionam dentro da VPC. A instância B tem um IP público e por isso acessa a internet e aceita conexões de fora. A solução é atribuir um endereço IP público à instância A.

Sobre usar um CIDR público, como `12.0.0.0/16`, em uma nova VPC, não recomendo. Esse intervalo pertence à internet pública e pode causar conflitos, com complicações ao receber respostas de outros recursos que não têm relação com a VPC. O correto é usar os intervalos privados da RFC 1918.

## O que aprendi

- IP privado funciona dentro da VPC, e IP público permite o acesso de fora.
- Duas instâncias com a mesma configuração se comportam de forma diferente quando só uma tem endereço público.
- Uma VPC deve usar intervalos de IP privados, e não públicos.
- Investigar um problema de rede começando pela instância e subindo pelas camadas ajuda a achar a causa.