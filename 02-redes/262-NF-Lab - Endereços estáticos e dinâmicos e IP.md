# Laboratório 02 (Redes): Protocolos de internet, endereços dinâmicos e estáticos

**Objetivo:** analisar a diferença entre endereços IP dinâmicos e estáticos em instâncias EC2 e resolver o problema de um cliente com um IP público que muda, usando um Elastic IP.

**Ambiente:** console da AWS (EC2), na região us-west-2.

## O cenário

Faço o papel de engenheiro de suporte de nuvem. O cliente, Bob, tem uma instância EC2 em uma VPC com sub-rede pública. Toda vez que ele para e inicia a instância, o IP muda, e isso quebra os recursos que dependem dele. Ele precisa de um endereço IP estático e não pode deixar a instância ligada o tempo todo, porque o custo é alto.

## Conceitos

| Termo | O que é |
|---|---|
| IP dinâmico | Endereço atribuído automaticamente, que pode mudar quando a instância é parada e iniciada |
| IP estático | Endereço fixo, que permanece o mesmo mesmo depois de parar e iniciar |
| IP privado | Endereço dentro da VPC, que acompanha a instância |
| Elastic IP (EIP) | Endereço IP público fixo, que pode ser associado a uma instância EC2 |

## O que fiz

1. No console da AWS, abri o EC2 e iniciei uma instância nova, com estas configurações:
   - Nome: `test instance`.
   - AMI: Amazon Linux 2023.
   - Tipo: `t2.micro` ou, se não estiver disponível, `t3.micro`.
   - Par de chaves: `vockey`.
   - Rede: a VPC do laboratório, a sub-rede pública 1, com atribuição automática de IP público ativada e o grupo de segurança `Linux Instance SG`.
2. Esperei a instância chegar a `2/2 checks passed` e, na aba Networking, anotei o IP público e o IP privado.
3. Parei a instância pelo menu Instance state e, depois, iniciei de novo. Anotei os endereços outra vez.
4. Comparei os valores. O IP privado permaneceu igual, e o IP público mudou. Assim reproduzi o problema do cliente.
5. Em Elastic IPs, usei o endereço que já estava alocado, sem criar outro.
6. Associei o Elastic IP à `test instance`, em Actions e Associate Elastic IP address.
7. Conferi na aba Networking que o endereço público agora era o do Elastic IP.
8. Parei e iniciei a instância mais uma vez. Dessa vez, o IP público continuou o mesmo.

## O que observei

O IP privado ficou igual em todas as paradas e inícios, e o IP público mudou a cada vez. Isso mostra que o IP público atribuído automaticamente é dinâmico: ele é tirado de um conjunto de endereços da AWS, e não pertence à instância.

O Elastic IP resolve o problema porque é um endereço público que fica reservado na conta e é associado à instância. Depois de associá-lo, o IP público ficou fixo, mesmo parando e iniciando a instância, e o problema do Bob foi resolvido.

Quando fui criar o Elastic IP, já havia um alocado na conta. Fiquei em dúvida e usei esse, em vez de criar outro. Vale lembrar que um Elastic IP alocado e sem uso pode gerar custo, então é bom não deixar endereços sobrando.

Algumas perguntas do laboratório parecem pensadas para aulas presenciais, com atividade em dupla.

## Resposta ao cliente

O IP da sua instância muda porque ele é público e dinâmico: a AWS atribui um endereço do conjunto dela cada vez que a instância é iniciada. O IP privado não muda. Para ter um endereço público fixo, recomendo alocar um Elastic IP e associá-lo à instância. Testei parando e iniciando a instância, e o IP permaneceu o mesmo.

## O que aprendi

- O IP público padrão de uma instância é dinâmico, e o IP privado se mantém.
- O Elastic IP é a solução da AWS para ter um endereço público estático.
- Reproduzir o problema antes de resolver confirma a causa, e testar depois confirma a solução.
- Um Elastic IP sem uso gera custo e deve ser liberado.