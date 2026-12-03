<!-- p.96 -->

## Requisitos (continuação)

### 8 Preservação

Exatamente como no caso dos documentos não digitais, a preservação de documentos arquivísticos digitais não é um fim em si mesmo. A razão para se preservar um determinado documento pode ser seu valor probatório e/ou informativo.

Os documentos arquivísticos digitais gerenciados por um SIGAD devem ser preservados durante todo o período previsto para sua guarda, conforme determinado na tabela de temporalidade e destinação de documentos. Ressalte-se que as características desses documentos demandam atenção específica, sobretudo em relação àqueles que serão mantidos por mais de cinco anos, o que, no contexto tecnológico, já se considera preservação de longo prazo.

A *degradação do suporte* e a *obsolescência tecnológica* são os principais fatores de comprometimento da preservação dos documentos digitais, uma vez que ameaçam sua autenticidade, integridade e acesso.

A degradação do suporte é causada por fatores como falta de controle de temperatura, umidade, luminosidade, agentes químicos e biológicos agressores, bem como pela manipulação inadequada ou baixa/má qualidade do suporte utilizado. Além de respeitar as condições ambientais especificadas pelo fabricante, é preciso realizar a substituição dos suportes antes do fim de sua vida útil, técnica conhecida como atualização de suporte (*refreshing*).

A obsolescência tecnológica refere-se tanto a *hardware* como a *software* e formatos. É resultado das mudanças causadas pelo desenvolvimento de novas tecnologias e sua ascensão no mercado.

O *hardware* obsoleto pode ser, por exemplo, um determinado tipo de suporte (como o disco óptico, fita magnética), unidades de disco rígido, unidades de fita magnética ou mesmo os processadores <!-- p.97 -->e componentes utilizados na execução de programas (*software*). Em alguns casos, os fabricantes procuram manter a compatibilidade com o antigo *hardware*, assegurando que *software* e formatos antigos continuem sendo utilizados. No entanto, essa situação não persiste indefinidamente, pois a compatibilidade geralmente é mantida apenas em relação aos *hardware*s recém-substituídos.

As mudanças em *software* – incluindo sistemas operacionais, sistemas de gerenciamento de banco de dados e aplicativos como editores de texto, planilhas eletrônicas, editores de imagem, entre outros – costumam ser frequentes. Os *softwares* podem ser, simplesmente, descontinuados, substituídos por outros equivalentes, supostamente melhores, ou, ainda, ter sua versão atualizada para correção de *bugs* ou acréscimo de novas funcionalidades. É importante notar que os fornecedores de *software* deixam de prestar suporte a versões mais antigas de seus produtos.

Os formatos também sofrem alterações, muitas vezes devido a mudanças ocorridas nos programas (*software*) aos quais estão associados. Novos programas (*software*) podem ser compatíveis com os formatos antigos, mas podem apresentar incorreções durante operações de leitura e escrita de dados nesses formatos.

Estas são algumas das técnicas comumente utilizadas para evitar os riscos provenientes da obsolescência tecnológica:
- preservação da tecnologia: é a manutenção de um parque de equipamentos e programas para replicação de uma configuração mais antiga. Possibilita o acesso aos documentos originais no ambiente em que foram produzidos, porém, a manutenção e a integração com outros sistemas podem tornar-se problemáticas ao longo do tempo. A preservação do *hardware*, em especial, é uma alternativa cara, mesmo nas situações em que é compartilhado por mais de um usuário. Além disso, essa alternativa não é exequível no longo prazo, uma vez que o *hardware* pode ser danificado de forma irreversível, ficando completamente indisponível;
- emulação: é um processo que permite, por meio de *software*, a imitação de *software e hardware* em outro ambiente computacional. Permite que um computador moderno, possivelmente mais barato e de fácil manutenção, possa executar programas (*software*) antigos, desenvolvidos, originalmente, para outra plataforma. Para evitar possíveis perdas de informação e funcionalidades, deve ser realizada com bastante rigor. A probabilidade de perda de informações e funcionalidades aumenta à medida que são utilizadas diversas camadas de emulação, como resultado da aplicação desta técnica repetidas vezes;
- migração: é a transferência periódica dos documentos de um ambiente computacional para outro. Na preservação de documentos digitais a migração é correntemente realizada por meio da atualização de suporte e/ou conversão de formatos;
- atualização de suporte: consiste em copiar os documentos de um suporte para outro, sem mudar sua codificação, para evitar perdas decorrentes da deterioração do suporte. É amplamente utilizada e não provoca nenhuma perda ou alteração no documento, uma vez que a cadeia de bits copiada para o outro suporte é rigorosamente idêntica à inicial;
- conversão de formatos: é a conversão de um formato para outro, motivada principalmente para contornar a obsolescência tecnológica. Os documentos em formatos obsoletos são convertidos para novos formatos, apoiados em *hardware* e *software* mais atuais. Esse processo não está livre de problemas, podendo resultar em perda de informações e funcionalidades. A conversão também pode ser utilizada para reduzir a quantidade de formatos utilizados e, consequentemente, de sistemas a serem mantidos e gerenciados, de modo a facilitar as ações de preservação. Neste caso é chamada de normalização de formatos.

Embora os problemas de degradação dos suportes e obsolescência tecnológica possam ser contornados com conhecimento técnico e uso de métodos de preservação, sua solução pode ser muito dispendiosa. Por isso, a preocupação com a preservação deve existir desde a concepção <!-- p.98 -->do SIGAD e a escolha de sua base tecnológica. De modo geral, recomenda-se o uso de suportes de alta qualidade e com previsão de vida útil adequada aos propósitos de preservação, o monitoramento contínuo dos avanços tecnológicos e da degradação do suporte, a adoção de formatos abertos e a busca por soluções independentes de *hardware*, *software* e fornecedor.

As estratégias e procedimentos de preservação devem ser bem definidos, documentados e, periodicamente, revisados. É importante destacar que as ações de preservação são contínuas e devem ser implementadas desde a produção dos documentos até sua destinação final.

O SIGAD pode interoperar com um Repositório Arquivístico Digital Confiável (RDC-Arq) para armazenar documentos de guarda longa e os destinados à guarda permanente.

Neste capítulo, não se pretende apresentar procedimentos de preservação preestabelecidos ou argumentar em favor de uma técnica específica. Os requisitos foram organizados em aspectos físicos, lógicos e gerais. Levando em conta esses aspectos, cada organização deve desenvolver e implementar sua própria estratégia de preservação de documentos arquivísticos digitais, da forma mais adequada à sua realidade e de acordo com sua política de preservação digital, que deve estar em conformidade com as diretrizes fornecidas pela instituição arquivística em sua esfera de competência.

Destaca-se que existem requisitos de preservação funcionais e não funcionais. São considerados requisitos não funcionais: 8.1.1, 8.2.1, 8.2.7, 8.3.2, 8.3.3, 8.3.4 e 8.3.5.

#### 8.1 Aspectos físicos

{req:8.1.1|O} Os suportes de armazenamento de um SIGAD têm que ser acondicionados, manipulados e utilizados em condições ambientais compatíveis com sua vida útil prevista e/ou pretendida, de acordo com as especificações técnicas do fabricante e de entidades isentas, e com base em estatísticas de uso. \
*A vida útil pretendida de um suporte pode ser menor que sua vida útil prevista, o que permite condições ambientais mais flexíveis.*

{req:8.1.2|AD} É altamente desejável que um SIGAD permita ao administrador especificar a vida útil prevista/pretendida dos suportes.

{req:8.1.3|O} Um SIGAD tem que permitir o controle da vida útil dos suportes para auxiliar a implementação da estratégia de atualização de suportes.

{req:8.1.4|AD} É altamente desejável que um SIGAD informe, automaticamente, quais são os suportes cuja vida útil se encontra perto do fim.

<!-- p.99 -->

#### 8.2 Aspectos lógicos

{req:8.2.1|O} Um SIGAD tem que manter cópias de segurança. \
*As cópias de segurança devem ser guardadas em ambientes seguros, em locais diferentes de onde se encontra a informação original.*

{req:8.2.2|O} Um SIGAD tem que possuir funcionalidades para verificação periódica dos dados e documentos armazenados, visando à detecção de possíveis erros. \
*Nesse caso, recomenda-se o uso de um* checksum *robusto, ou seja, que permita a constatação da integridade dos dados e seja seguro quanto a fraudes.*

{req:8.2.3|O} Um SIGAD tem que permitir a substituição dos dados e documentos armazenados que apresentarem erros.

{req:8.2.4|F} Um SIGAD pode permitir a correção dos erros detectados nos dados e documentos armazenados. \
*Nesse contexto, a correção de erros refere-se à restauração de dados corrompidos.*

{req:8.2.5|AD} É altamente desejável que um SIGAD informe os resultados da verificação periódica dos dados armazenados, incluindo os erros detectados, bem como as substituições e correções de dados realizadas.

{req:8.2.6|AD} É altamente desejável que um SIGAD mantenha um histórico dos resultados da verificação periódica dos dados e documentos armazenados.

{req:8.2.7|O} Ações de preservação têm que ser efetivadas sempre que se torne patente ou previsível a obsolescência da tecnologia utilizada pelo SIGAD.

{req:8.2.8|O} Um SIGAD tem que suportar a transferência em bloco de documentos (incluindo as demais informações associadas a cada documento) para outros suportes e/ou sistemas, de acordo com as normas aplicáveis aos formatos utilizados.

<!-- p.100 -->

#### 8.3 Aspectos gerais

{req:8.3.1|O} Um SIGAD tem que registrar, em trilhas de auditoria, as operações de preservação realizadas.

{req:8.3.2|AD} É altamente desejável que um SIGAD utilize suportes de armazenamento e recursos de *hardware* e *software* que sejam maduros, estáveis no mercado e amplamente disponíveis.

{req:8.3.3|O} As modificações em um SIGAD e em sua base tecnológica têm que ser verificadas num ambiente exclusivo para essa finalidade, de modo a garantir que, após a implantação das alterações, os dados continuem sendo acessados sem alteração de conteúdo.

{req:8.3.4|AD} É altamente desejável que um SIGAD utilize normas amplamente aceitas, descritas em especificações abertas e disponíveis publicamente, no que se refere a estruturas para codificação, armazenamento e banco de dados.

{req:8.3.5|AD} É altamente desejável que um SIGAD evite o uso de estruturas proprietárias para codificação, armazenamento ou banco de dados. Caso venha a utilizá-las, devem estar plenamente documentadas, e essa documentação, disponível para o administrador.

{req:8.3.6|O} Um SIGAD tem que gerir metadados relativos à preservação dos documentos e seus respectivos componentes.

### Requisitos não funcionais

### 9 Armazenamento

A estrutura de armazenamento em um SIGAD deve fazer parte de uma arquitetura tecnológica que permita a preservação e a recuperação de longo prazo dos documentos arquivísticos. Por isso, essa estrutura deve abrigar os documentos, seus metadados, os metadados do sistema (informações sobre segurança, direitos de acesso e usuários, entre outros), trilhas de auditoria e cópias de segurança. Do ponto de vista físico, tais informações residem em dispositivos de armazenamento eletrônicos, magnéticos e ópticos.

A arquitetura tecnológica para gerenciamento de documentos digitais deve ser planejada e dimensionada de acordo com a missão e as competências da organização. Além disso, os equipamentos devem adequar-se às características on-line ou off-line das operações. Operações on-line são aquelas que só podem ser realizadas através do SIGAD, ao passo que operações off-line podem ser executadas em outros sistemas computacionais, pois estão desvinculadas do funcionamento do SIGAD.

Um SIGAD deve utilizar dispositivos e técnicas de armazenamento que garantam a integridade dos documentos arquivísticos digitais.

Os itens a seguir enumeram requisitos de armazenamento organizados segundo os critérios de durabilidade, capacidade e efetividade de armazenamento.

<!-- p.101 -->

#### 9.1 Durabilidade

Os dispositivos de armazenamento de um SIGAD e os documentos neles armazenados devem estar sujeitos a ações de preservação que garantam sua longevidade.

{req:9.1.1|AD} É altamente desejável que um SIGAD utilize, preferencialmente, dispositivos e padrões de armazenamento maduros, estáveis no mercado e amplamente disponíveis. \
*Um SIGAD deve utilizar, preferencialmente, padrões abertos de armazenamento.* \
*A escolha dos dispositivos de armazenamento deve contemplar padrões estáveis de mercado e fornecedores consolidados.*

{req:9.1.2|O} A escolha de dispositivos tem que ser revista sempre que a evolução tecnológica indicar mudanças importantes.

{req:9.1.3|O} Atividades de migração têm que ser efetivadas, preventivamente, sempre que se torne patente ou previsível a obsolescência do padrão corrente.

{req:9.1.4|O} Para as memórias secundárias, um SIGAD tem que manter registro de MTBF (*mean time between failure*),[^48] bem como suas datas de aquisição.

{req:9.1.5|O} Para as memórias secundárias e terciárias, um SIGAD tem que fazer o gerenciamento das mídias por meio do registro de durabilidade prevista, data de aquisição e histórico de utilização. \
*As informações técnicas sobre previsibilidade de duração de mídias referidas no requisito 9.1.3 devem ser obtidas, preferencialmente, a partir de órgãos independentes. Quando isso não for possível, podem ser utilizadas informações de fornecedores.* \
*Em ambos os casos deve ficar registrada a origem da informação.*

{req:9.1.6|AD} Para as memórias secundárias e terciárias, é altamente desejável que um SIGAD mantenha estatísticas da durabilidade efetivamente observada.

{req:9.1.7|AD} O acesso às informações armazenadas em memória terciária deve ser efetuado, preferencialmente, mediante o uso de rede de dados. \
*O objetivo é minimizar o acesso físico às mídias, visando à diminuição do desgaste. A manipulação direta das mídias deve ser restrita aos administradores do SIGAD, e não aos usuários comuns.*

{req:9.1.8|O} Quando se proceder à eliminação de documentos, as memórias de suporte têm que ser, devidamente, “sanitizadas”, isto é, ter suas informações, efetivamente, indisponibilizadas. \
*Este requisito aplica-se, principalmente, às memórias secundária e terciária, por sua característica não volátil. As informações devem ser eliminadas de forma irreversível, incluindo, no caso de memória terciária, a possibilidade de destruição física das mídias.*

<!-- p.102 -->

#### 9.2 Capacidade

Um SIGAD deve garantir escalabilidade no armazenamento, permitindo a expansão ilimitada dos dispositivos de armazenamento.

{req:9.2.1|O} Um SIGAD tem que possuir capacidade de armazenamento suficiente para acomodação de todos os documentos e suas cópias de segurança. \
*Para grandes volumes de dados, é conveniente o uso de dispositivos com maior capacidade unitária de armazenamento, a fim de reduzir a sobrecarga operacional.*

{req:9.2.2|O} Em um SIGAD, tem que ser prevista a possibilidade de expansão da estrutura de armazenamento. \
*A quantidade de memória primária deve ser superestimada no momento da aquisição, a fim de minimizar as indisponibilidades do SIGAD nas situações de expansão desse tipo de memória.* \
*Quando da aquisição de* disk arrays, *as possibilidades de expansão dos equipamentos de controle devem ser consideradas.* \
*Para* backups *em fita magnética, em sistemas com grande volume de informação, devem ser utilizados sistemas automáticos de seleção, troca e controle de fitas* (robots).

{req:9.2.3|AD} É altamente desejável que um SIGAD permita ao administrador configurar os limites de capacidade de armazenamento dos diversos dispositivos.

{req:9.2.4|AD} É altamente desejável que um SIGAD ofereça ao administrador facilidades para monitoração da capacidade de armazenamento. \
*Esse controle indica, por exemplo, capacidade utilizada, capacidade disponível e taxa de ocupação. Tais informações são úteis para subsidiar ações de expansão em tempo hábil.*

{req:9.2.5|AD} É altamente desejável que um SIGAD informe, automaticamente, ao administrador quando os dispositivos de armazenamento on-line atingirem níveis críticos de ocupação.

{req:9.2.6|AD} É altamente desejável que um SIGAD mantenha estatísticas de taxa de crescimento de utilização de memória secundária e terciária para informar ao administrador previsões de exaustão de recursos. \
*Este tipo de estimativa possibilita ao administrador antecipar ações de expansão antes que a utilização atinja níveis críticos.*

<!-- p.103 -->

#### 9.3 Efetividade de armazenamento

{req:9.3.1|AD} É altamente desejável que os dispositivos de armazenamento de um SIGAD suportem métodos de detecção de erros para leitura e escrita de dados.

{req:9.3.2|O} Um SIGAD tem que utilizar técnicas de restauração de dados em caso de falhas.

{req:9.3.3|O} Um SIGAD tem que utilizar mecanismos de proteção contra escrita, que previnam alterações indevidas e mantenham a integridade dos dados armazenados.

{req:9.3.4|AD} É altamente desejável que a infraestrutura de um SIGAD preveja o uso de técnicas para garantir maior confiabilidade e desempenho. \
As técnicas recomendadas incluem:
- espelhamento (*mirroring*) nas memórias secundárias para maior confiabilidade;
- partição de dados (*data stripping*) nas memórias secundárias para maior desempenho.

{req:9.3.5|O} A integridade dos dispositivos de armazenamento tem que ser, periodicamente, verificada.

### 10 Funções administrativas

{req:10.1.1|O} Um SIGAD tem que permitir que os administradores, de maneira controlada e sem esforço excessivo, recuperem, visualizem e reconfigurem os parâmetros do sistema e os atributos dos usuários.

{req:10.1.2|O} Um SIGAD tem que fornecer relatórios flexíveis para que o administrador possa gerenciar os documentos e seu uso. Esses relatórios devem apresentar, no mínimo:
- quantidade de dossiês/processos, volumes e itens a partir de parâmetros ou atributos definidos (tempo, classe, unidade administrativa etc.);
- estatísticas de transações relativas a dossiês/processos, volumes e itens;
- atividades por usuário.

{req:10.1.3|O} Um SIGAD tem que dispor de documentação referente a aspectos de administração do sistema. A documentação deve incluir todas as informações necessárias para o correto gerenciamento do sistema.

<!-- p.104 -->

### 11 Conformidade com a legislação e regulamentações

Um SIGAD tem que cumprir a legislação e as regulamentações vigentes. Setores de atividades distintos apresentam requisitos legislativos e regulamentares diferenciados. Assim, todos os requisitos desta seção são genéricos e têm que ser adaptados à realidade de cada órgão produtor de documentos arquivísticos.[^49]

{req:11.1|O} Um SIGAD tem que estar de acordo com a legislação e as normas pertinentes, tendo em vista a admissibilidade legal e o valor probatório dos documentos arquivísticos.

{req:11.2|O} Um SIGAD tem que estar de acordo com a legislação e as normas específicas para gestão e acesso de documentos arquivísticos.

{req:11.3|O} Um SIGAD tem que estar em conformidade com requisitos regulamentares específicos e códigos de boa prática necessários para a execução de determinadas atividades. \
*Este requisito pode ser personalizado para cada contexto, como, por exemplo, saúde, justiça, educação, previdência.*

<!-- p.105 -->

### 12 Usabilidade

Um sistema de *software* com boa usabilidade deve apoiar a realização de tarefas simples, diretas e objetivas, que garantam as metas de produtividade e qualidade de trabalho do usuário. Se os usuários de um SIGAD encontrarem inúmeras dificuldades de operação, sua efetiva implantação pode fracassar, ocasionando desperdício de recursos.

Para se obter maior grau de usabilidade, deve-se pensar no usuário e em suas necessidades de utilização, o que significa criar um sistema fácil de entender, de operar, e que siga padrões de boas práticas técnicas já conhecidas e bem estabelecidas. A usabilidade depende, diretamente, das tarefas específicas que os usuários realizam por meio do sistema, bem como do nível de conhecimento desse sistema pelos usuários envolvidos.

As recomendações para boa usabilidade estão associadas ao contexto operacional do sistema, aos diferentes tipos de usuários, tarefas, ambientes físicos e organizacionais. Ao se elaborar a descrição das características de um SIGAD, deve-se considerar a facilidade de utilização da interface, tipos de usuários, facilidade na execução de tarefas, uso de equipamentos adequados, ergonomia, ambiente e contexto de uso.

{req:12.1.1|AD} É altamente desejável que um SIGAD possua documentação completa, clara, inteligível e organizada para instalação e uso do *software*.

{req:12.1.2|AD} É altamente desejável que um SIGAD possua sistema de ajuda on-line.

{req:12.1.3|AD} É altamente desejável que o sistema de ajuda on-line fornecido pelo SIGAD seja vinculado à função ou tarefa executada, em todo o sistema. \
*Exemplo: se o usuário estiver executando uma operação de edição, uma vez acionada a ajuda, ela deve remeter ao tópico de ajuda sobre edição.*

{req:12.1.4|AD} É altamente desejável que um SIGAD permita a personalização de conteúdo de ajuda on-line por adição de texto ou edição do texto existente. \
*Exemplo: o responsável pela administração do conteúdo da ajuda pode adicionar esclarecimentos ou alterar o conteúdo das descrições, de modo a facilitar o entendimento das funções.*

{req:12.1.5|AD} É altamente desejável que toda mensagem de erro produzida pelo SIGAD seja clara e significativa, de modo a permitir que o usuário se recupere do erro ou cancele a operação.

{req:12.1.6|AD} É altamente desejável que a interface de um SIGAD siga padrões preestabelecidos e consolidados como boas práticas de projeto gráfico. \
*Normas ou regras de interface podem ser relativas à utilização de padrão de identidade visual (ligado à “marca” da instituição ou a alguma legislação específica do estado, município ou órgão federal), bem como de guias de estilo para implementação e verificação da padronização da interface.* \
*Exemplo: em 2000, o Conselho Nacional de Arquivos (CONARQ) elaborou o documento “Diretrizes gerais para a construção de websites de instituições arquivísticas”, que procura fornecer um referencial básico às entidades interessadas em criar ou redefinir seus sítios na internet.*

<!-- p.106 -->

{req:12.1.7|AD} É altamente desejável que um SIGAD empregue um conjunto simples e consistente de regras de interface, privilegiando a facilidade de aprendizado das operações pelos seus usuários. \
*O uso de um conjunto de regras em conformidade com o ambiente operacional em que o SIGAD será executado permite que ele apresente menus, comandos e outras facilidades consistentes em toda a aplicação.* \
*Essas regras de interface, quando compatíveis com outras aplicações principais já instaladas, levam à padronização da terminologia utilizada para funções, rótulos e ações no sistema.*

{req:12.1.8|AD} É altamente desejável que a interface de visualização dos documentos arquivísticos forneça o recurso de arrastar e soltar, se for apropriado no ambiente operacional do SIGAD.

{req:12.1.9|AD} É altamente desejável que o SIGAD permita que sua estrutura de classes e dossiês/processos possa ser visualizada em diferentes formas de apresentação.

{req:12.1.10|AD} É altamente desejável que o usuário possa personalizar a interface gráfica de um SIGAD. A personalização deve incluir, pelo menos, as seguintes possibilidades:
- conteúdo de menus;
- formatos de tela;
- utilização de teclas de função;
- alteração de cor, fonte e tamanho de letra em telas e janelas;
- avisos sonoros.

{req:12.1.11|AD} É altamente desejável que um SIGAD, sempre que utilizar janelas *pop-up* e barras de ferramentas, ofereça ao usuário a possibilidade de configurar e habilitar/desabilitar esse tipo de recurso. \
*Porém, é preciso não infringir a recomendação de uso de um conjunto simples e consistente de regras de interface.*

{req:12.1.12|AD} É altamente desejável que, sempre que um SIGAD permitir o uso de janelas, admita sua movimentação, redimensionamento a gravação das modificações da aparência, possibilitando a personalização por perfil de usuário.

{req:12.1.13|AD} É altamente desejável que um SIGAD permita a seleção de avisos sonoros e a personalização de tom e volume, bem como a gravação dessas escolhas no perfil do usuário.

{req:12.1.14|AD} É altamente desejável que um SIGAD permita a gravação de opções *default* para entrada de dados de configuração, como:
- valores de variáveis definidas pelo usuário;
- valores iguais aos de um item anterior;
- valores que possam ser selecionados em uma lista configurável;
- valores derivados do contexto, como data, referência do dossiê/processo, identificador do usuário;
- valores predefinidos por um administrador (para campos de metadados como, por exemplo, o nome da organização que está utilizando o sistema).

<!-- p.107 -->

{req:12.1.15|AD} É altamente desejável que a interface do SIGAD com o usuário seja adequada a adaptações e personalizações que permitam sua utilização por usuários com deficiência ou mobilidade reduzida, de acordo com as políticas de inclusão da organização. Essas opções devem ser compatíveis com *software* especializado que possa vir a ser acoplado (por exemplo, leitores de tela para cegos), bem como seguir orientações específicas de acessibilidade de interface. \
*Para ambientes e sítios apoiados na web, é importante seguir orientações específicas de acessibilidade.*[^50] \
*É desejável que o padrão considerado possa ser verificado por meio da aplicação de uma validação manual ou automática, de preferência visando à obtenção de certificação de acessibilidade.*

{req:12.1.16|AD} É altamente desejável que um SIGAD permita a realização de transações ou tarefas mais frequentemente executadas com um pequeno número de interações (por exemplo, cliques de *mouse*) e sem mudanças excessivas de contexto.

{req:12.1.17|AD} É altamente desejável que um SIGAD esteja fortemente integrado ao sistema de correio eletrônico da organização, de forma a permitir a geração de mensagens com possibilidade de manipular documentos digitais, sem necessidade de sair do SIGAD. \
*Este requisito deve estar de acordo com as normas de segurança.*

{req:12.1.18|AD} Em caso de integração do SIGAD com o sistema de correio eletrônico, é altamente desejável que seja possível fazer referências a documentos arquivísticos sem necessidade de envio de cópias adicionais.

{req:12.1.19|AD} É altamente desejável que um SIGAD esteja integrado com o sistema padrão de edição de documentos, de modo que possa fazer uso da facilidade de gravação.

{req:12.1.20|F} Um SIGAD pode fornecer recursos que possibilitem o reconhecimento óptico de caracteres (como, por exemplo, OCR – *optical character recognition* e ICR – *intelligent character recognition*), quando for necessária a introdução de metadados a partir de imagens de documentos impressos ou etiquetas identificadoras de documentos.

{req:12.1.21|AD} É altamente desejável que um SIGAD permita a definição e utilização de referências cruzadas entre documentos arquivísticos digitais correlacionados, bem como a fácil navegação entre eles, inclusive com o uso de *hyperlinks*. \
*O uso de* hiperlinks *deve ser limitado a documentos dentro do mesmo processo/dossiê.* Hiperlinks *com documentos externos ao ambiente, ou mesmo em outros processos/dossiês, podem ficar obsoletos ao longo do tempo, comprometendo a completitude do processo/dossiê.*

{req:12.1.22|AD} É altamente desejável que um SIGAD disponibilize pelo menos dois papéis de acesso diferenciados, um para usuário final e outro para administrador de sistema.

<!-- p.108 -->

{req:12.1.23|AD} É altamente desejável que um SIGAD forneça a usuários finais e administradores funções intuitivas e fáceis de usar, que requeiram poucas ações para completar uma tarefa padrão. \
Sobretudo durante sua operação normal, um SIGAD deve ser capaz de:
- capturar e declarar um documento arquivístico com no máximo três cliques de *mouse* ou acionamentos de tecla;
- apresentar todos os elementos de metadados obrigatórios para a captura do documento com mínima demanda para o usuário;
- apresentar o conteúdo de um documento arquivístico, a partir de uma lista de pesquisa, com no máximo três cliques de *mouse* ou acionamentos de tecla;
- apresentar os metadados de um documento arquivístico com no máximo três cliques de *mouse* ou acionamentos de tecla.

{req:12.1.24|O} Um SIGAD tem que restringir o acesso às funcionalidades administrativas e impossibilitar sua visualização pelo usuário final. \
*Exemplos: as operações não disponíveis aparecem com fonte atenuada nos menus e possuem efeito nulo quando acionadas.* \
*O acesso às operações indisponíveis é restringido pela configuração dos menus, que não apresentam essas operações ao usuário sem permissão para executá-las.*

{req:12.1.25|AD} É altamente desejável que um SIGAD leve em consideração as condições de operação, como ruído, luminosidade, necessidade de rapidez na conclusão da tarefa, demandas específicas para dispositivos móveis, ambiente *desktop/web* e necessidade de instalação automática, para configurar as formas de interação com o usuário. \
*Exemplo: não devem ser utilizados menus audíveis em ambientes que apresentam alto volume de ruído próximo aos terminais de usuários.*

<!-- p.109 -->

### 13 Interoperabilidade

A adoção de regras e padrões de comunicação já consolidados permite a consulta entre sistemas heterogêneos sem que o usuário perceba as operações envolvidas, convergindo para uma relação sinérgica entre as partes.

Este capítulo estabelece requisitos mínimos para que um SIGAD possa interoperar com outros sistemas de informação, inclusive sistemas legados, respeitando normas de segurança de acordo com padrões abertos de interoperabilidade.

Por interoperabilidade, entende-se o intercâmbio coerente de informações e serviços entre sistemas. A interoperabilidade deve possibilitar a substituição de qualquer componente ou produto usado nos pontos de interligação por outro de especificação similar, sem comprometimento das funcionalidades do SIGAD. Isto se faz por meio do uso de regras e padrões de comunicação.

O governo brasileiro definiu a arquitetura ePING – Padrões de Interoperabilidade de Governo Eletrônico, visando à interoperabilidade nas diversas esferas do poder público.[^51] Nos órgãos e entidades da administração pública federal, o SIGAD tem que adotar a arquitetura ePING a fim de aumentar a viabilidade técnica no intercâmbio de informações entre sistemas.

{req:13.1.1|AD} É altamente desejável que um SIGAD seja capaz de interoperar com outros sistemas informatizados, permitindo, pelo menos, consulta, recuperação, importação e exportação de documentos e seus metadados. \
*As operações de interoperabilidade devem respeitar a legislação vigente e a política de segurança.*

{req:13.1.2|AD} É altamente desejável que um SIGAD seja capaz de interoperar com outros sistemas por meio de padrões abertos de interoperabilidade. \
Por exemplo, padrões abertos como os estabelecidos pela e-PING, XML e Dublin Core.

{req:13.1.3|O} Um SIGAD tem que aplicar os requisitos de segurança descritos neste documento para executar operações de interoperabilidade. \
*Isso é fundamental para que as operações, feitas em ambiente com interoperabilidade, não afetem a integridade dos documentos e impossibilitem acessos não autorizados.*

<!-- p.110 -->

### 14 Disponibilidade

Requisitos de disponibilidade descrevem as exigências mínimas sobre prontidão de atendimento de um sistema.

Os requisitos de disponibilidade devem ser especificados pelo administrador do SIGAD de acordo com o nível de serviço a ser fornecido. Por exemplo, os períodos previstos de atendimento (“8x5” indica oito horas por dia útil, “24x7” indica atendimento contínuo), bem como o tempo máximo tolerável em interrupções previstas. O grau de disponibilidade a ser estabelecido deve levar em conta fatores como as regras de negócio da organização, a necessidade de realização de *backup*, manutenções planejadas, entre outros.

{req:14.1.1|O} Um SIGAD tem que se adequar ao grau de disponibilidade estabelecido pela organização.

### 15 Desempenho e escalabilidade

Os requisitos de desempenho enfocam a eficiência no atendimento aos usuários, de acordo com suas expectativas quanto ao tempo de resposta. Os tempos de resposta são influenciados por fatores externos ao SIGAD, como, por exemplo, infraestrutura de rede, volume de tráfego de dados e dimensionamento dos servidores e estações de trabalho.

Em um SIGAD, entende-se escalabilidade como a capacidade de um sistema responder a um aumento do número de usuários e do volume de documentos arquivísticos, mantendo o desempenho de suas respostas. Para tanto, faz-se necessário que a cada aumento de *hardware* corresponda um aumento de desempenho.

Esses acréscimos de *hardware* podem se dar pelo aumento de *hosts* (escalabilidade horizontal) ou de memória RAM, ou do poder de processamento dos *hosts* existentes (escalabilidade vertical).

{req:15.1.1|AD} É altamente desejável que um SIGAD mantenha estatísticas dos tempos de atendimento, discriminadas por tipo de operação.

{req:15.1.2|AD} É altamente desejável que um SIGAD seja expansível até comportar um número máximo, preestabelecido, de usuários simultâneos, provendo a continuidade efetiva dos serviços.

{req:15.1.3|O} Um SIGAD tem que incluir rotina de manutenção de:
- dados de usuários e de grupos;
- perfis de acesso;
- plano de classificação;
- bases de dados;
- tabelas de temporalidade.
*Essas tarefas devem atender às mudanças planejadas da organização, sem causar grande sobrecarga de administração.*

{req:15.1.4|AD} É altamente desejável que um SIGAD seja escalável, a fim de permitir adaptação a organizações de diferentes tamanhos e complexidades.

<!-- p.111 -->

{req:15.1.5|AD} É altamente desejável que um SIGAD forneça evidências do grau de escalabilidade ao longo do tempo. \
Avaliações quantitativas devem incluir:
- tamanho máximo do repositório que pode ser suportado com desempenho adequado;
- o número máximo de usuários simultâneos que podem ser atendidos com desempenho adequado;
- sobrecarga administrativa prevista para um período de cinco anos, permitindo o crescimento do número de usuários e da quantidade de registros;
- quantidade de reconfigurações e indisponibilidades previstas para um período de cinco anos, permitindo o crescimento do número de usuários e da quantidade de registros;
- quantidade de reconfigurações e indisponibilidades previstas para um período de cinco anos, permitindo mudanças substanciais na estrutura da organização, nos esquemas de classificação e na administração de usuários.

[^48]: MTBF (*mean time between failure*), ou tempo médio entre falhas, é um valor relativo ao período médio entre as falhas de um sistema ou dispositivo, que permite a avaliação de sua confiabilidade ou vida útil.

[^49]: Para obter informações sobre a legislação arquivística brasileira, consulte a seção Legislação Arquivística, no sítio do CONARQ, disponível em: https://www.gov.br/conarq/pt-br/legislacao-arquivistica.

[^50]: Exemplos: “eMAG – Modelo de Acessibilidade em Governo Eletrônico”, disponível em: https://www.gov.br/governodigital/pt-br/acessibilidade-digital/modelo-de-acessibilidade; decreto n. 5.296, de 2 de dezembro de 2004, que “estabelece normas gerais e critérios básicos para a promoção da acessibilidade das pessoas portadoras de deficiência ou com mobilidade reduzida”; “Guia de acessibilidade – PRODAM”, disponível em: http://prodam.sp.gov.br/acessibilidade; “W3C – Markup Validation Service”, disponível em: https://validator.w3.org/; lei n. 13.146, de 6 de julho de 2012, que “institui a lei brasileira de inclusão da pessoa com deficiência”.

[^51]: A arquitetura e-PING do governo brasileiro está disponível em: http://eping.governoeletronico.gov.br/. Acesso em: 24 jan. 2020.
