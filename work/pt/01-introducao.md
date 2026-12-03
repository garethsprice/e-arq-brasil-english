<!-- p.10 -->

## Introdução

A elaboração do e-ARQ Brasil foi baseada em documentos similares já publicados no início dos anos 2000, por diferentes instituições europeias e americanas. Na ocasião, o documento base utilizado foi o Modelo de requisitos para a gestão de arquivos eletrônicos – MoReq, publicado em 2001 pelo DLM Forum e Comissão Europeia. A decisão de se elaborar um modelo de requisitos próprio, diferenciado do MoReq, foi em razão da necessidade de se introduzirem procedimentos e conceitos que fossem compreensíveis e adequados à legislação brasileira, bem como à nossa tradição administrativa e arquivística, que se diferencia, em muitos aspectos, do contexto europeu e norte-americano. Além disso, considerou-se necessário apresentar conceitos, métodos e diretrizes, que fundamentassem o planejamento das ações de gestão de documentos, a fim de auxiliar os profissionais em programas e projetos específicos. Outras referências importantes que subsidiaram a primeira versão foram a norma DOD 5015.2-STD – *Design criteria standard for electronic records management software applications* (USA, Department of Defense, 2002), os *Requirements for electronic records management systems: functional requirements* (UK, Public Record Office, 2020), bem como os resultados e publicações do InterPARES Project[^2] e a norma AS ISO 15.489/2002 (STANDARDS AUSTRALIA INTERNATIONAL, 2002).

O e-ARQ Brasil considerou a existência de um importante acervo de documentos digitais que vem sendo tratado por especialistas de diversas áreas, entre as quais arquivologia e tecnologia da informação. O documento partiu da definição dos conceitos de documento arquivístico e documento arquivístico digital, tendo como base os fundamentos da diplomática e da arquivologia, enfatizando os conceitos e a prática de gestão de documentos, para fornecer um conjunto de requisitos que seja amplo, rigoroso e de qualidade.

| **O que é e-ARQ Brasil?** |
|---|
| É uma especificação de requisitos a serem cumpridos pela organização produtora/recebedora de documentos, pelo sistema de gestão arquivística e pelos próprios documentos, a fim de garantir sua confiabilidade e autenticidade, assim como seu acesso, pelo tempo que for necessário.<br><br>Além disso, o e-ARQ Brasil pode ser usado para orientar a identificação de documentos arquivísticos digitais. |

O e-ARQ Brasil estabelece requisitos mínimos para um Sistema Informatizado de Gestão Arquivística de Documentos (SIGAD), independentemente da plataforma tecnológica em que for desenvolvido e/ou implantado.

Os requisitos dirigem-se a todos que fazem uso de sistemas informatizados como parte do seu trabalho rotineiro de produzir, receber, armazenar e acessar documentos arquivísticos. Um SIGAD pode incluir um sistema de protocolo informatizado, entre outras funções da gestão arquivística de documentos.

O e-ARQ Brasil especifica todas as atividades e operações técnicas da gestão arquivística de documentos. Todas essas atividades poderão ser desempenhadas pelo SIGAD, o qual, tendo sido desenvolvido em conformidade com os requisitos aqui apresentados, conferirá credibilidade à produção e à manutenção de documentos arquivísticos.

<!-- p.11 -->

### 1 Objetivos

- Orientar a implantação da gestão arquivística de documentos arquivísticos digitais e não digitais;
- fornecer especificações técnicas e funcionais, além de metadados, para orientar a aquisição e/ou a especificação e desenvolvimento de sistemas informatizados de gestão arquivística de documentos.

### 2 Âmbito e utilização

O e-ARQ Brasil deve ser utilizado para desenvolver um sistema informatizado ou para avaliar um já existente, cuja atividade principal seja a gestão arquivística de documentos.

O e-ARQ Brasil é aplicável aos sistemas que produzem e mantêm somente documentos digitais e aos sistemas que compreendem documentos digitais, não digitais e híbridos. Com relação aos documentos não digitais, o sistema apenas apoia o registro dos metadados desses documentos. No caso dos documentos digitais, o sistema inclui os próprios documentos, ou a referência a documentos digitais externos ao SIGAD, além dos metadados.

Desde que a organização estabeleça um programa de gestão arquivística de documentos, o e-ARQ Brasil é aplicável aos setores público e privado de qualquer esfera e âmbito de atuação, servindo para todos os tipos de documentos arquivísticos. Destina-se, igualmente, aos documentos relativos às atividades-meio e às atividades-fim de um órgão ou entidade e não se restringe a um ramo de atividade específica. Pode ser adotado como padrão ou norma pela administração pública federal, estadual, municipal, dos poderes Executivo, Legislativo e Judiciário, a fim de uniformizar o desenvolvimento e aquisição de sistemas que visem produzir e manter documentos arquivísticos em formato digital.

O e-ARQ Brasil é especialmente dirigido a:
- profissionais da gestão arquivística de documentos: para orientar a execução desses serviços a partir de uma abordagem arquivística;
- profissionais de tecnologia da informação: para orientar o desenvolvimento de um SIGAD em conformidade com os requisitos exigidos;
- auditores: como base para auditoria ou inspeção do SIGAD instalado;
- potenciais usuários de um SIGAD: como apoio na elaboração de edital para apresentação de propostas de fornecimento de *software*;
- potenciais compradores de serviços externos de gestão de documentos: como material auxiliar para a especificação dos serviços a serem comprados;
- instituições acadêmicas e organizações de formação profissional: como um documento de referência e recurso de ensino para a formação em gestão arquivística de documentos.

Todo o conteúdo deste documento está em consonância com a política do Conselho Nacional de Arquivos, que verifica a proteção especial dos documentos de arquivo e, particularmente, a preservação do patrimônio arquivístico digital. As orientações, políticas e especificações contidas neste documento estão alinhadas com a necessidade de garantir que os documentos arquivísticos digitais sejam produzidos e mantidos de forma confiável, autêntica, e permaneçam acessíveis.

O conteúdo deste documento é de domínio público, não havendo restrições à sua reprodução nem à utilização das informações nele contidas. A reprodução pode ser feita em qualquer suporte, sem necessidade de autorização específica, desde que sejam mencionados os créditos ao Conselho Nacional de Arquivos. O uso do material, no todo ou em parte, com fins depreciativos será objeto <!-- p.12 -->de tratamento jurídico por parte do Conselho Nacional de Arquivos, vinculado ao Arquivo Nacional, órgão do Ministério da Justiça e Segurança Pública, detentor dos direitos autorais.

É proibida a utilização do todo ou de parte do conteúdo deste documento para fins comerciais.

### 3 Limites da especificação

O e-ARQ Brasil compreende uma extensa variedade de requisitos para diferentes esferas de atuação, ramos de atividade e tipos de documentos. No entanto, o e-ARQ Brasil sozinho não abrange todos os requisitos necessários para qualquer órgão ou entidade poder criar, manter e dar acesso a documentos digitais. As organizações possuem exigências legais e regulamentares distintas que devem ser levadas em conta ao se adotar este modelo. Cada organização deve considerar as suas atividades, os documentos que produz, bem como o contexto de produção e manutenção do documento e, dependendo da situação, acrescentar requisitos específicos e/ou assegurar que os requisitos listados aqui como facultativos ou altamente desejáveis possam ser classificados como obrigatórios. Além disso, o sucesso da implementação depende de uma série de decisões, que vão exigir a adoção de uma política arquivística abrangente que não se limita, pura e simplesmente, a selecionar um *software* ou adaptar um já existente.

O e-ARQ Brasil, ainda que discorra sobre vários aspectos da gestão arquivística de documentos, deixa a critério de cada organização ou grupo de organizações a decisão de como adotá-lo, isto é, se de forma modular ou completa. Alguns capítulos ou seções de requisitos não são integralmente obrigatórios para apoiar a realização da gestão arquivística dos documentos, ficando sua adoção a critério da organização, de acordo com seu contexto. Cabe ressaltar que o presente documento foi elaborado para profissionais das áreas de administração, de arquivo e de tecnologia da informação, requerendo a interação entre eles para que a implementação seja bem-sucedida.

Por último, observa-se que a gestão arquivística de documentos imagéticos, audiovisuais e sonoros, dentre outros, demandam metadados específicos de gestão e descrição que não estão contemplados por esta norma. Apenas para ilustrar, citam-se os seguintes: a) fotografias: cromia e dimensão expressiva; b) registros sonoros: duração, entrevistador, depoente; c) filmes: cromia, direção e duração; d) mapas: escala métrica etc. Quando o SIGAD contemplar esses documentos, deverão ser implementados metadados específicos para garantir sua incorporação no programa de gestão documental da instituição.

### 4 Normas e outras orientações de referência

#### 4.1 Normas

a. Sobre especificação de requisitos funcionais de segurança:
- ISO/IEC 15408-1:2009 – Evaluation criteria for IT security.

b. Sobre gestão de documentos:
- ABNT NBR ISO 15489-1:2018 – Gestão de documentos de arquivo. Parte 1: Conceitos e princípios.
- ABNT NBR ISO 30300:2016 – Sistema de gestão de documentos de arquivo – Fundamentos e vocabulário.
- ABNT NBR ISO 30301:2016 – Sistema de gestão de documentos de arquivo – Requisitos.
- ABNT NBR ISO 30302:2017 – Sistema de gestão de documentos de arquivo – Diretrizes para implementação.

<!-- p.13 -->

c. Sobre preservação:
- ISO 14721:2012 – Reference model for an open archival information system (OAIS).

d. Sobre metadados:
- ABNT NBR ISO 23081-1:2019 – Metadados para documentos de arquivo – Parte 1: Princípios.
- ABNT NBR ISO 23081-2:2020 – Gerenciamento de metadados para documentos de arquivo – Parte 2: Problemas conceituais e implementação.
- ISO 15836-1:2017 – Information and documentation – the Dublin Core metadata2 element.

#### 4.2 Resoluções do Conselho Nacional de Arquivos

- Resolução do CONARQ n. 1, de 18 de outubro de 1995
Dispõe sobre a necessidade da adoção de planos e/ou códigos de classificação de documentos nos arquivos correntes, que considerem a natureza dos assuntos resultantes de suas atividades e funções.

- Resolução do CONARQ n. 5, de 30 de setembro de 1996
Dispõe sobre a publicação de editais para a eliminação de documentos nos Diários Oficiais da União, Distrito Federal, Estados e Municípios.

- Resolução do CONARQ n. 20, de 16 de julho de 2004
Dispõe sobre a inserção dos documentos digitais em programas de gestão arquivística de documentos dos órgãos e entidades integrantes do Sistema Nacional de Arquivos.

- Resolução do CONARQ n. 24, de 3 de agosto de 2006
Estabelece diretrizes para a transferência e recolhimento de documentos arquivísticos digitais para instituições arquivísticas públicas.

- Resolução do CONARQ n. 36, de 19 de dezembro de 2012
Dispõe sobre a adoção das diretrizes para a gestão arquivística do correio eletrônico corporativo pelos órgãos e entidades integrantes do Sistema Nacional de Arquivos (SINAR).

- Resolução do CONARQ n. 37, de 19 de abril de 2012
Aprova diretrizes para a presunção de autenticidade de documentos arquivísticos digitais.

- Resolução do CONARQ n. 39, de 29 de abril de 2014
Estabelece diretrizes para a implementação de repositórios digitais confiáveis para a transferência e recolhimento de documentos arquivísticos digitais para instituições arquivísticas dos órgãos e entidades integrantes do Sistema Nacional de Arquivos (SINAR). [Com a nova redação dada pela Resolução n. 43, de 4 de setembro de 2015]

- Resolução do CONARQ n. 40, de 9 de dezembro de 2014
Dispõe sobre os procedimentos para a eliminação de documentos no âmbito dos órgãos e entidades integrantes do Sistema Nacional de Arquivos (SINAR).

- Resolução do CONARQ n. 45, de 14 de fevereiro de 2020
Trata de diretrizes para elaboração e uso dos instrumentos técnicos de gestão de documentos pelos órgãos e entidades integrantes do Sistema Nacional de Arquivos (SINAR).

<!-- p.14 -->

#### 4.3 Normas e modelos de requisitos para sistemas informatizados de gestão arquivística de documentos

- Design criteria standard for electronic records management software applications: DOD 5015.2-STD, 2002.
- MoReq – Modelo de requisitos para a gestão de arquivos eletrônicos, 2002.
- MoReq 2010 – Modular Requirements for Records Systems, 2011.
- Requirements for electronic records management systems: functional requirements, United Kingdom, 2002.

#### 4.4 Padrões, modelos e esquemas de metadados

- e-Government Metadata Standard – e-GMS, United Kingdom, v. 3.0, 2004.
- Metainformação para Interoperabilidade de Portugal – MIP, Lisboa, 2006.
- MoReq 2 – Model requirements for the management of electronic records update and extension, 2007.
- Padrão de Metadados do Governo Eletrônico – e-PMG, Brasil, versão 1.1, 2014.
- PREMIS Data Dictionary for Preservation Metadata – version 3, 2015.

#### 4.5 Orientações para gestão e preservação de documentos digitais

- Directrices para la preservación del patrimonio digital, UNESCO, 2002.
- Documentos de arquivo electrónico: manual para arquivistas, ICA, Estudo n. 16, 2005.
- Electronic Records Management Initiative. Disponível em: http://www.archives.gov/ records-mgmt/initiatives/erm-overview.html.
- InterPARES Project. Disponível em: http://www.interpares.org.
- Management, appraisal and preservation of electronic records guidelines. The National Archives, UK.

### 5 Organização da especificação

O e-ARQ Brasil está dividido em duas partes. A Parte I, *Gestão arquivística de documentos*, pretende fornecer um arcabouço teórico e conceitual para que cada órgão ou entidade possa desenvolver um programa de gestão arquivística de documentos. A Parte II, *Especificação de requisitos para sistemas informatizados de gestão arquivística de documentos*, descreve os requisitos necessários para desenvolver o SIGAD.

A Parte I contém nove capítulos, alguns divididos em seções, e trata da política arquivística, do planejamento e da implantação do programa de gestão arquivística de documentos, dos procedimentos e controles do SIGAD e dos instrumentos utilizados na gestão de documentos.

A Parte II está organizada em requisitos funcionais, requisitos não funcionais, metadados, glossário e referências.

Requisitos funcionais são aqueles que especificam uma função que o sistema deve ser capaz de realizar sob o ponto de vista do usuário final. No e-ARQ Brasil, os requisitos funcionais compreendem oito capítulos, divididos em seções, e tratam de organização de documentos (incluindo o plano de classificação), captura, avaliação (incluindo a destinação), recuperação da informação, elaboração de documentos, tramitação, segurança e preservação.

<!-- p.15 -->

Requisitos não funcionais são aqueles que não estão diretamente relacionados à funcionalidade do sistema, mas que são relevantes para a sua implementação. Dessa forma, ressalta-se que, quando da implantação de um SIGAD, é necessário verificar e observar o cumprimento desses requisitos, considerando os contextos jurídico, administrativo e tecnológico de cada instituição de maneira a cumprir com os requisitos desta especificação. No e-ARQ Brasil, os requisitos não funcionais compreendem sete capítulos, e tratam de armazenamento, funções administrativas, conformidade com a legislação e regulamentações, usabilidade, interoperabilidade, disponibilidade, desempenho e escalabilidade.

Cada seção compreende um preâmbulo e a relação dos requisitos correspondentes àquela seção. Os requisitos são apresentados em quadros numerados com o enunciado correspondente e a classificação dos níveis de obrigatoriedade.

O esquema de metadados apresenta elementos relacionados a documento, classe, componente digital, eventos de gestão do ciclo de vida, eventos de gestão do processo, eventos de gerenciamento da classe, eventos de preservação e agente.

### Obrigatoriedade dos requisitos

Os requisitos foram classificados em obrigatórios, altamente desejáveis e facultativos, de acordo com o grau maior ou menor de exigência para que o SIGAD possa desempenhar suas funções.

No e-ARQ Brasil, os requisitos foram considerados:

**(O)** obrigatórios quando indicados pela frase: “O SIGAD **tem que**...”

**(AD)** altamente desejáveis quando indicados pela frase: “É **altamente desejável** que o SIGAD ...”

**(F)** facultativos quando indicados pela frase: “O SIGAD **pode**...”

**TEM** = o requisito é imprescindível.

**ALTAMENTE DESEJÁVEL** = podem existir razões válidas em circunstâncias particulares para ignorar um determinado item, mas a totalidade das implicações deve ser cuidadosamente examinada antes de se escolher uma proposta diferente.

**PODE** = o requisito é opcional.

Tanto para os requisitos considerados altamente desejáveis como para os requisitos facultativos, é preciso observar que uma implementação que não inclua determinado item altamente desejável ou facultativo deve estar preparada para interoperar com uma outra implementação que inclui o item, mesmo tendo funcionalidade reduzida. De forma inversa, uma implementação que inclua um item altamente desejável ou facultativo deve estar preparada para interoperar com uma outra implementação que não inclui o item.

Alguns capítulos ou seções são integralmente opcionais, e a decisão pela adoção daquele conjunto de requisitos como um todo dependerá do contexto da organização, de necessidades identificadas e de controles e procedimentos adotados. Esses casos são apontados nos respectivos preâmbulos.

### Obrigatoriedade dos metadados

Os metadados apresentados neste documento também foram classificados de acordo com o grau maior ou menor de exigência para apoiar as funcionalidades do SIGAD.

Cada elemento de metadado é classificado como:

**(O)** obrigatório

**(OA)** obrigatório, se aplicável

<!-- p.16 -->

**(F)** facultativo

**Obrigatório** = o elemento deve, obrigatoriamente, estar presente.

**Obrigatório, se aplicável** = o elemento pode ser aplicável ou não, porém, se aplicável, sua presença é obrigatória.

**Facultativo** = os elementos facultativos estão relacionados à implementação do SIGAD e cabe à instituição decidir ou não pelo seu uso. O grau facultativo pode tornar-se obrigatório para determinada instituição, dependendo de suas necessidades específicas.

[^2]: International Research on Permanent Authentic Records in Electronic Systems. Disponível em: http://www.interpares.org. Acesso em: 30 mar. 2018.
