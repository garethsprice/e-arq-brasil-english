## Requisitos funcionais (continuação)

<!-- p.67 -->

### 4 Pesquisa, localização e apresentação dos documentos

Um SIGAD precisa prover funcionalidades para pesquisa, localização e apresentação dos documentos arquivísticos com o objetivo de permitir o acesso a eles.

Todas essas funcionalidades têm de ser submetidas aos controles de acesso descritos no capítulo 7 – Segurança.

#### 4.1 Aspectos gerais

{req:4.1.1|O} Um SIGAD tem que fornecer facilidades para pesquisa, localização e apresentação dos documentos.

{req:4.1.2|AD} É altamente desejável que um SIGAD forneça outras formas de interface de pesquisa, localização e apresentação opcionais via ambiente web.

{req:4.1.3|AD} É altamente desejável que um SIGAD preveja a navegação gráfica no plano de classificação, a navegação direta de uma classe para os documentos arquivísticos produzidos nesta classe e a seleção, recuperação e apresentação direta dos documentos arquivísticos e de seus conteúdos por meio desse mecanismo.

<!-- p.68 -->

#### 4.2 Pesquisa e localização

A pesquisa é o processo de identificação de documentos arquivísticos por meio de parâmetros definidos pelo usuário com o objetivo de confirmar, localizar e recuperar esses documentos, bem como seus respectivos metadados.

{req:4.2.1|O} Um SIGAD tem que fornecer uma série flexível de funções que atuem sobre os metadados relacionados com os diversos níveis de agregação (documento, unidade de arquivamento e classe) e sobre os conteúdos dos documentos arquivísticos por meio de parâmetros definidos pelo usuário, com o objetivo de localizar e acessar os documentos e/ou metadados, seja individualmente ou reunidos em grupo.

{req:4.2.2|O} Um SIGAD tem que executar pesquisa de forma integrada, isto é, apresentar todos os documentos e dossiês/processos, sejam eles digitais, híbridos ou não digitais, que satisfaçam aos parâmetros da pesquisa.

{req:4.2.3|O} Um SIGAD tem que permitir que todos os metadados de gestão[^40] de um documento ou dossiê/processo possam ser pesquisados.

{req:4.2.4|AD} É altamente desejável que um SIGAD permita que o conteúdo dos documentos em forma de texto possa ser pesquisado.

{req:4.2.5|O} Um SIGAD tem que permitir que um documento ou dossiê/processo possa ser recuperado por meio de um número identificador.

{req:4.2.6|O} Um SIGAD tem que permitir que um documento ou dossiê/processo possa ser recuperado por meio de todas as formas de identificação implementadas, incluindo, no mínimo:
- identificador;
- título;
- assunto;
- datas;
- interessado;
- autor/redator /originador;
- classificação de acordo com plano ou código de classificação.

{req:4.2.7|AD} É altamente desejável que um SIGAD forneça uma interface que possibilite a pesquisa combinada de metadados e de conteúdo do documento por meio dos operadores *booleanos* “e”, “ou” e “não”.

{req:4.2.8|AD} É altamente desejável que um SIGAD permita que os termos utilizados na pesquisa possam ser qualificados, especificando-se um metadado ou o conteúdo do documento como fonte de busca.

{req:4.2.9|F} Um SIGAD pode permitir o uso de períodos típicos de pedidos de pesquisa nos campos de data, como, por exemplo, “semana anterior”, “mês corrente”.

{req:4.2.10|AD} É altamente desejável que um SIGAD permita a utilização de caracteres curinga e de truncamento à direita para pesquisa de metadados. \
*Por exemplo, o argumento de pesquisa “Bra\*il“ pode recuperar “Brasil“ e “Brazil“, e o argumento de pesquisa “Arq\*” pode recuperar “Arquivo”, “Arquivística”.*

<!-- p.69 -->

{req:4.2.11|AD} É altamente desejável que um SIGAD permita a utilização de caracteres curinga e de truncamento à direita para pesquisa no conteúdo do documento.

{req:4.2.12|AD} É altamente desejável que um SIGAD proporcione pesquisa por proximidade, isto é, que uma palavra apareça no conteúdo do documento a uma distância máxima de outra.

{req:4.2.13|AD} É altamente desejável que um SIGAD permita que os usuários armazenem pesquisas para reutilização posterior.

{req:4.2.14|AD} É altamente desejável que um SIGAD permita que os usuários refinem pesquisas já realizadas.

{req:4.2.15|AD} Quando o órgão ou entidade utilizar tesauros ou vocabulário controlado, é altamente desejável que um SIGAD seja capaz de realizar pesquisa dos documentos e dossiês/processos por meio da navegação nesses instrumentos.

{req:4.2.16|AD} É altamente desejável que um SIGAD permita a pesquisa de termos já em desuso, fazendo relação com os termos atualizados, com o apoio de um tesauro ou vocabulário controlado, caso existam.

{req:4.2.17|AD} É altamente desejável que um SIGAD permita que usuários autorizados configurem e alterem os campos *default* de pesquisa de forma a definir metadados como campos de pesquisa.

{req:4.2.18|O} Um SIGAD tem que permitir a pesquisa e recuperação de uma unidade de arquivamento completa e exibir a lista de todos os documentos que a compõem, como uma unidade e num único processo de recuperação.

{req:4.2.19|O} Um SIGAD tem que limitar o acesso a qualquer informação (metadado ou conteúdo de um documento arquivístico) se restrições de acesso e questões de segurança assim determinarem.

<!-- p.70 -->

#### 4.3 Apresentação: visualização, impressão, emissão de som

Um SIGAD pode conter documentos arquivísticos com os mais diversos formatos e estruturas, e deve ter a capacidade de apresentar esses documentos ao usuário sem adulterá-los, seja exibindo-os na tela do computador, imprimindo ou emitindo som.

O SIGAD deve ter a capacidade de operar/executar os programas (*software*) adicionais necessários e a configuração adequada, como, por exemplo, *plug-in* e configuração de navegador.

{req:4.3.1|O} Um SIGAD tem que apresentar o resultado da pesquisa como uma lista de documentos e dossiês/processos digitais, não digitais ou híbridos que cumpram os parâmetros da consulta e deve notificar o usuário se o resultado for nulo.

{req:4.3.2|F} Quando o resultado de uma pesquisa for nulo, o SIGAD pode sugerir outros parâmetros aproximados que possam ser satisfeitos. \
*Por exemplo:* \
*Pesquisa inicial com o parâmetro “Arquivo Naiconal”.* \
*O SIGAD apresenta a seguinte mensagem: Você não quis dizer “Arquivo Nacional”?*

{req:4.3.3|O} Após apresentar o resultado da pesquisa, um SIGAD tem que oferecer ao usuário as opções:
- visualizar os documentos e dossiês/processos resultantes da pesquisa;
- redefinir os parâmetros de pesquisa e fazer nova consulta.

{req:4.3.4|AD} É altamente desejável que um SIGAD permita que os documentos e dossiês/processos apresentados em uma lista de resultados sejam selecionados e, em seguida, abertos por meio de um clique ou toque de tela ou acionamento de tecla.

{req:4.3.5|AD} É altamente desejável que um SIGAD permita a configuração do formato da lista de resultados de pesquisa pelo usuário ou administrador, incluindo recursos e funções como:
- seleção da ordem em que os resultados de pesquisa são apresentados;
- determinação do número de resultados de pesquisa exibidos em cada tela;
- estabelecimento do número máximo de resultados para uma pesquisa;
- armazenamento dos resultados de uma pesquisa;
- definição dos metadados a serem exibidos nas listas de resultados de pesquisa.

{req:4.3.6|AD} É altamente desejável que um SIGAD forneça recursos que permitam ao usuário “navegar” para o nível de agregação imediatamente superior ou inferior, como, por exemplo:
- de um documento para a unidade de arquivamento em que está incluído;
- de uma unidade de arquivamento para os documentos nela incluídos;
- de uma unidade de arquivamento para a respectiva classe;
- de uma classe para as unidades de arquivamento a ela relacionadas.

{req:4.3.7|O} Um SIGAD tem que ser capaz de apresentar o conteúdo de todos os documentos arquivísticos digitais definidos pelo programa de gestão de documentos, de forma que:
- preserve as características de exibição visual e de formato apresentados pela aplicação geradora;
- exiba todos os componentes do documento digital em conjunto, como uma unidade.
*No caso de necessidade de captura de documentos em formatos de arquivo não previstos no programa de gestão de documentos, o SIGAD tem que permitir o* download *do documento para que possa ser visualizado em outro ambiente.*

<!-- p.71 -->

{req:4.3.8|O} Em caso do SIGAD imprimir os documentos, tem que manter a forma documental apresentada pelas aplicações geradoras. \
*No caso de necessidade de captura de documentos em formatos de arquivo não previstos no programa de gestão de documentos, o SIGAD tem que permitir o* download *do documento para que possa ser visualizado em outro ambiente.*

{req:4.3.9|AD} É altamente desejável que o SIGAD seja capaz de exibir/reproduzir o conteúdo de documentos que incluam imagem fixa, imagem em movimento e som.

{req:4.3.10|F} Um SIGAD pode possibilitar a definição dos metadados a serem impressos.

{req:4.3.11|O} Um SIGAD tem que ser capaz de exibir em tela todos os metadados associados aos documentos e dossiês/processos resultantes de uma pesquisa.

{req:4.3.12|O} Um SIGAD tem que permitir a impressão de uma lista dos documentos e dossiês/processos resultantes de uma pesquisa.

{req:4.3.13|O} Um SIGAD tem que permitir a impressão de uma lista dos documentos que compõem um dossiê/processo.

{req:4.3.14|AD} É altamente desejável que um SIGAD permita que os metadados exibidos nas listas a que se referem os requisitos 4.3.12 e 4.3.13 possam ser definidos pelo usuário.

{req:4.3.15|O} Um SIGAD tem que permitir que todos os documentos de um dossiê/processo sejam impressos em uma ou mais operações.

{req:4.3.16|O} Um SIGAD tem que ter mecanismos destinados a exportar, para fins de reprodução, documentos que não possam ser impressos, tais como documentos sonoros, vídeos e multimídia.

{req:4.3.17|AD} É altamente desejável que um SIGAD seja capaz de apresentar os documentos arquivísticos em outros formatos além do nativo, tais como:
- formato *.xml* adequado para publicação;
- formato *.html* adequado para publicação;
- formato aprovado por organismos padronizadores na sua esfera de competência.
*No que se refere à interoperabilidade com outros sistemas, ver capítulo 13 – Interoperabilidade.*

{req:4.3.18|O} Um SIGAD tem que ser capaz de realizar pesquisa e exibição de documentos e dossiês/processos, simultaneamente, para diversos usuários.

{req:4.3.19|AD} É altamente desejável que um SIGAD permita ao administrador determinar que todas as cópias em papel de documentos e dossiês/processos sejam impressas junto com metadados pré-selecionados.

<!-- p.72 -->

### 5 Elaboração de documentos

Os requisitos deste capítulo referem-se a funcionalidades que apoiam a elaboração de documentos, ou seja, a redação e a configuração destes documentos, bem como a formação de dossiês/ processos.

É facultativo que um SIGAD apoie a elaboração de documentos. Assim, a adoção e a obrigatoriedade dos requisitos apontados neste capítulo devem ser atendidas quando, e somente quando, um SIGAD apoiar a elaboração de documentos.

#### 5.1 Procedimentos gerais

{req:5.1.1|F} Um SIGAD pode automatizar a produção de documentos por meio da exibição de formulários e modelos predefinidos pelo programa de gestão arquivística de documentos.

{req:5.1.2|F} Um SIGAD pode vincular à automatização da produção de documentos:
- numeração automática por espécie documental;
- classificação arquivística;
- marcação de sigilo legal;
- autuação de processo;
- outras.

#### 5.2 Gerenciamento dos dossiês/processos

Esses requisitos referem-se ao gerenciamento dos documentos arquivísticos no que diz respeito a controles de abertura e encerramento de dossiês/processos e seus respectivos volumes, e à inclusão de novos documentos nesses dossiês/processos e seus volumes.

{req:5.2.1|O} Um SIGAD tem que registrar nos metadados as datas de abertura e de encerramento do dossiê/processo. \
*Essa data pode servir de parâmetro para aplicação dos prazos de guarda e destinação do dossiê/processo.*

{req:5.2.2|O} Um SIGAD tem que emitir um aviso caso o usuário anexe um documento que já tenha sido anexado no mesmo dossiê/processo.

{req:5.2.3|O} Um SIGAD tem que permitir que um dossiê/processo seja encerrado por meio de procedimentos regulamentares e somente por usuários autorizados.

{req:5.2.4|O} Um SIGAD tem que permitir a consulta aos dossiês/processos já encerrados por usuários autorizados.

{req:5.2.5|O} Um SIGAD tem que impedir o acréscimo de novos documentos a dossiês/processos já encerrados. \
*Dossiês/processos encerrados devem ser reabertos para receber novos documentos*.

{req:5.2.6|O} Um SIGAD tem que garantir sempre a integridade da relação hierárquica entre classe, dossiê/processo, volume e documento, independentemente de atividades de manutenção, ações do usuário ou falha de componentes do SIGAD. \
*Em hipótese alguma pode o SIGAD permitir que uma ação do usuário ou falha do SIGAD* dê origem a inconsistência em sua base de dados.

<!-- p.73 -->

#### 5.3 Requisitos adicionais para o gerenciamento de processos

A formação e manutenção de processos no setor público obedecem a regras específicas, que os diferenciam dos dossiês e apoiam a preservação de sua autenticidade. O detalhamento dessas regras está previsto em normas e legislação específica, que deverão ser respeitadas pelo órgão ou entidade, de acordo com sua esfera e âmbito de atuação.

Esta seção inclui requisitos específicos para a gestão dos processos, aplicáveis caso o SIGAD capture esse tipo de documento.

{req:5.3.1|O} Um SIGAD tem que prever a formação/autuação de processos,[^41] por usuário autorizado conforme estabelecido em legislação específica.

{req:5.3.2|AD} É altamente desejável que um SIGAD preveja funcionalidades para apoiar a identificação de processos relativos à mesma ação ou interessado, e emita um aviso. \
*Essa funcionalidade pode ser utilizada sob demanda do usuário, para identificar a existência de processos específicos, ou para apoiar controles/restrições do sistema na execução de atividade específica, como, por exemplo, juntada de processos por anexação.*

{req:5.3.3|O} Um SIGAD tem que prever que os documentos integrantes do processo digital recebam numeração sequencial sem falhas, não se admitindo que documentos diferentes recebam a mesma numeração.

{req:5.3.4|O} Um SIGAD tem que impedir a renumeração dos documentos integrantes de um processo digital. \
*Este requisito tem por objetivo impedir a exclusão não autorizada de documentos de um processo. Casos especiais que autorizem a renumeração, como no caso dos documentos do processo acessório na juntada por anexação, devem obedecer à legislação específica na devida esfera e âmbito de competência.*

{req:5.3.5|O} Um SIGAD tem que prever procedimentos para juntada de processos segundo a legislação específica na devida esfera e âmbito de competência. A juntada pode ser por *anexação*[^42] ou *apensação*.[^43] \
Este procedimento deve ser registrado nos metadados do processo.

{req:5.3.6|O} Um SIGAD tem que prever procedimentos para desapensação de processos segundo a legislação específica na devida esfera e âmbito de competência. \
Esse procedimento deve ser registrado nos metadados do processo.

{req:5.3.7|O} Um SIGAD tem que prever procedimentos para desentranhamento de documentos integrantes de um processo, segundo norma específica na devida esfera e âmbito de competência. \
Esse procedimento deve ser registrado nos metadados do processo.

<!-- p.74 -->

{req:5.3.8|O} Um SIGAD tem que prever procedimentos para desmembramento de documentos integrantes de um processo, segundo norma específica na devida esfera e âmbito de competência. \
Esse procedimento deve ser registrado nos metadados do processo.

{req:5.3.9|O} Um SIGAD tem que prever o encerramento[^44] dos processos incluídos seus volumes e metadados.

{req:5.3.10|O} Um SIGAD tem que prever o desarquivamento para reativação dos processos, por usuário autorizado e obedecendo a procedimentos legais e administrativos. \
*Para manter a integridade do processo, somente o último volume receberá novos documentos ou peças.*

#### 5.4 Volumes: abertura, encerramento e metadados

Em alguns casos os dossiês/processos são compartimentados em volumes ou partes, de acordo com normas e instruções estabelecidas. Essa divisão não se baseia no conteúdo intelectual dos dossiês/processos, mas em outros critérios, como dimensão, número de documentos, períodos de tempo etc. A prática tem como objetivo facilitar o gerenciamento físico dos dossiês/processos.

Os requisitos desta seção referem-se à utilização de volumes para subdividir dossiês/processos.

{req:5.4.1|AD} É altamente desejável que um SIGAD seja capaz de gerenciar volumes para subdividir dossiês/processos, fazendo a distinção entre dossiês/processos e volumes.

{req:5.4.2|AD} É altamente desejável que um SIGAD permita a associação de metadados aos volumes e restrinja a inclusão e alteração desses metadados apenas a usuários autorizados.

{req:5.4.3|O} Um SIGAD tem que permitir que um volume herde, automaticamente, do dossiê/processo ao qual pertence, alguns metadados predefinidos, como, por exemplo, classes e temporalidade.

{req:5.4.4|O} Um SIGAD tem que permitir a abertura de volumes para qualquer dossiê/processo que não esteja encerrado.

{req:5.4.5|AD} É altamente desejável que um SIGAD permita o registro de metadados correspondentes às datas de abertura e encerramento de volumes.

{req:5.4.6|O} Um SIGAD tem que assegurar que um volume conterá somente documentos. Não é permitido que um volume contenha outro volume ou outro dossiê/processo. \
*Em caso de juntada por anexação de processo a processo, o sistema deverá encerrar o último volume do processo principal e, na sequência, incluir cada um dos volumes do processo anexado.*

{req:5.4.7|O} Um SIGAD tem que permitir que um volume seja encerrado por meio de procedimentos regulamentares e apenas por usuários autorizados.

<!-- p.75 -->

{req:5.4.8|O} Um SIGAD tem que assegurar que, ao ser aberto um novo volume, o precedente seja automaticamente encerrado. \
*Apenas o volume produzido mais recentemente pode estar aberto; os demais volumes existentes no dossiê/processo têm que estar encerrados.*

{req:5.4.9|O} Um SIGAD tem que impedir a reabertura, para acréscimo de documentos, de um volume já encerrado.

#### 5.5 Gerenciamento de documentos e processos/dossiês arquivísticos não digitais e híbridos

O arquivo de uma organização pode conter documentos ou dossiês/processos digitais e não digitais. É altamente desejável que um SIGAD registre os documentos ou dossiês/processos não digitais, que devem ser classificados com base no mesmo plano de classificação usado para os digitais, e ainda possibilitar a gestão de documentos ou dossiês/processos híbridos. Os documentos ou dossiês/processos híbridos são formados por uma parte digital e outra não digital.

{req:5.5.1|O} Um SIGAD tem que capturar documentos ou dossiês/processos não digitais e gerenciá-los da mesma forma que os digitais. \
*Para o conceito de captura, ver capítulo 2.*

{req:5.5.2|O} Um SIGAD tem que ser capaz de gerenciar a parte não digital e a parte digital integrantes de dossiês/processos híbridos, associando-as com o mesmo número identificador atribuído pelo sistema e o mesmo título, além de indicar que se trata de um documento arquivístico híbrido.

{req:5.5.3|O} Um SIGAD tem que permitir que um conjunto específico de metadados seja configurado para os documentos ou dossiês/processos não digitais e incluir informações sobre o local de arquivamento.

{req:5.5.4|O} Um SIGAD tem que dispor de mecanismos para acompanhar a movimentação do documento arquivístico não digital, de forma que fique evidente para o usuário a localização atual do documento.

{req:5.5.5|O} Um SIGAD tem que ser capaz de oferecer ao usuário funcionalidades para solicitar ou reservar a consulta a um documento arquivístico não digital, enviando uma mensagem para o detentor atual do documento ou para o administrador.

{req:5.5.6|F} Um SIGAD pode incluir mecanismos de impressão e reconhecimento de códigos de barras para automatizar a introdução de dados e acompanhar a movimentação de documentos ou dossiês/processos não digitais.

{req:5.5.7|O} Um SIGAD tem que assegurar que a recuperação de um documento ou dossiê/processo híbrido permita, igualmente, a recuperação dos metadados da parte digital e da não digital.

{req:5.5.8|O} Sempre que os documentos ou dossiês/processos híbridos estiverem classificados quanto ao grau de sigilo, um SIGAD tem que garantir que a parte não digital e a parte digital correspondente recebam a mesma classificação de sigilo.

{req:5.5.9|O} Um SIGAD tem que poder registrar na trilha de auditoria todas as alterações efetuadas nos metadados dos documentos ou dossiês/processos não digitais e híbridos.

<!-- p.76 -->

### 6 Tramitação e fluxo de trabalho

Os requisitos deste capítulo tratam apenas dos casos em que o SIGAD inclui recursos de automação de fluxo de trabalho (*workflow*). Assim, esse conjunto de requisitos como um todo é facultativo e a adoção e a obrigatoriedade apontadas neste capítulo devem ser seguidas quando, e somente quando, um SIGAD apoiar a automação de fluxo de trabalho.

Os requisitos abrangem funções para controle do fluxo de trabalho e atribuição de metadados para registro da tramitação dos documentos, incluindo-se o *status* do documento (minuta, original ou cópia).

Os recursos de um SIGAD para controle do fluxo de trabalho podem compreender:
- tramitação do documento antes do seu registro/captura ou
- tramitação após seu registro/captura.

Há que ressaltar que fluxo de trabalho não é a mesma coisa que tramitação de documentos controlada pelo sistema de protocolo, o qual realiza registro e autuação para formação de processos. O fluxo de trabalho tem uma amplitude maior, podendo incluir a produção e o trâmite de documentos, mas não os procedimentos de controle de protocolo.

As tecnologias de fluxo de trabalho transferem documentos digitais entre participantes sob o controle automatizado de um programa. São geralmente usadas para:
- gestão de processos ou tarefas, tais como registro e destinação de documentos e dossiês/processos;
- verificação e aprovação de documentos ou dossiês/processos antes do registro;
- encaminhamento de documentos ou dossiês/processos, de forma controlada, de um usuário para outro, com a identificação das ações a serem realizadas, como: “verificar documento” e “aprovar nova versão”;
- comunicação aos usuários sobre a disponibilidade de um documento arquivístico;
- distribuição de documentos ou dossiês/processos;
- publicação de documentos ou dossiês/processos na web.

Um participante de um fluxo de trabalho pode ser um indivíduo específico, um grupo de trabalho ou mesmo um *software*. Um participante é o responsável pela realização de uma tarefa estabelecida ao longo de um fluxo de trabalho predefinido. Caso o participante seja um indivíduo, a tarefa é direcionada a um usuário com uma identificação específica. Se o participante for um grupo de trabalho, a tarefa é dirigida ao grupo (formado por vários usuários, cada um com sua identificação no SIGAD). A tarefa tem que ser distribuída entre os usuários do grupo, e, após ser cumprida por um membro desse grupo, o documento segue o fluxo previsto. Quando o participante é um *software,* a tarefa é direcionada a uma função de programa, que a realiza automaticamente e reencaminha o documento ao fluxo previsto.

<!-- p.77 -->

#### 6.1 Controle do fluxo de trabalho

{req:6.1.1|O} Um recurso de fluxo de trabalho de um SIGAD tem que fornecer os passos necessários para o cumprimento de trâmites preestabelecidos ou aleatórios. Nesse caso, cada passo significa o deslocamento de um documento ou dossiê/processo de um participante para outro, a fim de serem objeto de ações.

{req:6.1.2|O} Um SIGAD tem que ter capacidade, sem limitações, de estabelecer o número necessário de trâmites nos fluxos de trabalho.

{req:6.1.3|O} O fluxo de trabalho de um SIGAD tem que disponibilizar uma função para *avisar* um participante do fluxo de que um documento lhe foi enviado, especificando a ação necessária.

{req:6.1.4|AD} É altamente desejável que o fluxo de trabalho de um SIGAD permita o uso do correio eletrônico, para que um usuário possa informar a outros usuários sobre documentos que requeiram sua atenção. \
*Esse requisito requer a integração com um sistema de correio eletrônico existente.*

{req:6.1.5|O} O recurso de fluxo de trabalho de um SIGAD tem que permitir que fluxos de trabalho pré-programados sejam definidos, alterados e mantidos exclusivamente por usuário autorizado.

{req:6.1.6|AD} É altamente desejável que o administrador possa autorizar usuários individuais a redistribuir tarefas ou ações de um fluxo de trabalho a um usuário ou grupo diferente do previsto. \
*Um usuário pode precisar enviar um documento a outro usuário, devido ao seu conteúdo específico ou caso o usuário responsável se encontre em licença.*

{req:6.1.7|O} Um recurso de fluxo de trabalho de um SIGAD tem que registrar na trilha de auditoria todas as alterações ocorridas neste fluxo.

{req:6.1.8|O} Um recurso de fluxo de trabalho de um SIGAD tem que registrar a tramitação de um documento a fim de que os usuários possam conhecer a situação de cada documento no fluxo.

{req:6.1.9|AD} É altamente desejável que um recurso de fluxo de trabalho de um SIGAD gerencie os documentos em filas de espera que possam ser examinadas e controladas por usuário autorizado.

{req:6.1.10|AD} É altamente desejável que um recurso de fluxo de trabalho de um SIGAD tenha a capacidade de deixar que os usuários visualizem a fila de espera de trabalhos a eles destinados e selecionem os itens a serem trabalhados.

{req:6.1.11|AD} É altamente desejável que um recurso de fluxo de trabalho de um SIGAD forneça fluxos condicionais de acordo com os dados de entrada do usuário ou a partir dos dados do SIGAD. \
*Os fluxos que remetem o documento a um dos participantes dependem de uma condição determinada por um deles. Por exemplo, um fluxo pode levar um documento a um participante ou a outro, conforme os dados de entrada do participante anterior; ou a definição do fluxo pode depender de um valor calculado pelo sistema.*

{req:6.1.12|O} Um recurso de fluxo de trabalho de um SIGAD tem que fornecer um histórico de movimentação dos documentos. \
*O histórico de movimentação corresponde a um conjunto de metadados de datas de entrada e saída, nomes de responsáveis, título do documento, providências etc.*

<!-- p.78 -->

{req:6.1.13|F} Um recurso de fluxo de trabalho de um SIGAD pode permitir que usuários autorizados interrompam ou suspendam temporariamente um fluxo com o objetivo de executar outro trabalho. \
*O fluxo só prosseguirá com a autorização do usuário.*

{req:6.1.14|O} Um recurso de fluxo de trabalho de um SIGAD tem que incluir processamento condicional, isto é, permitir que um fluxo de trabalho seja suspenso para aguardar a chegada de um documento e prossiga *automaticamente* quando este for recebido.

{req:6.1.15|AD} É altamente desejável que um recurso de fluxo de trabalho de um SIGAD possa associar limites de tempo a trâmites e/ou procedimentos individuais em cada fluxo e comunicar os itens que expiraram de acordo com esses limites.

{req:6.1.16|O} Um recurso de fluxo de trabalho de um SIGAD tem que reconhecer indivíduos e grupos de trabalho como participantes.

{req:6.1.17|AD} Sempre que o participante for um grupo de trabalho, é altamente desejável que um recurso de fluxo de trabalho de um SIGAD preveja a forma de distribuição dos documentos entre os membros do grupo. Essa distribuição pode ser de duas formas:
- de acordo com uma sequência circular predefinida, o SIGAD envia o próximo documento independentemente da conclusão da tarefa anterior; ou
- à medida que cada membro conclui a tarefa, o SIGAD lhe envia o próximo documento da fila do grupo.

{req:6.1.18|AD} É altamente desejável que um recurso de fluxo de trabalho de um SIGAD permita que a captura de documentos desencadeie, automaticamente, fluxos de trabalho.

{req:6.1.19|O} Um recurso de fluxo de trabalho de um SIGAD tem que fornecer meios de elaboração de relatórios completos para permitir que gestores monitorem a tramitação dos documentos e o desempenho dos participantes.

{req:6.1.20|O} Um recurso de fluxo de trabalho de um SIGAD tem que registrar a tramitação de um documento em seus metadados. Os metadados referentes à tramitação devem registrar data e hora de envio e recebimento, e a identificação do usuário.

{req:6.1.21|AD} É altamente desejável que um SIGAD mantenha versões dos fluxos alterados e estabeleça vínculos entre os documentos já processados ou em processamento nos fluxos alterados.

{req:6.1.22|O} O SIGAD tem que assegurar que qualquer modificação nos atributos dos fluxos leve em conta os documentos a ele vinculados.

<!-- p.79 -->

#### 6.2 Controle de versões e do status do documento

Um SIGAD tem que ser capaz de, por meio de seu recurso de fluxo de trabalho, estabelecer o status do documento, isto é, se é uma minuta, original ou cópia. No caso dos documentos digitais, esse status é estabelecido de acordo com a rota do documento no SIGAD. Assim, por exemplo:
- um documento criado no espaço individual ou do grupo, mas não transmitido, é uma minuta;
- um documento transmitido do espaço individual ou do grupo para o espaço geral, onde não pode mais ser alterado, e deste para fora da instituição, será sempre recebido como um original e armazenado no espaço de origem (individual, do grupo ou gerencial) como uma última minuta. Isso porque a transmissão acrescenta metadados ao documento (como data e hora da transmissão) que o tornam mais completo;
- um documento enviado do espaço individual para o do grupo, para receber comentários, é uma minuta, que deve ter seu número de versões devidamente controlado;
- quando um usuário autorizado recupera um documento do espaço geral e o armazena em seu próprio espaço, ele cria uma cópia. O mesmo acontece nos casos em que o usuário reencaminha um documento para outro usuário.

{req:6.2.1|O} Um recurso de fluxo de trabalho de um SIGAD tem que ser capaz de registrar o status de transmissão do documento, ou seja, se é minuta, original ou cópia.

{req:6.2.2|O} Um SIGAD tem que manter o identificador único do documento, e controlar as diversas versões deste documento.

[^40]: Os metadados de gestão são aqueles que apoiam a gestão arquivística do documento, tais como temporalidade e destinação prevista, código de classificação, entre outros.

[^41]: Ver Glossário.

[^42]: Juntada por anexação é a união definitiva e irreversível de um ou mais processos ou documentos a outro processo considerado principal, desde que pertençam ao mesmo interessado e contenham o mesmo assunto.

[^43]: Juntada por apensação é a união provisória de um ou mais processos a um processo mais antigo, mantendo cada um a sua numeração específica, destinada ao estudo e à uniformidade de tratamento em matérias semelhantes, tendo ou não o mesmo interessado.

[^44]: Na administração pública federal, o processo é arquivado; o que se encerra é a ação.
