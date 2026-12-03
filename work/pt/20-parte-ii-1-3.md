<!-- p.50 -->

## Parte II — Especificação de requisitos para sistemas informatizados de gestão arquivística de documentos (SIGAD)

Dentre os requisitos apresentados a seguir, são considerados imprescindíveis para um SIGAD os que constam dos seguintes capítulos:

1. Organização dos documentos arquivísticos

2. Captura

3. Avaliação: temporalidade e destinação

7. Segurança

8. Preservação

No caso do SIGAD apoiar a produção de documentos dentro do sistema, também são considerados imprescindíveis os que constam dos seguintes capítulos:

5. Elaboração de documentos

6. Tramitação e fluxo de trabalho

### Requisitos funcionais

### 1 Organização dos documentos arquivísticos

A organização dos documentos arquivísticos é feita com base num plano ou código de classificação. Tal instrumento constitui-se no núcleo central de qualquer SIGAD. Por meio dele, são estabelecidas a hierarquia e a relação orgânica dos documentos, devidamente demonstradas na forma como eles são organizados em unidades de arquivamento.[^35]

Os documentos produzidos ou recebidos no decorrer das atividades do órgão ou entidade são acumulados em unidades de arquivamento e organizados, de forma hierárquica, em classes, de acordo com um plano de classificação. Daqui em diante deve-se entender classe como um termo genérico que inclui os demais níveis do plano de classificação, isto é, subclasse, grupo e subgrupo.

Como não há, necessariamente, o agrupamento físico dos documentos digitais, eles são reunidos em unidades lógicas de arquivamento por meio de metadados, como, por exemplo, número identificador, título e código.

As atividades de gestão de documentos, como controle de temporalidade e destinação, são feitas com base nas unidades de arquivamento. Dessa forma, no momento do arquivamento, os documentos devem ser inseridos em uma unidade de arquivamento, que está subordinada, hierarquicamente, ao plano de classificação. O diagrama a seguir exemplifica esta organização hierárquica dos documentos.

<!-- p.51 -->

**Diagrama de organização dos documentos**

```mermaid
flowchart TD
  C1["CLASSE"] --- S1["SUBCLASSE"]
  S1 --- U1["UNIDADE DE<br/>ARQUIVAMENTO"]
  U1 --- I1["ITEM DOCUMENTAL"]
  C2["CLASSE"] --- S2["SUBCLASSE"]
  S2 --- G2["GRUPO"]
  G2 --- U2["UNIDADE DE<br/>ARQUIVAMENTO"]
  U2 --- I2["ITEM DOCUMENTAL"]
  C3["CLASSE"] --- S3["SUBCLASSE"]
  C4["CLASSE"] --- S4["SUBCLASSE"]
  S4 --- G4["GRUPO"]
  G4 --- SG4["SUBGRUPO"]
  SG4 --- U4["UNIDADE DE<br/>ARQUIVAMENTO"]
  U4 --- I4["ITEM DOCUMENTAL"]
```

#### 1.1 Configuração e administração do plano de classificação no SIGAD

Os requisitos desta seção referem-se às funcionalidades do SIGAD para apoiar a configuração do plano de classificação no SIGAD, ou seja, como criar e manter um plano de classificação em um SIGAD.

{req:1.1.1|O} Um SIGAD tem que incluir e ser compatível com o plano de classificação do órgão ou entidade, com as seguintes informações:[^36]
- identificador da classe;
- nome da classe;
- código da classe;
- subordinação da classe;
- indicação de permissão de uso;
- indicação de classe ativa/inativa.
*O plano de classificação dos integrantes do SINAR deve estar de acordo com a legislação e ser aprovado pela instituição arquivística na esfera de competência específica.*

{req:1.1.2|O} Um SIGAD tem que garantir a criação de classes, subclasses, grupos e subgrupos nos níveis do plano de classificação de acordo com o método de codificação adotado.

{req:1.1.3|O} Um SIGAD tem que permitir a usuários autorizados acrescentar novas classes sempre que necessário.

{req:1.1.4|O} Um SIGAD tem que registrar a data de abertura de uma nova classe no respectivo metadado.

<!-- p.52 -->

{req:1.1.5|O} Um SIGAD tem que registrar a mudança de nome, identificador e código de uma classe já existente no respectivo metadado.

{req:1.1.6|O} Um SIGAD tem que permitir o deslocamento de uma classe inteira, incluídas as subclasses, grupo, subgrupos e documentos nela classificados, para outro ponto do plano de classificação, bem como o desmembramento ou fusão de classes. Nesse caso, é necessário fazer o registro do deslocamento nos metadados do plano de classificação.

{req:1.1.7|O} Um SIGAD tem que permitir que apenas usuários autorizados tornem inativa uma classe em que não sejam mais classificados documentos.

{req:1.1.8|O} Um SIGAD tem que permitir que um usuário autorizado apague uma classe inativa.

{req:1.1.9|O} Um SIGAD tem que impedir a eliminação de uma classe que tenha documentos nela classificados. Essa eliminação pode ocorrer a partir do momento em que todos os documentos ali classificados tenham sido recolhidos ou eliminados ou que esses documentos tenham sido reclassificados.

{req:1.1.10|O} Um SIGAD tem que permitir a associação de metadados às classes, conforme estabelecido no padrão de metadados, e deve restringir a inclusão e alteração desses mesmos metadados somente a usuários autorizados.

{req:1.1.11|O} Um SIGAD tem que disponibilizar pelo menos dois mecanismos de atribuição de identificadores a classes do plano de classificação, prevendo a possibilidade de se utilizarem ambos, separadamente ou em conjunto, na mesma aplicação:
- atribuição de um código numérico ou alfanumérico;
- atribuição de um termo que identifique cada classe.

{req:1.1.12|AD} É altamente desejável que um SIGAD preveja um atributo associado às classes para registrar a permissão de uso daquela classe para classificar um documento. \
*Em algumas classes, não é permitido incluir documentos. Nesse caso, os documentos devem ser classificados apenas nos níveis subordinados.* \
*Por exemplo, no Código de classificação e Tabela de temporalidade e destinação de documentos relativos às atividades-meio do Poder Executivo federal:* \
*Não é permitido classificar documentos no grupo 021 (ADMINISTRAÇÃO GERAL:PESSOAL:RECRUTAMENTO E SELEÇÃO). Os documentos de recrutamento e seleção devem ser classificados nos subgrupos 021.1 (ADMINISTRAÇÃO GERAL:PESSOAL: RECRUTAMENTO E SELEÇÃO: CANDIDATOS A CARGO E EMPREGO PÚBLICOS) e 021.2 (ADMINISTRAÇÃO GERAL:PESSOAL: RECRUTAMENTO E SELEÇÃO:EXAMES DE SELEÇÃO).*

{req:1.1.13|O} Um SIGAD tem que utilizar o termo completo para identificar uma classe. \
*Entende-se por termo completo toda a hierarquia referente àquela classe. Por exemplo:* \
*MATERIAL: AQUISIÇÃO: MATERIAL PERMANENTE: COMPRA* \
*MATERIAL: AQUISIÇÃO: MATERIAL DE CONSUMO: COMPRA*

{req:1.1.14|O} Um SIGAD tem que assegurar que os termos completos, que identificam cada classe, sejam únicos no plano de classificação.

{req:1.1.15|F} Um SIGAD pode prever pesquisa e navegação na estrutura do plano de classificação por meio de uma interface gráfica.

{req:1.1.16|AD} É altamente desejável que um SIGAD seja capaz de importar e exportar, total ou parcialmente, um plano de classificação. \
Ver capítulo 13 – Interoperabilidade

<!-- p.53 -->

{req:1.1.17|O} Um SIGAD tem que prover funcionalidades para elaboração de relatórios de apoio à gestão do plano de classificação, incluindo a capacidade de:
- gerar relatório completo do plano de classificação;
- gerar relatório parcial do plano de classificação a partir de um ponto determinado na hierarquia;
- gerar relatório dos documentos ou dossiês/processos classificados em uma ou mais classes do plano de classificação;
- gerar relatório de documentos classificados por unidade administrativa.

{req:1.1.18|AD} É altamente desejável que um SIGAD possibilite a consulta ao plano de classificação a partir de qualquer atributo ou combinação de atributos, e emita relatório com os resultados obtidos.

#### 1.2 Configuração da tabela de temporalidade e destinação de documentos

Estes requisitos referem-se à criação e manutenção de tabelas de temporalidade em um SIGAD.

{req:1.2.1|O} Um SIGAD tem que prover funcionalidades para definição e manutenção de tabela de temporalidade e destinação de documentos, associada ao plano de classificação do órgão ou entidade.

{req:1.2.2|O} Um SIGAD tem que manter tabela de temporalidade e destinação de documentos com as seguintes informações:
- identificador da classe;
- prazo de guarda na idade corrente;
- evento que determina o início de contagem do prazo de retenção na idade corrente;
- prazo de guarda na idade intermediária;
- evento que determina o início de contagem do prazo de retenção na idade intermediária;
- destinação final;
- sigilo associado à classe;
- observações.
*A tabela de temporalidade e destinação de documentos dos integrantes do SINAR deve estar de acordo com a legislação e ser aprovada pela instituição arquivística na específica esfera de competência.*

{req:1.2.3|O} Um SIGAD tem que prever, pelo menos, as seguintes situações para destinação:
- apresentação dos documentos para reavaliação em data futura;
- eliminação;
- exportação para transferência;
- exportação para recolhimento (guarda permanente).

<!-- p.54 -->

{req:1.2.4|O} Um SIGAD tem que prever a iniciação automática da contagem dos prazos de guarda referenciados na tabela de temporalidade e destinação de documentos, pelo menos, a partir dos seguintes eventos:
- abertura de dossiê/processo;
- arquivamento de dossiê/processo;
- desarquivamento de dossiê/processo;
- inclusão de documento sigiloso em um dossiê/processo, se aplicável.
*Acontecimentos específicos, descritos na tabela de temporalidade e destinação como, por exemplo, “cinco anos a contar da data de aprovação das contas”, quando não puderem ser detectados automaticamente pelo sistema, deverão ser informados ao SIGAD por usuário autorizado.*

{req:1.2.5|O} Um SIGAD tem que prever que a definição dos prazos de guarda seja expressa por:
- um número inteiro de meses ou
- um número inteiro de anos.

{req:1.2.6|O} Um SIGAD tem que limitar a definição e a manutenção (alteração, inclusão e exclusão) da tabela de temporalidade e destinação de documentos a usuários autorizados.

{req:1.2.7|O} Um SIGAD tem que permitir que um usuário autorizado altere o prazo ou destinação prevista em um item da tabela de temporalidade e destinação de documentos e garantir que a alteração tenha efeito em todos os documentos ou dossiês/processos associados àquele item. \
*As alterações na tabela de temporalidade e destinação só poderão ser feitas como resultado de um processo de reavaliação realizado pela comissão de avaliação do órgão ou entidade em virtude de mudança do contexto administrativo, jurídico ou cultural.* \
*Os integrantes do SINAR deverão ainda ter suas tabelas aprovadas pela instituição arquivística na específica esfera de competência.*

{req:1.2.8|AD} É altamente desejável que um SIGAD seja capaz de manter o histórico das alterações realizadas na tabela de temporalidade e destinação de documentos.

{req:1.2.9|AD} É altamente desejável que um SIGAD seja capaz de importar e exportar total ou parcialmente uma tabela de temporalidade e destinação de documento. \
Ver capítulo 13 – Interoperabilidade

{req:1.2.10|O} Um SIGAD tem que prover funcionalidades para elaboração de relatórios que apoiem a gestão da tabela de temporalidade e destinação, incluindo a capacidade de:
- gerar relatório completo da tabela de temporalidade e destinação de documentos;
- gerar relatório parcial da tabela de temporalidade e destinação de documentos a partir de um ponto determinado na hierarquia do plano de classificação;
- gerar relatório dos documentos ou dossiês/processos aos quais foi atribuído um determinado prazo de guarda.

<!-- p.55 -->

#### 1.3 Classificação e metadados das unidades de arquivamento

Os requisitos desta seção referem-se à formação, classificação e reclassificação das unidades de arquivamento (dossiês/processos) e à associação de metadados.

{req:1.3.1|O} Um SIGAD tem que permitir a classificação das unidades de arquivamento somente nas classes autorizadas. \
Ver requisito 1.1.12

{req:1.3.2|O} Um SIGAD tem que permitir a classificação de um número ilimitado de unidades de arquivamento dentro de uma classe.

{req:1.3.3|O} Um SIGAD tem que utilizar o termo completo da classe para identificar uma unidade de arquivamento, tal como especificado no requisito 1.1.13.

{req:1.3.4|O} Um SIGAD tem que permitir a associação de metadados às unidades de arquivamento e deve restringir a inclusão e alteração desses metadados a usuários autorizados. \
*A alteração de metadado só deve ser realizada para correção de erro.*

{req:1.3.5|O} Um SIGAD tem que associar os metadados das unidades de arquivamento conforme estabelecido no padrão de metadados.

{req:1.3.6|O} Um SIGAD tem que permitir que uma nova unidade de arquivamento herde, da classe em que foi classificada, alguns metadados predefinidos. \
*Exemplos desta herança são prazos de guarda previstos na tabela de temporalidade e destinação e restrição de acesso.*

{req:1.3.7|O} Um SIGAD tem que relacionar os metadados herdados de forma que uma alteração no metadado de uma classe seja automaticamente incorporada à unidade de arquivamento que herdou esse metadado.

{req:1.3.8|F} Um SIGAD pode permitir a alteração conjunta de um determinado metadado em um grupo de unidades de arquivamento previamente selecionado.

{req:1.3.9|O} Um SIGAD tem que permitir que uma unidade de arquivamento e seus respectivos volumes e/ou documentos sejam reclassificados por um usuário autorizado e que todos os documentos já inseridos permaneçam nas unidades de arquivamento e nos volumes que estão sendo transferidos, mantendo a relação entre documentos, volumes e unidades de arquivamento.

{req:1.3.10|AD} Quando uma unidade de arquivamento ou documento é reclassificado, é altamente desejável que um SIGAD mantenha o registro de suas posições anteriores à reclassificação, de forma a manter um histórico.

{req:1.3.11|AD} Quando uma unidade de arquivamento ou documento é reclassificado, é altamente desejável que um SIGAD permita que o administrador introduza as razões para a reclassificação.

{req:1.3.12|F} Um SIGAD pode permitir que os usuários criem referências cruzadas para unidades de arquivamento afins.

{req:1.3.13|O} Um SIGAD tem que associar, automaticamente, ao dossiê/processo o prazo e a destinação previstos na classe em que o documento foi inserido.

<!-- p.56 -->

### 2 Captura

A captura consiste em declarar um documento como documento arquivístico ao incorporá-lo num SIGAD por meio das ações de registro, classificação, indexação, atribuição de metadados, atribuição de restrição de acesso e arquivamento.[^37]

O arquivamento envolve procedimentos diferentes no que diz respeito aos documentos digitais e não digitais. Enquanto os primeiros são arquivados dentro do SIGAD, os não digitais seguem a forma tradicional, isto é, em pastas ou equivalentes, sendo referenciados no SIGAD. Caso um documento não digital seja acompanhado de anexos digitais armazenados em mídia móvel (disquete, discos ópticos ou óptico-magnéticos, fitas magnéticas etc.), esses anexos *devem ser mantidos preferencialmente no SIGAD.*

A captura de documentos digitais em um SIGAD pode ser feita de diversas formas:
- captura individual de documento digital produzido fora do SIGAD, em aplicativo e formato específicos (*.doc, .pdf, .rtf*) – o registro inicial é feito pelo usuário ao capturar o documento para o SIGAD;
- captura individual de documento produzido em *workflow* ou em outro sistema de forma integrada ao SIGAD – o registro e a anexação ao sistema de gestão arquivística podem ser automáticos, complementados pelo usuário do SIGAD;
- captura em lote – inclusão, no sistema, de um grupo de documentos do mesmo tipo oriundos de outro SIGAD, de um GED ou de um sistema de negócios. Ex.: faturas diárias, dossiês, processos, folhas de pagamento, boletins de notas de alunos, pedidos de financiamento.

#### 2.1 Procedimentos gerais

{req:2.1.1|O} A captura tem que garantir a execução das seguintes funções:
- registrar e gerenciar todos os documentos não digitais;
- registrar e gerenciar todos os documentos digitais ou híbridos, independentemente do contexto tecnológico;
- classificar todos os documentos de acordo com o plano ou código de classificação;
- controlar e validar a introdução de metadados.

{req:2.1.2|O} Um SIGAD tem que ser capaz de capturar documentos digitais das formas a seguir:
- captura de documentos produzidos dentro do SIGAD;
- captura de documento digital produzido fora do SIGAD;
- captura de documento produzido em *workflow* ou em outros sistemas integrados ao SIGAD;
- captura de documentos em lote.

{req:2.1.3|O} Um SIGAD tem que ser capaz de capturar e manter todos os componentes digitais do documento. \
*Os componentes digitais armazenam informações de conteúdo, da forma documental e as relações entre elas.*

<!-- p.57 -->

{req:2.1.4|O} Um SIGAD tem que permitir o registro dos metadados em conformidade com o indicado na seção a eles dedicada nesse modelo de requisitos e garantir que se mantenham associados ao documento, componente digital ou classe.

{req:2.1.5|O} Um SIGAD tem que prever a inserção dos metadados obrigatórios, previstos em legislação específica na devida esfera e âmbito de competência, no momento da captura de processos.

{req:2.1.6|O} Um SIGAD tem que ser capaz de atribuir um número identificador a cada dossiê/processo e documento capturado, que serve para identificá-lo desde o momento da captura até sua destinação final no SIGAD.

{req:2.1.7|O} O formato do número identificador atribuído pelo SIGAD deve ser definido no momento da configuração do SIGAD. \
*O identificador pode ser numérico ou alfanumérico, ou pode incluir os identificadores encadeados das entidades superiores no ramo apropriado da hierarquia.*

{req:2.1.8|O} Num SIGAD, o número identificador atribuído pelo sistema tem que:
- ser gerado automaticamente, sendo vedada sua introdução manual e alteração posterior; ou
- ser atribuído pelo usuário e validado pelo SIGAD antes de ser aceito.
*Uma opção seria gerar o número identificador automaticamente, mas, nesse caso, ocultando-o do usuário e permitindo a este introduzir uma sequência não necessariamente única como um “identificador”. O usuário empregaria essa sequência como um identificador, mas o SIGAD a consideraria um metadado pesquisável, definido pelo usuário.*

{req:2.1.9|O} Um SIGAD tem que prever a adoção da numeração única de processos e/ou documentos oficiais de acordo com a legislação específica a fim de garantir a integridade do número atribuído ao processo e/ou documento na unidade protocolizadora de origem.

{req:2.1.10|AD} É altamente desejável que um SIGAD utilize tesauro ou vocabulário controlado para apoiar a atribuição do metadado assunto/descritor. \
*No caso da administração pública federal, deve ser utilizada a Lista de Assuntos de Governo, conforme orientação dos Padrões de Interoperabilidade de Governo Eletrônico (e-Ping).*

{req:2.1.11|O} Um SIGAD tem que garantir que os metadados associados a um documento sejam inseridos somente por usuários autorizados.

{req:2.1.12|O} Um SIGAD tem que garantir que os metadados associados a um documento sejam alterados somente por usuários autorizados e devidamente registrados em trilhas de auditoria.

{req:2.1.13|AD} É altamente desejável que um SIGAD seja capaz de inserir, automaticamente, os metadados previstos no SIGAD para o maior número possível de documentos, pois isso diminui as tarefas do usuário do SIGAD e garante maior rigor na inserção dos metadados. \
*Por exemplo, no caso de documentos com forma padronizada (formulários, modelos de requerimento, de memorando etc.), alguns metadados podem ser inseridos automaticamente, tais como número identificador, título, classificação, prazo de guarda.*

<!-- p.58 -->

{req:2.1.14|O} Um SIGAD tem que garantir a visualização do registro de entrada do documento no sistema com todos os metadados inseridos automaticamente e os demais a serem atribuídos pelo usuário. \
*Por exemplo, o SIGAD pode atribuir, automaticamente, o número identificador, a data de captura, o título, o originador, e requerer que o usuário preencha os demais metadados.*

{req:2.1.15|O} Um SIGAD tem que garantir a inserção de outros metadados após a captura. \
*Por exemplo, data e hora de alteração e mudança de suporte.*

{req:2.1.16|O} Sempre que um documento tiver mais de uma versão, o SIGAD tem que permitir que os usuários selecionem pelo menos uma das seguintes ações:
- registrar todas as versões do documento como um só documento arquivístico;
- registrar uma única versão do documento como um documento arquivístico;
- registrar cada uma das versões do documento, separadamente, como um documento arquivístico.
*Um SIGAD não deve considerar minutas como versão. Cada versão deve ser dotada de completeza.*

{req:2.1.17|AD} É altamente desejável que um SIGAD preste assistência aos usuários no que diz respeito à classificação dos documentos, por meio de algumas ou de todas as ações a seguir:
- tornar acessível ao usuário somente o subconjunto do plano de classificação que diz respeito à sua atividade;
- indicar as últimas classificações feitas pelo usuário;
- indicar dossiês que contenham documentos de arquivo relacionados;
- indicar classificações possíveis a partir dos metadados já inseridos, como, por exemplo, o título;
- indicar classificações possíveis a partir do conteúdo do documento.

{req:2.1.18|AD} É altamente desejável que um SIGAD permita que um usuário transmita documentos a outro usuário para completar o processo de captura, caso os procedimentos dessa captura sejam distribuídos entre vários usuários.

{req:2.1.19|O} No caso de documentos constituídos por mais de um componente digital, o SIGAD tem que:
- tratar o documento como uma unidade indivisível, assegurando a relação entre os componentes digitais;
- preservar a integridade do documento, mantendo a relação entre os componentes digitais;
- garantir a integridade do documento quando de sua recuperação, visualização e gestão posteriores;
- gerenciar a destinação de todos os componentes digitais que compõem o documento como uma unidade indivisível.

<!-- p.59 -->

#### 2.2 Captura em lote

{req:2.2.1|O} Um SIGAD tem que proporcionar a captura em lote de documentos gerados por outros sistemas. Esse procedimento tem que:
- permitir a importação de transações predefinidas de arquivos em lote;
- registrar, automaticamente, cada um dos documentos importados contidos no lote;
- permitir e controlar a edição do registro dos documentos importados;
- validar a integridade dos metadados.
*Exemplos de lotes de documento: mensagens de correio eletrônico, correspondência digitalizada por meio de escâner, documentos provenientes de um departamento, grupo ou indivíduo, transações de aplicações de um computador ou, ainda, documentos oriundos de um sistema de gestão de documentos ou sistema de negócio.*

#### 2.3 Captura de mensagens de correio eletrônico

O correio eletrônico é um sistema usado para criar, transmitir e receber mensagens eletrônicas e outros documentos digitais por meio de redes de computadores. As características do correio eletrônico podem dificultar o seu gerenciamento. Assim, um SIGAD tem que permitir controles de gestão para dotar os usuários da capacidade de capturar mensagens e anexos previamente selecionados.

Observação: este último procedimento requer que os usuários avaliem a pertinência e importância dos itens, bem como a possibilidade de eles não serem capturados.

{req:2.3.1|O} Um SIGAD tem que capturar mensagens de correio eletrônico após selecionadas quais serão objeto de registro.

{req:2.3.2|F} Um SIGAD pode permitir que os usuários tratem e capturem as mensagens de chegada a partir do seu próprio sistema de correio eletrônico. O usuário deve poder tratar cada mensagem na caixa de entrada, como se segue:
- visualizar cada mensagem de correio e uma indicação dos respectivos anexos, caso existam;
- visualizar os conteúdos dos anexos utilizando um dispositivo para visualização de documentos em diferentes formatos;
- registrar no SIGAD a mensagem de correio e respectivos anexos como um novo documento de arquivo;
- relacionar a mensagem e respectivos anexos a um documento existente no SIGAD;
- capturar automaticamente metadados de data e hora da transmissão da mensagem e todos os destinatários.

{req:2.3.3|AD} É altamente desejável que um SIGAD assegure a captura do nome, e não somente do endereço, do originador do correio eletrônico. Por exemplo, “Luís Santos”, além de “lsa25@ab.br”.

<!-- p.60 -->

#### 2.4 Captura de documentos não digitais ou híbridos

O programa de gestão arquivística de documentos de um órgão ou entidade é único para documentos não digitais, digitais e híbridos. Assim, o SIGAD tem que capturar todos esses tipos de documentos.

A captura do documento não digital será realizada pelo SIGAD por meio das atividades de registro, classificação e indexação. O arquivamento será feito da forma apropriada ao suporte, formato e tipo de documento.

{req:2.4.1|O} O SIGAD tem que ser capaz de capturar também os documentos não digitais e/ou híbridos.

{req:2.4.2|O} O SIGAD tem que acrescentar aos metadados dos documentos não digitais informações sobre sua localização. \
*Essa informação só será acessada por usuários autorizados.*

{req:2.4.3|O} O SIGAD tem que garantir que a parte digital de um documento ou processo/dossiê híbrido seja tratada de forma análoga aos documentos ou processos/dossiês inteiramente digitais.

{req:2.4.4|O} O SIGAD tem que tratar um documento ou processo/dossiê híbrido como uma unidade indivisível, assegurando a relação entre a parte digital e a não digital.

#### 2.5 Formato de arquivo e estrutura[^38] dos documentos a serem capturados

Órgãos e entidades precisam capturar uma gama diversificada de documentos com formatos de arquivo e estruturas diferentes. Os requisitos técnicos para a captura variam de acordo com a complexidade dos documentos. Em alguns ambientes não é possível identificar, antecipadamente, todos os formatos de arquivo e estruturas possíveis dos documentos, já que alguns são recebidos de fontes externas.

##### Documentos automodificáveis

Alguns documentos parecem ter seu conteúdo alterado sem intervenção do usuário. Por exemplo, um modelo para elaboração de correspondência cuja data é colocada, automaticamente, pelo SIGAD e armazenada como um “campo” ou “código”. Nesse caso, cada vez que o documento é exibido, a data apresentada é atualizada. Entretanto, o documento lógico não se modifica, é apenas sua exibição (documento conceitual) que sofre alterações conforme o *software* utilizado para visualizá-lo.

Outros documentos podem conter um código que os modifica realmente. É o caso de uma folha de cálculo com uma macro sofisticada que a altera (por meio de *software* de aplicações utilizado para visualização) e, em seguida, guarda a folha automaticamente.

Os documentos automodificáveis devem ser evitados. Caso isso não seja possível, devem ser armazenados em formatos que desativem o código automodificador ou visualizados por meio de *software* que não desencadeie a alteração. Por exemplo: uma planilha de cálculo que contenha “macros” deve ser convertida para um formato estável, como o *.pdf*, antes de ser capturada para o SIGAD.

<!-- p.61 -->

Quando não for possível converter os documentos automodificáveis para um formato estável ou visualizá-los por meio de um *software* que não desencadeie a alteração, a captura desses documentos no SIGAD deve ser acompanhada do registro, nos metadados, das informações relativas às funções automodificadoras.

{req:2.5.1|O} Um SIGAD tem que possuir a capacidade de capturar documentos com diferentes formatos de arquivo e estruturas.

{req:2.5.2|O} Um SIGAD tem que capturar documentos que se apresentam com as seguintes estruturas:
- simples: texto, imagens, mensagens de correio eletrônico, *slides* digitais, som.
- composta: mensagens de correio eletrônico com anexos, publicações eletrônicas.

{req:2.5.3|AD} É altamente desejável que um SIGAD possa capturar, entre outros, os documentos a seguir:
- agendas eletrônicas;
- informações de outros aplicativos – contabilidade, folha de pagamento, desenho assistido por computador (CAD);
- documentos em papel digitalizados por meio de escâner;
- documentos sonoros;
- videoclipes;
- diagramas e mapas digitais;
- dados estruturados (EDI);
- bases de dados;
- documentos multimídia;
- páginas web.
*A lista de documentos que um SIGAD tem que suportar varia de órgão para órgão.* \
*Quando não for viável o SIGAD capturar o objeto digital, ele tem que ser capaz de realizar a captura por meio do registro do documento, para possibilitar seu gerenciamento.*

{req:2.5.4|O} Um SIGAD tem que ser capaz de incluir novos formatos de arquivos à medida que forem sendo adotados pelo órgão ou entidade.

{req:2.5.5|O} Um SIGAD tem que ser capaz de registrar em metadados as informações relativas à dependência de *software*, quando capturar documentos em formatos diferentes dos previstos pelo programa de gestão de documentos do órgão ou entidade.

<!-- p.62 -->

#### 2.6 Estrutura dos procedimentos de gestão

A gestão arquivística de documentos digitais prevê o estabelecimento de três domínios no ambiente eletrônico: *espaço individual*, *espaço do grupo* e *espaço geral*. O *espaço individual* corresponde ao domínio definido para cada funcionário; o *espaço do grupo*, ao domínio para cada grupo, equipe, comitê; e o *espaço geral*, ao serviço de protocolo e arquivos do órgão ou entidade, e sua principal característica é que, uma vez ali, o documento não pode mais ser alterado.

As regras estabelecidas pelo sistema de gestão arquivística de documentos definem:
- os espaços em que os documentos podem ser produzidos, recebidos, alterados, capturados (registrados, classificados, indexados e arquivados ou encaminhados), armazenados e eliminados;
- o espaço em que os metadados serão incluídos;
- os direitos de acesso a cada espaço e a maneira como os documentos tramitarão dentro e fora do órgão ou entidade.

Uma vez capturados no espaço geral, os documentos e seus metadados têm que ser mantidos em versão definitiva e protegidos contra alterações deliberadas ou acidentais. O conteúdo, contexto e forma dos documentos capturados devem ser mantidos ao longo de todo o seu ciclo de vida, a fim de preservar sua autenticidade.

{req:2.6.1|O} Em caso do SIGAD apoiar a produção de documentos, ele tem que ser capaz de reconhecer três domínios para o controle dos procedimentos de gestão: espaço individual, espaço do grupo e espaço geral.

{req:2.6.2|O} Em caso do SIGAD apoiar a produção de documentos, ele tem que ser capaz de operacionalizar as regras estabelecidas pelo sistema de gestão arquivística de documentos nos três espaços.

{req:2.6.3|O} Um SIGAD tem que impedir que o conteúdo de um documento seja alterado por usuários e administradores, exceto se a alteração fizer parte do processo documental. \
Ver seção 7.12 – Alterar, apagar e truncar documentos arquivísticos digitais

{req:2.6.4|AD} É altamente desejável que um SIGAD possa emitir um aviso caso se tente capturar um documento incompleto ou inconsistente a ponto de comprometer sua futura autenticidade. \
*Por exemplo, uma correspondência sem assinatura digital válida ou uma fatura de fornecedor não identificado.*

{req:2.6.5|AD} É altamente desejável que um SIGAD possa emitir um aviso caso se tente capturar um documento cuja autenticidade não possa ser verificada no futuro.

<!-- p.63 -->

### 3 Avaliação: temporalidade e destinação

Os requisitos deste capítulo referem-se a funcionalidades que servem para apoiar os procedimentos de avaliação e destinação dos documentos gerenciados pelo SIGAD.

No contexto de um SIGAD, a avaliação dos documentos refere-se à aplicação da tabela de temporalidade e destinação de documentos. Essa tabela define o prazo pelo qual os documentos têm que ser mantidos em um SIGAD e a sua destinação após esse prazo, ou seja, recolhimento ou eliminação.

Para cumprir a destinação prevista na tabela de temporalidade e destinação, um documento deve ser exportado do SIGAD. Além disso, um SIGAD pode exportar documentos para outro sistema por outras razões, como cumprimento de trâmite e migração.

Este capítulo estabelece requisitos para a aplicação da tabela de temporalidade e destinação de documentos no SIGAD e para a exportação e eliminação de documentos de um SIGAD.

#### 3.1 Aplicação da tabela de temporalidade e destinação de documentos

Estes requisitos referem-se à aplicação da tabela de temporalidade e destinação de documentos, ou seja, aos procedimentos de controle e verificação dos prazos e da destinação previstos, que devem ser realizados antes de se proceder às ações de destinação propriamente ditas.

{req:3.1.1|O} Um SIGAD tem que fornecer recursos integrados à tabela de temporalidade e destinação de documentos para implementar as ações de destinação.

{req:3.1.2|O} Para cada dossiê/processo, um SIGAD tem que acompanhar automaticamente os prazos de guarda determinados para a classe à qual pertence.

{req:3.1.3|O} Um SIGAD tem que prover funcionalidades para informar ao usuário autorizado sobre os documentos ou dossiês/processos que já cumpriram ou estão para cumprir o prazo de guarda previsto.

{req:3.1.4|O} Um SIGAD tem de prover funcionalidades para gerenciar o processo de destinação, que tem de ser iniciado por usuário autorizado e cumprir os seguintes passos:
- identificar automaticamente os documentos ou dossiês/processos que atingiram os prazos de guarda previstos;
- informar o usuário autorizado sobre todos os documentos ou dossiês/processos que foram identificados no passo anterior;
- possibilitar a alteração do prazo ou destinação previstos para aqueles documentos ou dossiês/processos, caso necessário;
- proceder à ação de destinação quando confirmada pelo usuário autorizado.

{req:3.1.5|O} Um SIGAD tem sempre que pedir confirmação antes de realizar as ações de destinação.

{req:3.1.6|AD} É altamente desejável que um SIGAD preveja, em determinados casos, dispositivo de aviso antes do início de uma ação de destinação. \
*Por exemplo, emitir aviso ao administrador, caso um documento arquivístico possua restrição de acesso.*

{req:3.1.7|O} Um SIGAD tem que restringir as funções de destinação a usuários autorizados.

{req:3.1.8|O} Quando um administrador transfere documentos ou dossiês/processos de uma classe para outra, em virtude de uma reclassificação, o SIGAD tem que adotar automaticamente a temporalidade e a destinação vigentes na nova classe.

<!-- p.64 -->

#### 3.2 Exportação de documentos

É altamente desejável que um SIGAD tenha capacidade de exportar documentos para apoiar as ações de transferência e recolhimento de documentos, ou ainda para realizar uma migração ou enviar uma cópia para outro local ou sistema.

Em alguns casos os documentos serão eliminados do SIGAD após a exportação; em outros, serão mantidos. Em todos os casos, é absolutamente necessário que as ações sejam executadas de maneira controlada, fazendo-se registro nos metadados e na trilha de auditoria e verificando-se os documentos relacionados.

{req:3.2.1|O} Um SIGAD tem que ser capaz de exportar documentos e dossiês/processos digitais e seus metadados para outro sistema dentro ou fora do órgão ou entidade.

{req:3.2.2|O} Quando um SIGAD exportar os documentos e dossiês/processos de uma classe para executar uma ação de transferência ou recolhimento, tem que ser capaz de exportar todos os documentos e dossiês/processos da classe incluídos na ação de destinação, com seus respectivos volumes, documentos e metadados associados.

{req:3.2.3|O} Um SIGAD tem que ser capaz de exportar um documento e dossiê/processo ou grupo de documentos e dossiês/processos numa sequência de operações, de modo que:
- o conteúdo, o contexto e a estrutura dos documentos não se degradem;
- todos os componentes de um documento digital sejam exportados como uma unidade. Por exemplo, uma mensagem de correio eletrônico e seus respectivos anexos;
- todos os metadados do documento sejam relacionados a ele de forma que as ligações possam ser mantidas no novo sistema;
- todas as ligações entre documentos, volumes e dossiês/processos sejam mantidas.

{req:3.2.4|AD} É altamente desejável que um SIGAD seja capaz de exportar dossiês/processos:
- em seu formato nativo (ou no formato para o qual foi migrado);
- de acordo com os formatos definidos em padrões de interoperabilidade;
- de acordo com o formato definido pela instituição arquivística que irá receber a documentação, no caso de transferência ou recolhimento.

{req:3.2.5|AD} É altamente desejável que um SIGAD seja capaz de exportar metadados nos formatos previstos em padrões de interoperabilidade de governo.

{req:3.2.6|O} Um SIGAD tem que ser capaz de exportar todos os tipos de documentos que está apto a capturar.

{req:3.2.7|O} Um SIGAD tem que produzir um relatório detalhado sobre qualquer falha que ocorra durante uma exportação. O relatório tem que identificar os documentos e dossiês/processos que originaram erros de processamento ou cuja exportação não tenha sido bem sucedida.

{req:3.2.8|O} Um SIGAD tem que conservar todos os documentos e dossiês/processos digitais que foram exportados, pelo menos até que tenham sido importados no sistema destinatário com êxito.

{req:3.2.9|O} Um SIGAD tem que manter metadados relativos a documentos e dossiês/processos que foram exportados. \
*O administrador deve indicar o subconjunto de metadados que deverá ser mantido.*

<!-- p.65 -->

{req:3.2.10|O} Um SIGAD tem que gerar listagem para descrever documentos e dossiês/processos digitais que estão sendo exportados. \
*Este requisito se aplica principalmente nos casos em que é feita exportação para transferência ou recolhimento a uma instituição arquivística pública. Nesse caso, a listagem deverá ser produzida na forma documental estabelecida pela instituição arquivística recebedora.*

{req:3.2.11|AD} É altamente desejável que um SIGAD possibilite a inclusão de metadados necessários à gestão do arquivo permanente nos documentos e dossiês/processos que serão exportados para recolhimento.

{req:3.2.12|F} Um SIGAD pode possibilitar a ordenação dos documentos e dossiês/processos digitais a serem exportados de acordo com elementos de metadados selecionados pelo usuário.

{req:3.2.13|AD} Quando se exportarem documentos e dossiês/processos híbridos, é altamente desejável que um SIGAD exija do usuário autorizado a confirmação de que a parte na forma não digital dos mesmos documentos e dossiês/processos tenha passado pelo procedimento de destinação adequado antes de confirmar a exportação da parte na forma digital.

#### 3.3 Eliminação

A eliminação de documentos arquivísticos deve ser realizada de acordo com o previsto na tabela de temporalidade e destinação de documentos, após a avaliação dos documentos e de acordo com a legislação vigente.[^39]

Da mesma forma que a exportação, as ações para eliminação de documentos arquivísticos em um SIGAD têm de ser executadas de forma controlada, fazendo-se registro nos metadados e trilha de auditoria e verificando-se os documentos relacionados.

Esses requisitos referem-se a funcionalidades que apoiam o responsável pela execução da eliminação dos documentos.

{req:3.3.1|O} Um SIGAD tem que restringir a função de eliminação de documentos ou dossiês/processos somente a usuários autorizados.

{req:3.3.2|O} Um SIGAD tem que pedir confirmação da eliminação a um usuário autorizado antes que qualquer ação seja tomada com relação ao documento e dossiê/processo e cancelar o processo de eliminação se a confirmação não for dada.

{req:3.3.3|O} Um SIGAD tem que impedir sempre a eliminação de uma unidade de arquivamento digital ou de qualquer parte de seu conteúdo, a não ser quando estiver de acordo com a tabela de temporalidade e destinação de documentos. \
*A eliminação será devidamente registrada em trilha de auditoria.*

<!-- p.66 -->

{req:3.3.4|O} Um SIGAD tem que avisar ao usuário autorizado quando um documento ou dossiê/processo que estiver sendo eliminado se encontrar relacionado a outro; os sistemas também têm de suspender o processo até que seja tomada uma das medidas abaixo: \
confirmação pelo usuário autorizado para prosseguir ou cancelar o processo; \
produção de um relatório especificando os documentos ou dossiês/processos envolvidos e todas as ligações com outros documentos ou dossiês/processos.

{req:3.3.5|AD} É altamente desejável que um SIGAD permita a eliminação de documentos ou dossiês/processos de forma irreversível a fim de que não possam ser restaurados por meio da utilização normal do SIGAD, nem por meio de rotinas auxiliares do sistema operacional, nem por aplicações especiais de recuperação de dados.

{req:3.3.6|O} Quando um documento tem várias referências armazenadas no sistema, um SIGAD tem que garantir que todas essas referências sejam verificadas antes de eliminar o arquivo digital. \
*Esse requisito deve ser considerado quando um SIGAD relacionar um documento digital a mais de um dossiê ou processo, sem a duplicação física do arquivo digital.* \
*Por exemplo, uma lista de alunos aprovados em um concurso de doutorado de determinada universidade estará associada ao dossiê “Concurso doutorado 2005” e aos dossiês de cada aluno aprovado.* \
*Quando um documento digital estiver associado a mais de um dossiê, o SIGAD deve criar um registro para cada referência desse documento. Cada registro estará vinculado ao mesmo arquivo digital.*

{req:3.3.7|O} Um SIGAD tem que produzir um relatório detalhando qualquer falha que ocorra durante uma eliminação. O relatório tem que identificar os documentos cuja eliminação não tenha sido bem-sucedida.

{req:3.3.8|AD} Quando eliminar documentos ou dossiês/processos híbridos, é altamente desejável que um SIGAD exija do usuário autorizado a confirmação de que a parte na forma não digital desses documentos ou dossiês/processos seja eliminada também antes de confirmar a eliminação da parte digital.

{req:3.3.9|O} Um SIGAD tem que gerar relatório com os documentos e dossiês/processos que serão eliminados. \
*Essa listagem deve seguir o formato da* Listagem de eliminação *conforme o estabelecido na norma vigente.*

{req:3.3.10|O} Um SIGAD tem que manter metadados relativos a documentos e dossiês/processos eliminados. \
*O administrador deve indicar o subconjunto de metadados que deverá ser mantido.*

<!-- p.67 -->

#### 3.4 Avaliação e destinação de documentos arquivísticos não digitais e híbridos

Os documentos arquivísticos não digitais e os híbridos gerenciados pelo SIGAD devem ter os procedimentos de avaliação e destinação controlados pelo SIGAD, da mesma forma que os documentos digitais.

{req:3.4.1|O} Um SIGAD tem que aplicar a mesma tabela de temporalidade e destinação de documentos para os documentos não digitais, digitais ou híbridos.

{req:3.4.2|O} Um SIGAD tem que acompanhar os prazos de guarda dos documentos não digitais e deve dar início aos procedimentos de eliminação ou transferência desses documentos, tomando em consideração suas especificidades.

{req:3.4.3|O} Um SIGAD tem que alertar o administrador sobre a existência e a localização de uma parte não digital associada a um documento híbrido que esteja destinado a ser exportado, transferido ou eliminado.

{req:3.4.4|AD} É altamente desejável que um SIGAD exporte metadados de documentos e dossiês/processos não digitais.

[^35]: Unidade de arquivamento é o documento considerado para fins de classificação, arranjo, armazenamento e notação. Uma unidade de arquivamento pode ser um dossiê ou processo em que estejam reunidos documentos sob o mesmo código de classificação, como, por exemplo, as folhas de ponto de determinado ano, relatórios de atividades de um período específico ou atas de reunião.

[^36]: O campo *obrigatoriedade* apresenta a seguinte classificação: O – obrigatório; AD – altamente desejável; F – facultativo.

[^37]: A captura deve seguir os procedimentos de protocolo previstos na legislação específica no âmbito e esfera de atuação do órgão ou entidade.

[^38]: A estrutura dos documentos refere-se a um ou mais arquivos que compõem o documento, conforme exemplificado no requisito 2.5.2.

[^39]: Lei n. 8.159, de 8 de janeiro de 1991 e resoluções do CONARQ n. 5, 7 e 20, bem como a legislação específica das esferas municipal e estadual e poderes da União.
