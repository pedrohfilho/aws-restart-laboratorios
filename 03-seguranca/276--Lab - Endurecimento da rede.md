# Amazon Inspector: verificação e correção de vulnerabilidades

Neste laboratório usei o Amazon Inspector para verificar vulnerabilidades em funções do AWS Lambda, interpretei as descobertas e corrigi a que foi encontrada. É meu primeiro laboratório de introdução à segurança.

## O que eu queria praticar

Ativar o Amazon Inspector, analisar e interpretar as descobertas de vulnerabilidade e corrigir o problema apontado.

## Cenário

Uma empresa fictícia está começando a criar uma aplicação com AWS Lambda e precisa de uma ferramenta automatizada que verifique tanto pacotes de software vulneráveis quanto o próprio código. O Amazon Inspector atende a isso porque verifica as funções Lambda a cada nova implantação e também verifica instâncias EC2 e repositórios do Amazon ECR da conta.

## O que fiz

1. **Ativei o Amazon Inspector** na conta. A ativação só é necessária na primeira vez e inicia a primeira verificação automaticamente. Por padrão, a verificação vem habilitada para EC2, ECR e Lambda. Atualizei a página até a cobertura de funções Lambda chegar a 100%.
2. **Analisei as descobertas.** Em **Todas as descobertas** apareceram três linhas, uma para cada vulnerabilidade da função Lambda, todas de severidade média. Cada linha mostra o recurso afetado e o título do motivo. Abri a descoberta `CVE-2023-32681 - requests` e consultei:
   - os **Detalhes da vulnerabilidade**, cujo ID leva à página do National Vulnerability Database (NVD), mantido pelo NIST;
   - a seção **Correção**, que indicou que o pacote `requests` estava desatualizado e vulnerável e que a solução era atualizá-lo.
3. **Corrigi a função `get-request`.** No editor de código da função, abri o `requirements.txt` e troquei a linha que fixava a versão (`requests==2.20.0`) por apenas `requests`. Sem número de versão, o pacote mais recente é instalado. Em seguida, usei **Implantar** (Deploy).
4. **Confirmei a correção.** A nova implantação acionou uma nova verificação do Inspector. Em **Todas as descobertas**, mudei o filtro de status de **Ativo** para **Fechado** e a descoberta `CVE-2023-32681 - requests` apareceu na lista de fechadas. Em **Cobertura de recursos > Funções do Lambda**, conferi que a data da última verificação foi atualizada.

## Resultado

Ativei o Inspector, analisei a vulnerabilidade do pacote `requests`, corrigi o `requirements.txt` da função `get-request` e confirmei que a descoberta passou para o status Fechado após a nova verificação.

## O que aprendi

- **O Inspector verifica sozinho.** Depois de ativado, ele verifica EC2, ECR e Lambda continuamente, e uma nova implantação de função dispara uma nova verificação sem eu pedir.
- **Uma descoberta traz o caminho da correção.** Cada vulnerabilidade mostra o recurso afetado, o motivo e a seção de correção, e o ID do CVE leva ao NVD para quem quiser mais detalhes.
- **Fixar a versão de um pacote pode deixá-lo vulnerável.** O `requests==2.20.0` mantinha a função presa a uma versão antiga. Remover a versão fixa instala sempre a mais recente, mas em um projeto real vale testar a atualização antes, porque uma versão nova também pode quebrar a aplicação.
- **Corrigir não basta, é preciso confirmar.** A prova da correção foi a descoberta mudar de Ativo para Fechado depois da nova verificação.
- **Segurança entra no ciclo de desenvolvimento.** Como o Inspector reage a cada implantação, os problemas aparecem enquanto a aplicação ainda está sendo construída, e não só depois que ela está em produção.
