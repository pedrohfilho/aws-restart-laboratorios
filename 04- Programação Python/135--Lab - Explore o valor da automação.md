# Explore o valor da automação

Neste laboratório pesquisei três tipos de automação usados em DevOps (compilação, teste e implantação) e discuti qual é o valor da automação e por que nem tudo deve ser automatizado. É uma atividade de pesquisa e apresentação, sem ambiente da AWS.

## O que eu queria praticar

Entender o que cada tipo de automação faz, quais ferramentas existem, quais benefícios traz e quais desafios aparecem na implementação.

## Automação de compilação

É compilar o código automaticamente depois de cada alteração.

- **Ferramentas:** Maven, Gradle e Ant (projetos Java), Make, MSBuild e Bazel como ferramentas de compilação, e Jenkins, GitHub Actions, GitLab CI/CD e AWS CodeBuild para executar a compilação de forma automática.
- **Benefícios:** a compilação é igual todas as vezes, erros de integração aparecem logo depois da alteração, há menos trabalho manual e o resultado pode ser reproduzido por qualquer pessoa da equipe.
- **Desafios:** o esforço inicial de configuração, o tempo de compilação que cresce com o projeto, o controle de dependências, as diferenças entre o ambiente do desenvolvedor e o do servidor ("na minha máquina funciona") e a manutenção dos scripts.

## Automação de teste

É rodar testes automaticamente para garantir que o software continua funcionando depois das alterações.

- **Ferramentas:** JUnit e pytest para testes de unidade, Selenium, Cypress e Playwright para testes de interface, Postman para APIs, JMeter para carga e Appium para aplicativos móveis.
- **Benefícios:** resposta rápida a cada alteração, testes repetíveis, detecção de regressões (algo que funcionava e quebrou), maior cobertura e menos tempo gasto em testes manuais repetitivos.
- **Desafios:** escrever e manter os testes dá trabalho, testes instáveis que falham sem motivo, falsa sensação de segurança quando os testes são fracos, suítes lentas e a necessidade de dados e ambientes de teste confiáveis. Também não substitui o teste feito por uma pessoa em situações como usabilidade.

## Automação de implantação

É levar o código para um formato utilizável, em um ambiente de teste ou de produção, sem passos manuais.

- **Ferramentas:** AWS CodeDeploy e AWS CodePipeline, Jenkins, GitHub Actions, Ansible, Terraform e AWS CloudFormation para a infraestrutura, e Kubernetes com Helm para contêineres.
- **Benefícios:** implantações rápidas e repetíveis, menos erro humano, ambientes consistentes, possibilidade de voltar à versão anterior com facilidade e entregas mais frequentes.
- **Desafios:** a complexidade da configuração, o cuidado com credenciais e permissões, as diferenças entre ambientes, a necessidade de um plano de retorno quando algo falha, as alterações em banco de dados e o risco de um erro chegar rápido à produção.

## Análise do laboratório

**Qual é o valor da automação?** Ela deixa o processo mais rápido, mais consistente e menos sujeito a erro humano. Com isso, as pessoas gastam menos tempo em tarefas repetitivas e mais tempo em decisões e em melhorias do produto. Também facilita entregar com frequência, ajuda a manter a qualidade e registra o que aconteceu em cada etapa.

**Por que não automatizar todos os processos no DevOps?** Automatizar custa tempo para criar e manter, e nem sempre compensa, como em tarefas raras ou que acontecem uma única vez. Automatizar um processo que ainda não foi bem entendido só faz o erro acontecer mais rápido. Algumas etapas pedem julgamento humano, como aprovações, revisão de segurança, decisões em produção e testes exploratórios. Um erro em uma automação também se espalha rápido, e quanto mais automação, maior a dependência de quem sabe mantê-la.

## Resultado

Pesquisei os três tópicos de automação, respondi às perguntas sobre ferramentas, benefícios e desafios de cada um e respondi às duas perguntas da análise do laboratório.

## O que aprendi

- **Compilar, testar e implantar são etapas de um mesmo caminho.** Cada uma pode ser automatizada, e juntas formam o que as ferramentas de CI/CD fazem.
- **Todo benefício vem com um custo.** A automação economiza tempo depois, mas pede tempo para ser criada e mantida.
- **Testes ruins automatizados dão uma segurança falsa.** A qualidade dos testes importa tanto quanto a quantidade.
- **Automatizar bem é escolher o que automatizar.** O critério é a frequência da tarefa, o risco de erro manual e se o processo já está bem entendido.
