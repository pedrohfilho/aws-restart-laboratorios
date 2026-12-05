# AWS re/Start: laboratórios práticos

Este repositório é o registro dos laboratórios do AWS re/Start, um programa que faço além do meu curso técnico. Cada laboratório tem uma nota em Markdown com o que executei, o resultado e o que entendi.

## O que é o AWS re/Start

É um programa de formação em tecnologia e nuvem da AWS, de agosto a dezembro de 2026, que consegui por meio da Epros por ser ex-Jovem Aprendiz. O programa me prepara para a certificação da AWS, uma das mais reconhecidas da área.

## O que o programa cobre

- Fundamentos de TI e do sistema operacional Linux, com scripts em Python e Shell.
- Serviços da AWS de computação, armazenamento e rede, como EC2, S3, IAM, VPC, Lambda, CloudFormation, RDS e Route 53.
- Configuração, monitoramento e suporte aos principais serviços da AWS.
- Comunicação verbal e escrita, para explicar termos técnicos a usuários não técnicos.

## Como o programa funciona

Cada tema começa com o conteúdo e um resumo didático. Depois vem um laboratório ou um *knowledge check*, que são cinco questões sobre o conteúdo e, quando vem depois do laboratório, também sobre o que foi praticado. Os laboratórios acontecem em um ambiente seguro, onde posso praticar o que aprendi sem nenhum custo.

## Por que escolhi este programa

Escolhi o AWS re/Start pela oportunidade, pelo desenvolvimento de conhecimento e pela curiosidade de conhecer a AWS. Tenho vontade de aprender e de me desenvolver na área de tecnologia, e vejo este programa como algo que vai somar muito no meu futuro profissional.

## Como o repositório está organizado

Cada pasta é um módulo do programa, na ordem do curso, e dentro dela há uma nota por laboratório. O número no começo do nome do arquivo é o número do laboratório no curso.

| Pasta | Módulo | Notas |
|---|---|---|
| [00-cloud-foundations](00-cloud-foundations/) | Fundamentos de nuvem: ambiente de sandbox e introdução ao EC2 | completas |
| [01-linux](01-linux/) | Linux em uma instância EC2: terminal, arquivos, permissões, processos, serviços, pacotes, logs e scripts em Bash | completas |
| [02-redes](02-redes/) | Redes: endereços IP, sub-redes, VPC, diagnóstico de rede | completas |
| [03-seguranca](03-seguranca/) | Segurança: endurecimento de rede e de sistemas, criptografia, IAM, firewall e monitoramento | completas |
| [04- Programação Python](04-%20Programa%C3%A7%C3%A3o%20Python/) | Programação em Python e ferramentas de DevOps | completas |
| [05-devops](05-devops/) | Reservada | vazia |
| [06-bases](06-bases/) | Bancos de dados: SQL (tabelas, dados, consultas, funções, agrupamento), Aurora, DynamoDB e RDS | completas |
| [07-operacoes-do-sistema](07-operacoes-do-sistema/) | Operações: AWS CLI | completas |
| [08-ferramentas-e-automacao](08-ferramentas-e-automacao/) | Ferramentas e automação: AWS Systems Manager | completas |
| [09-servidores](09-servidores/) | Servidores: site estático no S3 e instâncias EC2 | completas |
| [10-escala-e-resolucao-de-nomes](10-escala-e-resolucao-de-nomes/) | Escala e DNS: balanceador de carga, Auto Scaling e Route 53 | completas |
| [11-sem-servidor-e-conteineres](11-sem-servidor-e-conteineres/) | Computação sem servidor: AWS Lambda | completas |
| [12-servicos-de-banco-de-dados](12-servicos-de-banco-de-dados/) | Migração de banco para o Amazon RDS | completas |
| [13-servicos-de-rede-aws](13-servicos-de-rede-aws/) | Rede na AWS: VPC, gateways e diagnóstico | completas |
| [14-armazenamento](14-armazenamento/) | Armazenamento: EBS, snapshots e Amazon S3 | completas |
| [15-monitoramento](15-monitoramento/) | Monitoramento: CloudWatch, CloudTrail e AWS Config | completas |
| [16-gerenciando-consumo](16-gerenciando-consumo/) | Controle de recursos e custos: tags e otimização | completas |
| [17-implantacao-automatica](17-implantacao-automatica/) | Implantação automática: AWS CloudFormation | completas |
| [18-ia-feito-a-mao](18-ia-feito-a-mao/) | Inteligência artificial, separada, feita à mão | a fazer |

O módulo de arquitetura da AWS (Well-Architected Framework) tem só conteúdo e *knowledge check*, sem laboratório, por isso não tem pasta.

## O que cada laboratório ensina

Resumo curto de cada laboratório com nota nas pastas novas. A numeração é a do curso. Laboratórios marcados com **(desafio)** não trazem passo a passo: a solução é montada a partir dos objetivos, e a entrega é feita por capturas de tela ou por revisão do instrutor.

### 00 - Fundamentos de nuvem

- **1 - Ambiente de sandbox:** ambiente livre para explorar serviços da AWS, com limites de tipos de instância e de IAM. Conhecimento: conhecer os limites do laboratório e usar a `LabRole`.
- **11 - Introdução ao Amazon EC2:** iniciar um servidor web com proteção contra encerramento, liberar HTTP no grupo de segurança, redimensionar e encerrar a instância. Conhecimento: ciclo de vida da instância e grupos de segurança.

### 01 - Linux

- **225 - Introdução ao Linux:** acesso por SSH e consulta às man pages. Conhecimento: encontrar a documentação no próprio sistema.
- **227 - Linha de comando:** informações do sistema e histórico do Bash. Conhecimento: primeiros comandos de diagnóstico.
- **229 - Usuários e grupos:** criação de usuários, grupos e uso do `sudo`. Conhecimento: permissão por função e registro em log.
- **231 - Editar arquivos:** Vim e nano. Conhecimento: editar pelo terminal.
- **233 - Sistema de arquivos:** criar, copiar, mover e apagar pastas e arquivos.
- **235 - Arquivos:** backup com `tar` e registro do backup.
- **237 - Permissões:** `chown` e `chmod` nos modos simbólico e numérico.
- **239 - Processos:** `ps`, `top` e agendamento com `cron`.
- **241 - Serviços:** `systemctl`, carga na CPU e acompanhamento no CloudWatch.
- **243 - Software:** `yum`, histórico de pacotes e instalação da AWS CLI.
- **245 - Logs:** log de autenticação e `lastlog`.
- **247 - Comandos:** `tee`, `sort`, `cut`, `sed` e pipe.
- **249 - Shell Bash:** alias e variável `PATH`.
- **251 - Scripts:** script de backup com a data no nome.
- **253 - Desafio de scripts (desafio):** criar arquivos numerados em lotes, continuando do maior número.

### 02 - Redes

- **266 - Solucionar problemas de rede:** descobrir o que bloqueia o acesso a um servidor Apache na VPC. Conhecimento: investigar serviço, grupo de segurança, ACL, rota e gateway.

### 03 - Segurança

- **277 - Endurecimento de sistemas:** Patch Manager do Systems Manager para atualizar instâncias Linux e Windows e checar conformidade. Conhecimento: linhas de base e grupos de patches.
- **278 - Proteção de dados com criptografia:** chave no AWS KMS e AWS Encryption CLI para cifrar e decifrar arquivos. Conhecimento: criptografia simétrica e contexto de criptografia.
- **279 - Introdução ao IAM:** política de senha, usuários, grupos e política em linha, testando o acesso de cada usuário. Conhecimento: menor privilégio.
- **280 - Firewall contra malware:** AWS Network Firewall com regras Suricata para bloquear downloads de malware. Conhecimento: regras stateless e stateful.
- **281 - Monitorar uma instância do EC2:** alarme do CloudWatch com SNS ao passar de 60% de CPU, e painel. Conhecimento: monitoramento como defesa.

### 06 - Bases de dados

- **268 - Operações de tabela:** `CREATE`, `SHOW`, `ALTER`, `DROP`. Conhecimento: definição de dados.
- **269 - Inserir, atualizar e excluir:** `INSERT`, `UPDATE`, `DELETE` e importação de arquivo `.sql`. Conhecimento: cuidado com comandos sem `WHERE`.
- **270 - Selecionando dados:** `SELECT`, `COUNT`, `WHERE`, `ORDER BY`, `AND`.
- **271 - Pesquisa condicional:** `BETWEEN`, `LIKE`, `SUM`, `LOWER`.
- **272 - Funções:** agregação, `SUBSTRING_INDEX`, `LENGTH`, `TRIM`, `DISTINCT`.
- **273 - Organização de dados:** `GROUP BY`, `OVER` e `RANK`.
- **274 - Introdução ao Amazon Aurora:** criar um cluster Aurora e consultar a partir de uma instância EC2. Conhecimento: banco relacional gerenciado.
- **275 - Introdução ao Amazon DynamoDB:** criar tabela, itens, `Query` e `Scan`. Conhecimento: NoSQL e chaves.
- **160 - Servidor de banco de dados no RDS:** RDS MySQL Multi-AZ com aplicação web. Conhecimento: grupos de segurança entre servidor e banco.
- **162 (desafio) - Servidor RDS:** criar o RDS, duas tabelas e `INNER JOIN`.

### 07 e 08 - Operações, ferramentas e automação

- **168 - Instalar e configurar a AWS CLI:** instalar a CLI em uma instância Red Hat, configurar e consultar o IAM. Conhecimento: automação por linha de comando.
- **169 - AWS Systems Manager:** Inventory, Run Command, Parameter Store e Session Manager. Conhecimento: administração sem SSH.

### 09 - Servidores

- **170 - Site no S3:** hospedar um site estático com a CLI, criar usuário do IAM e script de atualização.
- **171 - Criando instâncias do EC2:** lançar um bastion host pelo console e um servidor web pela CLI.
- **172 (desafio) - Instância do EC2:** montar VPC, gateway, rota e servidor web do zero.
- **173 - Solucionar problemas na criação de instância:** corrigir um script que lança uma pilha LAMP, usando `nmap` e logs.

### 10 - Escala e resolução de nomes

- **174 - Dimensionar e balancear a carga:** AMI, Application Load Balancer, modelo de execução e Auto Scaling.
- **175 - Auto Scaling (Linux):** o mesmo conceito com a AMI criada pela CLI e teste de carga.
- **176 - Failover do Route 53:** verificação de integridade e roteamento de failover entre duas zonas.

### 11 - Sem servidor

- **177 (desafio) - AWS Lambda:** função em Python que conta palavras de um arquivo no S3 e avisa por e-mail.
- **178 - Trabalhar com o AWS Lambda:** relatório diário de vendas com camada, duas funções, SNS e agendamento.

### 12 - Serviços de banco de dados

- **179 - Migrar para o Amazon RDS:** mover o banco local do site Café para um RDS MariaDB, com `mysqldump` e métricas.

### 13 - Rede na AWS

- **180 - Configurar uma Amazon VPC:** VPC, sub-redes pública e privada, internet gateway, NAT gateway e bastion.
- **181 - Solucionar problemas de uma VPC:** diagnosticar rota, grupo de segurança e ACL de rede e analisar Flow Logs.

### 14 - Armazenamento

- **182 - Trabalhar com o Amazon EBS:** volume, montagem, snapshot e restauração.
- **183 - Gerenciar o armazenamento:** snapshots automáticos com `cron` e sincronização com o S3 versionado.
- **184 (desafio) - Amazon S3:** bucket, objeto público e listagem pela CLI.
- **185 - Trabalhar com o Amazon S3:** compartilhamento seguro de imagens com permissões mínimas e notificações por e-mail.

### 15 - Monitoramento

- **186 - Monitorar a infraestrutura:** agente do CloudWatch, logs, filtro de métrica, alarme, eventos e AWS Config.
- **187 - AWS CloudTrail:** investigar uma invasão com `grep`, CLI e Athena e corrigir as falhas.

### 16 - Gerenciando consumo

- **188 - Recursos com marcação:** tags, consultas JMESPath, parar instâncias por tag e terminar as que não têm tag.
- **189 - Otimizar a utilização:** reduzir a instância, remover o banco local e estimar custos no AWS Pricing Calculator.

### 17 - Implantação automática

- **190 - AWS CloudFormation:** criar, atualizar e excluir uma pilha a partir de um modelo YAML.
- **191 - Solucionar problemas de implantações:** rollback, logs do user data, drift e exclusão que falha.
- **192 (desafio) - CloudFormation:** escrever um modelo com VPC, gateway, grupo de segurança, sub-rede privada e instância.

### 18 - Inteligência artificial (feito à mão)

- **316 - Amazon SageMaker:** treinar um modelo de aprendizado de máquina. Fica separado dos demais.

Novos módulos entram como novas pastas, com a mesma estrutura.

## Como cada nota é escrita

As notas de Linux e redes seguem esta ordem:

1. **Objetivo e ambiente:** o que o laboratório pede e onde foi executado.
2. **Comandos ou serviços:** uma tabela com o que usei e para que serve.
3. **O que fiz:** o passo a passo, com os resultados.
4. **O que observei:** o que o resultado mostrou e, quando o texto do laboratório e o comportamento real não batem, a diferença.
5. **O que aprendi:** o resumo do que levo do laboratório.

Nos demais módulos a ordem é: objetivo e ambiente, serviços e comandos, passo a passo, pontos de atenção e o que aprendi.

## Ferramenta de apoio

Durante as aulas, criei um site para acompanhar o que a turma viu em cada aula, com assuntos, anotações e links: [aws-re-start.vercel.app](https://aws-re-start.vercel.app/).

## Contato

- GitHub: [pedrohfilho](https://github.com/pedrohfilho)
- Portfólio: [my-names-is.netlify.app](https://my-names-is.netlify.app/)
- LinkedIn: [Pedro Henrique](https://www.linkedin.com/in/pedro-henrique-211b70346/)

## Observação sobre segurança

Nenhuma chave, credencial, endereço IP ou arquivo de acesso aos laboratórios é publicado aqui. As credenciais dos laboratórios são temporárias e ficam fora do repositório.