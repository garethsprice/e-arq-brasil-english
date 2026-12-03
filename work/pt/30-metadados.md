<!-- p.111 -->

## Metadados

A concepção adotada neste trabalho baseou-se na definição do termo metadado como “dados estruturados que descrevem e permitem encontrar, gerenciar, compreender e/ou preservar documentos arquivísticos ao longo do tempo”.

As premissas que nortearam a elaboração deste esquema de metadados foram:
- a complementação dos requisitos do SIGAD, compreendendo a identificação de documentos (documentos simples, processos ou dossiês, que podem se apresentar em formato não digital, híbrido ou digital) e as ações de gerenciamento do seu ciclo de vida;
- o aproveitamento de elementos de metadados de esquemas similares já consagrados por organismos nacionais e internacionais, visando assegurar a interoperabilidade dos sistemas. Optamos por nos aproximar do modelo em desenvolvimento pelo Grupo de Trabalho de Padrão de Metadados do Governo Eletrônico (e-PMG), integrante dos Padrões de Interoperabilidade de Governo Eletrônico (e-PING).

Nessa segunda versão do e-ARQ Brasil a organização dos metadados foi alterada, principalmente com relação aos metadados de classe e no que diz respeito ao registro dos eventos.

Os metadados de classe foram separados em “Identificação da classe” e “Eventos de gerenciamento da classe”. Os primeiros dizem respeito às informações relativas a cada classe, incluindo as relacionadas a prazo de guarda e destinação previstos. Os segundos dizem respeito às alterações realizadas em cada classe, tais como, mudança de subordinação, mudança de prazo de guarda etc.

Os metadados relativos aos eventos (gestão do ciclo de vida, gestão do processo, gerenciamento de classe e preservação) foram estruturados de maneira a registrar um conjunto de informações relativas a cada evento realizado/controlado pelo SIGAD, que identificam o evento, o agente responsável por ele e os resultados ou consequências do evento. Para cada grupo de eventos foram também listados os tipos de eventos previstos para registro em metadados. Essa modelagem baseou-se na proposta apresentada no dicionário de dados do PREMIS.

<!-- p.112 -->

### Metodologia

A especificação deste esquema de metadados envolveu quatro etapas:
- identificação dos metadados referidos no e-ARQ Brasil;
- complementação dos metadados a partir de normas e referências bibliográficas das áreas de arquivologia e diplomática;
- confronto do levantamento inicial com esquemas, normas e padrões de metadados semelhantes, nacionais e internacionais;
- análise, definição e aprovação do esquema.

O levantamento inicial teve como ponto de partida a identificação dos metadados referidos no próprio e-ARQ Brasil, em especial na descrição das etapas da gestão arquivística, constante da Parte I, e nos requisitos funcionais e não funcionais do SIGAD, da Parte II. Esse levantamento limitou-se aos aspectos funcionais de organização de documentos arquivísticos (plano de classificação e manutenção dos documentos); tramitação e fluxo de trabalho; captura; avaliação e destinação de documentos; pesquisa, localização e apresentação de documentos; segurança; armazenamento; preservação; e funções administrativas.

Pesquisas feitas em normas brasileiras que regulamentam serviços de protocolo permitiram complementar a definição de elementos relacionados à identificação e ao gerenciamento de processos e dossiês. Referências bibliográficas das áreas de arquivologia e diplomática forneceram subsídios para a identificação e descrição de elementos de metadados, tais como redator, originador, interessado, juntada etc. Na revisão desta segunda versão, foram consultadas as seguintes referências:
- *Dicionário brasileiro de terminologia arquivística*, Arquivo Nacional, 2005;
- *Dicionário de terminologia arquivística*, Associação dos Arquivistas Brasileiros – Núcleo Regional de São Paulo, 1996;
- *Manual de gestão de processos e de expedientes no âmbito da Universidade Estadual de Campinas*, Universidade Estadual de Campinas;
- Portaria interministerial MJ/MP n. 1.677, de 7 de outubro de 2015, que define os procedimentos gerais para o desenvolvimento das atividades de protocolo no âmbito dos órgãos e entidades da administração pública federal;
- Requisitos para apoiar a presunção de autenticidade de documentos arquivísticos eletrônicos, InterPARES, 2006;
- *Norma geral internacional de descrição arquivística – ISAD(G)*, Conselho Internacional de Arquivos, 1999.

Esquemas, normas e padrões nacionais e internacionais foram usados como referência, e aqueles voltados para a gestão arquivística de documentos, confrontados, diretamente, com o levantamento inicial de metadados, a fim de identificar as semelhanças e o oportuno aproveitamento de definições. Foram utilizados, principalmente:
- ABNT NBR ISO 23081-1:2019 – Informação e documentação – Processos de gestão de documentos de arquivo – Metadados para documentos de arquivo;
- ISO 15836:2017 – Dublin Core metadata element, set. 2017;
- e-Government metadata standard – e-GMS, United Kingdom, v. 3.0, 2004;
- Metainformação para interoperabilidade de Portugal – MIP, 2006;
- Model requirements for the management of electronic records – MoReq 2, 2007;
- <!-- p.113 -->Padrão de Metadados do Governo Eletrônico – e-PMG, Brasil;
- PREMIS – Data dictionary for preservation metadata, version 3, 2015.

### Organização do esquema de metadados

Foram definidos metadados para as entidades: *documento* (documento, volume e processo/dossiê), *evento de gestão do ciclo de vida*, *evento de gestão de processos/dossiês*, *classe*, *evento de gerenciamento de classe*, *componente digital*, *evento de preservação* e *agente*.

A seguir apresenta-se um modelo que representa estas entidades e seus relacionamentos de forma simplificada. Anexo encontra-se o Modelo de Entidades e Relacionamentos (MER) elaborado, a partir do esquema de metadados, com maior nível de detalhe.

```mermaid
flowchart TD
  EGC["Evento de<br/>gerenciamento de<br/>classe"] --- CL["CLASSE"]
  CL --- PROC["Processo"]
  CL --- DOC["Documento"]
  PROC --- VOL["Volume"]
  VOL --- DOC
  DOC --- CD["Componente digital"]
  PROC --- EGP["Evento de gestão<br/>do processo/dossiê"]
  DOC --- EGP
  PROC --- ECV["Evento de gestão<br/>do ciclo de vida"]
  DOC --- ECV
  CD --- EPR["Evento de<br/>preservação"]
  EGC --- AG["CLASSE"]
  EGP --- AG
  ECV --- AG
  EPR --- AG
```

Este modelo deve ser entendido da seguinte maneira:

**Documento** refere-se ao documento que foi capturado pelo SIGAD, isto é, declarado como arquivístico e incorporado ao sistema por meio de registro, classificação, arquivamento etc. Esta é a entidade mais importante de um SIGAD.

Documentos arquivísticos relacionam-se entre si, formando agregações, denominadas processos ou dossiês. Os documentos arquivísticos podem ser classificados e gerenciados de duas formas: agregados em processos ou dossiês ou individualmente (documento a documento).

Os processos/dossiês, por sua vez, podem ser divididos em volumes. Esta prática tem origem nos documentos não digitais, de forma a possibilitar que os volumes tenham tamanho e peso de fácil manejo. No caso dos documentos digitais, tal prática pode se mostrar apropriada em situações em que a divisão em volumes facilite a manipulação dos processos/dossiês, como, por exemplo, nas atividades de seleção, transferência etc.

Em geral, a maior parte dos *processos/dossiês* não apresenta mais de um *volume*. Neste caso, o conceito de *volume* é transparente para os usuários.

Os *documentos arquivísticos* são:
- armazenados em um *volume* de um *processo/dossiê*; ou classificados diretamente em alguma *classe*.
- Todo documento arquivístico tem que ser relacionado a um volume ou a uma classe no momento da captura para o SIGAD.
- <!-- p.114 -->Todo documento arquivístico digital é composto por um ou mais componentes digitais.
- Ao longo do ciclo de vida, uma série de eventos ocorre no documento, e eles devem ser registrados no SIGAD. Cada documento arquivístico está relacionado a uma série de eventos de gestão do ciclo de vida e eventos de gestão de processos.

**Evento de gestão do ciclo de vida** refere-se às ações de gestão que ocorrem com os documentos arquivísticos ao longo de seu ciclo de vida, como captura, classificação, desclassificação, eliminação, transferência, recolhimento, entre outros.
- Evento de gestão do ciclo de vida relaciona-se com o documento e com o agente responsável pela ação.

**Evento de gestão dos processos/dossiês** refere-se aos procedimentos de protocolo realizados com os processos, como abertura de volume/processo/dossiê, encerramento de volume/processo/dossiê, tramitação, juntada, desapensação, desentranhamento, desmembramento, entre outros.
- Evento de gestão dos processos/dossiês relaciona-se com o documento (quando aplicável), com o processo, e com o agente responsável pela ação.

**Classe** refere-se aos diversos níveis de agregação do plano de classificação: classes, subclasses, grupos e subgrupos, que são organizados de forma hierárquica. Um plano de classificação é composto por uma hierarquia de classes, subclasses, grupos, subgrupos numa estrutura de árvore, que podem ser identificados por códigos. No contexto do e-ARQ Brasil, a entidade classe refere-se, de forma genérica, aos níveis citados. Assim, quando um requisito trata da classe, estão sendo considerados todos os níveis do plano de classificação.

Em cada classe estão também associadas informações a respeito da temporalidade e da destinação prevista para os documentos nela classificados.

Uma *classe* que tenha outras *classes* a ela subordinadas não pode conter *processos/dossiês* ou *documentos arquivísticos*.

Todas as alterações ocorridas no plano de classificação e na tabela de temporalidade e destinação devem ficar registradas nos eventos de gerenciamento de classe.

As classes estão relacionadas a:
- outras *classes* a ela subordinadas; ou
- *processo/dossiê*; e/ou
- documentos arquivísticos; e
- evento de gerenciamento de classe.

**Evento de gerenciamento de classe** refere-se às ações de manutenção do código de classificação e da tabela de temporalidade e destinação de documentos, que implicam a alteração dos atributos das classes, tais como: alteração de nome da classe, alteração de subordinação, alteração de temporalidade prevista, dentre outros.
- Evento de gerenciamento de classe relaciona-se com a classe e o agente responsável pela ação.

**Componente digital** refere-se aos objetos digitais que compõem o documento arquivístico digital. De modo geral, pode-se dizer que componentes digitais são os arquivos de computador que contêm as informações de conteúdo, forma e composição necessárias à apresentação do documento arquivístico.

Uma série de eventos de preservação ocorre nos componentes digitais para permitir o acesso continuado ao longo do tempo e deve ser registrada pelo SIGAD.
- <!-- p.115 -->Cada documento está relacionado a um ou mais componentes digitais.
- Cada componente digital está relacionado a uma série de eventos de preservação.

**Evento de preservação** refere-se às ações de preservação realizadas nos componentes digitais, tais como migração (atualização, conversão), compressão, validação, decifração.
- Evento de preservação relaciona-se com o componente digital e com o agente responsável pela ação de preservação.

**Agente** refere-se aos usuários que acessam o SIGAD.
- Agente relaciona-se com o evento de gestão do ciclo de vida pelo qual foi responsável.
- Agente relaciona-se com o evento de gestão dos processos/dossiês pelo qual foi responsável.
- Agente relaciona-se com o evento de preservação pelo qual foi responsável.
- Agente relaciona-se com o evento de gerenciamento de classe pelo qual foi responsável.

O documento arquivístico digital é a apresentação, em formato acessível ao ser humano ou a um sistema, de um ou vários componentes digitais que estão relacionados entre si. Além disso, como mencionado acima, os documentos arquivísticos digitais relacionam-se formando agregações conceituais, isto é, processos e dossiês. Um processo ou dossiê pode conter um ou mais volumes. Um volume pode conter um ou mais documentos. Cada documento é composto por um ou mais componentes digitais.

O desenho a seguir ilustra os relacionamentos entre documentos arquivísticos e entre um documento arquivístico e seus componentes digitais.

```mermaid
flowchart TD
  P["PROCESSO/DOSSIÊ"] --> V1["Volume 1"]
  P --> V2["Volume 2"]
  P ~~~ VX["..."]
  P --> V3["Volume 3"]
  V1 --> D11["DOC. 1"]
  V1 ~~~ D1X["..."]
  V1 --> D12["DOC. 2"]
  V2 --> D21["DOC. 1"]
  V2 ~~~ D2X["..."]
  V2 --> D2A["DOC. a"]
  V3 --> D31["DOC. 1"]
  V3 ~~~ D3X["..."]
  V3 --> D3A["DOC. a"]
  D11 --> CA["COMPONENTE<br/>DIGITAL a"]
  D11 --> CB["COMPONENTE<br/>DIGITAL b"]
  D21 --> CC["COMPONENTE<br/>DIGITAL c"]
  D21 --> CDd["COMPONENTE<br/>DIGITAL d"]
  D2A ~~~ CE["COMPONENTE<br/>DIGITAL e"]
  D31 --> CF["COMPONENTE<br/>DIGITAL f"]
  D3A --> CH["COMPONENTE<br/>DIGITAL h"]
  D3A ~~~ CX["..."]
  D3A --> CN["COMPONENTE<br/>DIGITAL n"]
```

Os elementos de metadados estão reunidos de acordo com a estrutura a seguir:

<!-- p.116 -->

#### 1 Documento

- 1.1 Identificador do documento
- 1.2 Número do documento
- 1.3 Número do protocolo
- 1.4 Identificador do processo/dossiê
- 1.5 Número de protocolo do processo
- 1.6 Identificador do volume
- 1.7 Número do volume
- 1.8 Tipo de meio
- 1.9 Status
- 1.10 Identificador de versão
- 1.11 Título
- 1.12 Descrição
- 1.13 Assunto
- 1.14 Autor
- 1.15 Destinatário
- 1.16 Originador
- 1.17 Redator
- 1.18 Interessado
- 1.19 Identificador do componente digital
- 1.20 Gênero
- 1.21 Espécie
- 1.22 Tipo
- 1.23 Idioma
- 1.24 Quantidade de folhas
- 1.25 Numeração sequencial dos documentos
- 1.26 Indicação de anexos
- 1.27 Indicação de anotação
- 1.28 Unidade responsável pela execução da ação
- 1.29 Relação com outros documentos
- 1.30 Níveis de acesso
- 1.31 Previsão de desclassificação
- 1.32 Data de produção
- 1.33 Local de produção
- 1.34 Classe
- 1.35 Destinação prevista
- 1.36 Prazo de guarda
- 1.37 Localização

<!-- p.117 -->

#### 2 Evento de gestão

- 2.1 Eventos de gestão do ciclo de vida
  - 2.1.1 Identificador do evento
  - 2.1.2 Tipo de evento
  - 2.1.3 Identificador do processo/dossiê
  - 2.1.4 Identificador do documento
  - 2.1.5 Identificador do lote
  - 2.1.6 Data e hora do evento
  - 2.1.7 Agente responsável pelo evento
  - 2.1.8 Detalhe do evento
- 2.2 Eventos de gestão do processo/dossiê
  - 2.2.1 Identificador do evento
  - 2.1.2 Tipo do evento
  - 2.1.3 Identificador do processo
  - 2.1.4 Identificador do volume
  - 2.1.5 Data e hora do evento
  - 2.1.6 Agente responsável pelo evento
  - 2.1.7 Identificador do documento

#### 3 Classe

- 3.1 Identificador da classe
- 3.2 Nome da classe
- 3.3 Código da classe
- 3.4 Subordinação da classe
- 3.5 Indicação de permissão de uso
- 3.6 Indicação de classe ativa/inativa
- 3.7 Prazo na idade corrente
- 3.8 Evento de contagem na idade corrente
- 3.9 Prazo na idade intermediária
- 3.10 Evento de contagem na idade intermediária
- 3.11 Destinação final
- 3.12 Sigilo associado à classe
- 3.13 Observação

<!-- p.118 -->

#### 4 Eventos de gerenciamento de classe

- 4.1 Identificador do evento
- 4.2 Tipo do evento
- 4.3 Identificador da classe afetada
- 4.4 Data e hora do evento
- 4.5 Agente responsável pelo evento
- 4.6 Valor anterior do atributo

#### 5 Componente digital

- 5.1 Identificador do componente digital
- 5.2 Nome original
- 5.3 Tamanho
- 5.4 Software de criação
- 5.5 Nível de composição
- 5.6 Inibidor
- 5.7 Formato de arquivo
- 5.8 Localização
- 5.9 Suporte
- 5.10 Dependência de software
- 5.11 Dependência de hardware
- 5.12 Outras dependências
- 5.13 Relação com outros componentes digitais
- 5.14 Fixidade
- 5.15 Assinatura digital

#### 6 Evento de preservação

- 6.1 Identificador do evento
- 6.2 Tipo de evento
- 6.3 Identificação de componente digital
- 6.4 Data e hora do evento
- 6.5 Agente responsável pelo evento
- 6.6 Resultado do evento
- 6.7 Detalhes do evento

#### 7 Agente

- 7.1 Identificador do agente
- 7.2 Nome do agente
- 7.3 Status do agente

<!-- p.119 -->

Para os elementos de metadados referentes à identificação do *documento* foi elaborada uma ficha individual que detalha cada elemento e apresenta as seguintes informações:

| Designação |  |
| Rótulo |  |
| Definição |  |
| Objetivo |  |
| Aplica-se a | Processo/Dossiê<br>Volume<br>Documento |
| Repetibilidade |  |
| Nota de aplicação |  |
| Exemplos |  |
| Regra de preenchimento |  |
| Requisito |  |
| Equivalência |  |

**Designação:** indicação do nome atribuído ao elemento.

**Rótulo:** nome padrão que tem que ser utilizado para identificar o elemento a fim de facilitar a interoperabilidade de sistemas.

**Definição:** indica que informação deve ser registrada no elemento de metadado.

**Objetivo:** a referência do que se pretende alcançar com a aplicação do elemento.

**Aplica-se a:** indica a obrigatoriedade da aplicação do elemento para cada nível de agregação: documento, volume, processo/dossiê. Os valores possíveis são: *obrigatório (O); obrigatório se aplicável (OA); facultativo (F);* ou *não se aplica (NA).*

**Repetibilidade:** indica se a informação pode ser registrada mais de uma vez para um mesmo documento, volume ou processo/dossiê.

**Nota de aplicação:** sugere formas de aplicação do elemento.

Exemplos: apresenta alguns exemplos de aplicação que explicam o elemento.

**Regra de preenchimento:** regra que especifica os valores, a codificação ou a lista de autoridades (lista de valores autorizados) convencionados para o preenchimento do elemento.

**Requisito:** os requisitos funcionais relacionados com o elemento de metadado.

**Equivalência:** referências para elementos equivalentes de outros esquemas de metadados.

<!-- p.120 -->

Para os elementos de metadados referentes a identificação *de classe, agente* e *componente digital* foi elaborada uma ficha individual que detalha cada elemento e apresenta as seguintes informações:

| Designação |  |
| Rótulo |  |
| Definição |  |
| Objetivo |  |
| Obrigatoriedade |  |
| Repetibilidade |  |
| Nota de aplicação |  |
| Exemplos |  |
| Regra de preenchimento |  |
| Requisito |  |
| Equivalência |  |

**Designação:** indicação do nome atribuído ao elemento.

**Rótulo:** nome padrão que tem que ser utilizado para identificar o elemento a fim de facilitar a interoperabilidade de sistemas.

**Definição:** indica qual informação deve ser registrada no elemento de metadado.

**Objetivo:** a referência do que se pretende alcançar com a aplicação do elemento.

**Obrigatoriedade:** indica a obrigatoriedade da aplicação do elemento. Os valores possíveis são: *obrigatório (O); obrigatório se aplicável (OA); facultativo (F); ou não se aplica (NA).*

**Repetibilidade:** indica se a informação pode ser registrada mais de uma vez para um mesmo documento, volume ou processo/dossiê.

**Nota de aplicação:** sugere formas de aplicação do elemento.

**Exemplos:** apresenta alguns exemplos de aplicação que explicam o elemento.

**Regra de preenchimento:** regra que especifica os valores, a codificação ou a lista de autoridades (lista de valores autorizados) convencionados para o preenchimento do elemento.

**Requisito:** os requisitos funcionais relacionados com o elemento de metadado.

**Equivalência:** referências para elementos equivalentes de outros esquemas de metadados.

Para os elementos de metadados relativos ao registro de *eventos* (gestão do ciclo de vida, gestão do processo/dossiê, gerenciamento de classe e de preservação) foi elaborada uma ficha que especifica as informações a serem registradas sobre cada evento.

<!-- p.121 -->

| Designação |  |
| Rótulo |  |
| Definição |  |
| Obrigatoriedade |  |
| Repetibilidade |  |
| Regra de preenchimento |  |
| Requisito |  |
| Equivalência |  |

**Designação:** indicação do nome atribuído ao elemento.

**Rótulo:** nome padrão que tem que ser utilizado para identificar o elemento a fim de facilitar a interoperabilidade de sistemas.

**Definição:** indica que informação deve ser registrada no elemento de metadado.

**Obrigatoriedade:** indica a obrigatoriedade da aplicação do elemento. Os valores possíveis são: *obrigatório (O); obrigatório se aplicável (OA); facultativo (F); ou não se aplica (NA).*

**Repetibilidade:** indica se a informação pode ser registrada mais de uma vez para um mesmo documento, volume ou processo/dossiê.

**Regra de preenchimento:** regra que especifica os valores, a codificação ou a lista de autoridades (lista de valores autorizados) convencionados para o preenchimento do elemento.

**Requisito:** os requisitos funcionais relacionados com o elemento de metadado.

**Equivalência:** referências para elementos equivalentes de outros esquemas de metadados.

### Nota a respeito do preenchimento de data/hora

Os elementos de metadados referentes à informação de data e hora deverão ser registrados em conformidade com a ISO 8601:2019 *Date and time - Representations for information interchange.*
