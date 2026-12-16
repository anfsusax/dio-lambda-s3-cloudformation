# Anotações: AWS Lambda e Amazon S3

Complete este documento após assistir às aulas e realizar as etapas que forem
possíveis na sua conta. Diferencie o que foi explicado nas aulas do que você
executou. Nunca registre credenciais, tokens, senhas, IDs de conta ou ARNs
privados.

## Registro da prática

- **Data:**
- **Aulas assistidas:**
- **Conta elegível para S3 Object Lambda?** (sim / não / não verificado)
- **Região:**
- **Template e versão do exemplo AWS utilizados:**
- **Validação do template:** (comando ou etapa no Console e resultado)
- **Implantação da stack:** (realizada / não realizada; motivo e resultado)
- **Teste realizado:** (operação, sem dados sensíveis, e resultado)
- **Limpeza dos recursos:** (realizada / não realizada; motivo e resultado)

> A AWS restringiu a disponibilidade do S3 Object Lambda a clientes existentes
> que já utilizavam o serviço e a parceiros APN selecionados a partir de 7 de
> novembro de 2025. Se você não tinha acesso, registre isso como limitação; não
> afirme que implantou a stack.

## Conceitos principais

- **Amazon S3:** serviço de armazenamento de objetos. Os objetos ficam em
  buckets e são acessados por operações como `GetObject`.
- **AWS Lambda:** serviço de computação que executa código em resposta a uma
  invocação, sem que seja necessário administrar servidores.
- **S3 Object Lambda:** permite invocar uma função Lambda para processar
  determinadas solicitações de objetos feitas por um ponto de acesso.
- **Ponto de acesso de suporte:** ponto de acesso S3 padrão usado pelo Object
  Lambda para acessar os dados de origem.
- **Transformação sob demanda:** a função pode modificar a resposta enviada ao
  solicitante. O objeto de origem no bucket não precisa ser substituído.
- **AWS CloudFormation:** serviço de Infraestrutura como Código (IaC) que
  provisiona recursos a partir de um template.
- **Stack:** conjunto de recursos que o CloudFormation cria e gerencia como uma
  unidade.
- **Parâmetros do template:** valores informados durante a implantação, como
  nomes de pontos de acesso e a localização/versão do pacote Lambda.
- **IAM:** controla permissões. O exemplo cria uma role de execução para a
  função Lambda; permissões concedidas devem ser revisadas antes da implantação.
- **Versionamento do pacote:** o exemplo requer um bucket versionado para
  armazenar o artefato de implantação da função, permitindo identificar a
  versão do pacote utilizada.

## Fluxo que observei

Descreva com suas palavras o caminho da solicitação:

1. **Quem inicia a solicitação?**
2. **Qual ponto de acesso recebe a solicitação?**
3. **Em que momento o Lambda é invocado?**
4. **Como a função obtém o objeto original?**
5. **Que resposta o exemplo padrão devolve?**
6. **A transformação alterou o objeto armazenado? Como você verificou?**

## Resultados e aprendizados pessoais

- **O que entendi melhor depois da prática?**
- **Qual etapa foi mais importante ou interessante?**
- **Que erro ou dificuldade encontrei?**
- **Como investiguei ou resolvi?**
- **O que faria diferente numa próxima tentativa?**
- **Que evidência não sensível posso anexar?**

## Cuidados e custos

- Confirme a elegibilidade da conta para o S3 Object Lambda antes de preparar
  uma implantação.
- Verifique a região, os nomes dos recursos, as permissões IAM e os parâmetros
  exigidos pelo template oficial.
- Não habilite monitoramento opcional sem verificar custos do CloudWatch.
- Confira quais recursos são gerenciados pela stack e quais foram criados
  manualmente antes da limpeza.
- Faça backup do que precisa preservar; a exclusão de objetos pode ser
  irreversível.
- Não publique arquivos de credenciais, dados de clientes nem identificadores
  privados em repositórios ou capturas de tela.

## Próximos passos

- Ler o código do exemplo oficial e localizar o ponto de extensão da
  transformação.
- Comparar o comportamento do objeto original com a resposta processada.
- Estudar alternativas atuais da AWS caso não haja acesso ao S3 Object Lambda,
  como invocação direta de Lambda ou processamento na aplicação cliente.
- Revisar a documentação oficial antes de repetir a implantação, pois templates
  e runtimes podem mudar.
