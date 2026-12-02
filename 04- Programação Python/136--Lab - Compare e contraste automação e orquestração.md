# Compare e contraste automação e orquestração

Neste laboratório pesquisei a diferença entre automação e orquestração e classifiquei uma lista de 20 palavras-chave como pertencentes à automação, à orquestração ou a ambas, justificando cada escolha. É uma atividade de pesquisa e discussão, sem ambiente da AWS.

## O que eu queria praticar

Entender que automação e orquestração estão relacionadas, mas atuam em escalas diferentes, e saber explicar em qual das duas cada conceito se encaixa.

## A diferença em uma frase

A **automação** faz uma tarefa específica sozinha, sem intervenção humana. A **orquestração** coordena várias tarefas automatizadas, na ordem certa e com dependências entre elas, para completar um processo maior.

Um exemplo: um script que cria uma instância EC2 é automação. Criar a rede, as sub-redes, o grupo de segurança, a instância e o banco de dados, na sequência correta, com o resultado de uma etapa alimentando a próxima, é orquestração.

## Classificação das palavras-chave

| Palavra-chave | Coluna | Motivo |
|---|---|---|
| Gerenciamento | Orquestração | Gerenciar vários recursos e tarefas de forma coordenada é função da orquestração. |
| Script Python | Automação | Um script normalmente executa uma tarefa específica sozinho. |
| Provisionamento | Ambos | Um script pode provisionar um recurso (automação), e uma ferramenta pode provisionar um ambiente inteiro em ordem (orquestração). |
| Código | Ambos | Tanto a automação quanto a orquestração são descritas em código. |
| Tarefa única | Automação | Automatizar uma tarefa isolada é o caso mais simples de automação. |
| Coordenação de processo | Orquestração | Organizar a ordem e as dependências entre várias etapas é a essência da orquestração. |
| Infraestrutura | Ambos | Dá para automatizar uma ação na infraestrutura e orquestrar a infraestrutura inteira. |
| Linguagem de configuração HCL | Orquestração | É a linguagem do Terraform, que descreve a infraestrutura completa e a ordem de criação dos recursos. |
| Eliminar repetição | Automação | Evitar que uma pessoa repita o mesmo passo é o objetivo básico da automação. |
| Função definida pelo usuário | Automação | Uma função agrupa um passo reutilizável, que é uma tarefa automatizada. |
| Aumentar a confiabilidade | Ambos | Processos automáticos erram menos do que processos manuais, em tarefas isoladas e em fluxos inteiros. |
| Terraform | Orquestração | Cria e coordena vários recursos e suas dependências a partir de uma descrição única. |
| Controle de versões | Ambos | Scripts e arquivos de orquestração são guardados em versionamento para histórico e revisão. |
| Teste de unidade | Automação | Testa um pedaço pequeno do código de forma automática. |
| Reduzir o custo de TI | Ambos | As duas diminuem o trabalho manual e, com isso, o custo. |
| Criação de thread | Automação | É um recurso dentro de um programa para executar uma parte do trabalho, e não a coordenação de um processo entre sistemas. |
| Diminuir atrito entre equipes | Orquestração | Fluxos que ligam etapas de equipes diferentes dependem de coordenação. |
| Aumentar a produtividade | Ambos | Livrar as pessoas de trabalho repetitivo aumenta a produtividade nos dois casos. |
| PyCharm | Automação | É um editor para escrever código, como os scripts de automação. |
| Fluxo de trabalho | Orquestração | Um fluxo de trabalho liga várias tarefas em sequência, o que é coordenação. |

## Comparação

- **Automação (7):** script Python, tarefa única, eliminar repetição, função definida pelo usuário, teste de unidade, criação de thread e PyCharm.
- **Ambos (7):** provisionamento, código, infraestrutura, aumentar a confiabilidade, controle de versões, reduzir o custo de TI e aumentar a produtividade.
- **Orquestração (6):** gerenciamento, coordenação de processo, linguagem de configuração HCL, Terraform, diminuir atrito entre equipes e fluxo de trabalho.

Algumas classificações são discutíveis. O Terraform, por exemplo, também automatiza a criação de recursos. Coloquei na orquestração porque seu ponto forte é coordenar muitos recursos e dependências a partir de uma só descrição.

## Resultado

Pesquisei os dois conceitos, classifiquei as 20 palavras-chave e escrevi o motivo de cada escolha.

## O que aprendi

- **Automação é a tarefa, orquestração é o processo.** A automação executa um passo, e a orquestração organiza vários passos automatizados.
- **Uma depende da outra.** Não dá para orquestrar o que antes não foi automatizado.
- **Os objetivos são parecidos.** Menos trabalho manual, mais confiabilidade e mais produtividade valem para as duas.
- **Ferramentas como o Terraform e o AWS CloudFormation mostram a orquestração na prática.** Elas recebem a descrição da infraestrutura inteira e cuidam da ordem de criação.
