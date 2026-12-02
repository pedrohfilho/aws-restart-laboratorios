# Avaliar uma ferramenta de DevOps

Neste laboratório pesquisei uma ferramenta de DevOps, o Jenkins, e respondi o que ela faz, por que é uma necessidade importante e quais são seus casos de uso. É uma atividade de pesquisa e apresentação, sem ambiente da AWS.

## O que eu queria praticar

Pesquisar uma ferramenta de DevOps e identificar casos de uso para ela, em vez de apenas memorizar o nome.

## Ferramenta escolhida

**Jenkins**, da categoria de ferramentas de compilação e teste, que também aparece na lista de ferramentas específicas do laboratório.

## O que a ferramenta faz

O Jenkins é um servidor de automação de código aberto. Ele executa, de forma automática, as etapas que levam o código do desenvolvedor até um ambiente em funcionamento: compila o código, roda os testes e, se tudo passar, entrega o resultado. Esse processo se chama integração e entrega contínuas (CI/CD).

Alguns pontos do funcionamento:

- **Pipeline como código:** as etapas são descritas em um arquivo de texto (o `Jenkinsfile`), que fica junto com o código do projeto e pode ser versionado.
- **Gatilhos:** uma execução pode começar a cada alteração no repositório, em horários programados ou manualmente.
- **Plugins:** a ferramenta se conecta a repositórios de código, servidores de teste e serviços de nuvem por meio de plugins, incluindo a AWS.
- **Agentes:** o trabalho pode ser distribuído entre várias máquinas, para executar muitas tarefas ao mesmo tempo.

## Por que isso é uma necessidade importante

- **Menos erro manual.** Compilar, testar e publicar à mão repete passos que mudam de uma pessoa para outra. Automatizar deixa o processo igual todas as vezes.
- **Problemas aparecem cedo.** Os testes rodam a cada alteração, então um erro é encontrado minutos depois de ser criado, e não só perto da entrega.
- **Entregas mais frequentes e seguras.** Quanto mais automático o processo, mais fácil é publicar mudanças pequenas e voltar atrás se algo der errado.
- **Tempo da equipe.** As pessoas deixam de gastar tempo com tarefas repetitivas e passam a trabalhar no que agrega ao produto.
- **Registro do que aconteceu.** Cada execução guarda o resultado e o histórico, o que ajuda a entender quando e por que algo quebrou.

## Casos de uso

1. **Compilar e testar a cada alteração.** Quando alguém envia código ao repositório, o Jenkins compila o projeto e roda os testes automaticamente, e avisa a equipe se algo falhar.
2. **Entregar para um ambiente.** Depois de os testes passarem, o Jenkins publica a aplicação em um ambiente de teste ou de produção. Na AWS, isso pode ser feito junto com um serviço como o AWS CodeDeploy.
3. **Tarefas agendadas.** Rodar rotinas em horários fixos, como backups, limpezas ou testes completos durante a madrugada.
4. **Verificações de qualidade e segurança.** Incluir no pipeline a análise do código e de dependências vulneráveis, parecido com o que vi no laboratório do Amazon Inspector.
5. **Vários ambientes e versões.** Executar o mesmo teste em diferentes sistemas ou versões de linguagem em paralelo.

## Resultado

Pesquisei o Jenkins e respondi às três perguntas do laboratório (o que faz, por que é importante e casos de uso), em formato curto para uma apresentação de 2 a 3 minutos.

## O que aprendi

- **DevOps é, em grande parte, automação do caminho do código até a produção.** O Jenkins é um exemplo direto disso.
- **Testar cedo custa menos.** Um erro achado na hora da alteração é muito mais barato de corrigir do que um achado depois da entrega.
- **Ferramentas de monitoramento e de compilação e teste se complementam.** Uma entrega o código com qualidade, e a outra acompanha o sistema depois que ele está no ar.
- **O valor está no processo.** A ferramenta ajuda, mas o ganho vem de definir bem as etapas e deixá-las repetíveis.
