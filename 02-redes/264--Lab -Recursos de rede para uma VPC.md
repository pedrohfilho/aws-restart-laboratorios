# Criar recursos de redes em uma Amazon VPC

Neste laboratório montei uma rede do zero na AWS: criei uma VPC, uma sub-rede pública, a saída para a internet e as regras de acesso, e provei que tudo funcionava executando uma instância EC2 que alcança a internet.

## O que eu queria provar

Uma instância dentro de uma sub-rede pública da minha própria VPC consegue enviar tráfego para a internet. O teste final foi um `ping` para o DNS público do Google (`8.8.8.8`).

## Como montei a rede

| Recurso | Nome | Configuração |
|---|---|---|
| VPC | Test VPC | Somente VPC, CIDR `192.168.0.0/18` |
| Sub-rede | Public subnet | CIDR `192.168.1.0/26`, dentro da Test VPC |
| Tabela de rotas | Public route table | Rota local mais `0.0.0.0/0` apontando para o gateway de internet |
| Gateway de internet | IGW test VPC | Anexado à Test VPC |
| ACL de rede | Public Subnet NACL | Regra 100 permitindo todo o tráfego, na entrada e na saída |
| Grupo de segurança | public security group | Entrada liberada para SSH, HTTP e HTTPS |
| Instância EC2 | Amazon Linux 2023, t3.micro | Na Public subnet, com IP público automático |

## Ordem em que fiz

1. Criei a VPC com o bloco `192.168.0.0/18`.
2. Criei a sub-rede `192.168.1.0/26`, confirmando que o campo da VPC estava na Test VPC.
3. Criei a tabela de rotas da VPC.
4. Criei o gateway de internet e o anexei à VPC.
5. Adicionei na tabela de rotas a rota `0.0.0.0/0` apontando para o gateway.
6. Associei a sub-rede à tabela de rotas.
7. Criei a ACL de rede, adicionei a regra 100 nas duas direções e a associei à sub-rede.
8. Criei o grupo de segurança com SSH, HTTP e HTTPS.
9. Executei a instância na Public subnet, com IP público habilitado e o grupo de segurança criado.
10. Conectei pelo PuTTY e executei o teste.

## Resultado

```
$ ping -c 4 8.8.8.8
PING 8.8.8.8 (8.8.8.8) 56(84) bytes of data.
64 bytes from 8.8.8.8: icmp_seq=1 ttl=114 time=6.04 ms
64 bytes from 8.8.8.8: icmp_seq=2 ttl=114 time=5.87 ms
64 bytes from 8.8.8.8: icmp_seq=3 ttl=116 time=6.12 ms
64 bytes from 8.8.8.8: icmp_seq=4 ttl=116 time=6.04 ms

--- 8.8.8.8 ping statistics ---
4 packets transmitted, 4 received, 0% packet loss, time 3005ms
```

Os quatro pacotes voltaram, sem perda, o que confirma que a rota, o gateway, a ACL e o grupo de segurança estavam funcionando juntos.

## O que aprendi

- **Uma sub-rede é pública por causa da tabela de rotas, não pelo nome.** Chamar a sub-rede de "Public" não muda nada. O que a torna pública é estar associada a uma tabela com a rota `0.0.0.0/0` para um gateway de internet.
- **Criar o gateway e anexá-lo são duas etapas.** O gateway nasce como `Detached`. Sem anexá-lo à VPC, ele nem aparece como alvo na hora de criar a rota.
- **Faltando uma das peças, o ping não funciona.** Dependem uns dos outros: a rota, o gateway anexado, a associação da sub-rede, o IP público da instância, o grupo de segurança e a ACL. Por isso, quando algo falha, a forma de investigar é conferir essa lista em ordem.
- **O CIDR da sub-rede precisa estar dentro do CIDR da VPC.** A VPC é `192.168.0.0/18` e a sub-rede é `192.168.1.0/26`, um pedaço menor dentro dela. A AWS reserva 5 endereços em cada sub-rede.
- **Grupo de segurança e ACL têm papéis diferentes.** O grupo de segurança protege a instância e guarda o estado das conexões. A ACL filtra a sub-rede inteira e não guarda estado, por isso precisa de regras de entrada e de saída.
- **O IP público é obrigatório para sair para a internet.** Mesmo com a rota correta, uma instância sem IP público não alcança a internet.

## Dificuldade no console

Foi o laboratório de redes em que mais tive que parar para entender, mais até do que os de Linux. Os motivos foram estes:

- **A criação da sub-rede falhou na primeira tentativa.** Pesquisei a documentação atual e refiz o laboratório na ordem em que cada recurso depende do anterior. Na tela da sub-rede, o campo do CIDR precisa ser preenchido à mão e a VPC selecionada precisa ser a Test VPC, e não a VPC padrão.
- **O texto do laboratório está desatualizado em relação ao console atual da AWS**, que está em português e com outros nomes de campos.
- **O texto e as imagens nem sempre diziam a mesma coisa.** O laboratório tinha mais imagem do que texto, e às vezes o resumo escrito dizia uma coisa e a imagem mostrava outra. Tive que comparar os dois a cada passo.
- **Tive dúvida em alguns pontos de marcar opções**, como a associação da sub-rede e as caixas de seleção. Resolvi conferindo a tela com a documentação.

Mesmo assim consegui acompanhar e terminar sem grandes problemas, com o resultado esperado no final.