<!-- p.79 -->

## 7 Segurança

Este capítulo contém um conjunto de requisitos para serviços de segurança: cópias de segurança, controle de acesso (tanto baseado em papéis de usuário como em grupos de usuários), classes de sigilo, trilhas de auditoria de sistemas, criptografia para sigilo, autenticação de documentos por assinatura digital ou outro meio, carimbo digital de tempo, e marcas d’água digitais.

Os requisitos de identificação, autenticação de usuário e trilhas de auditoria devem integrar qualquer SIGAD. Políticas de segurança específicas poderão definir o rigor, maior ou menor, do tratamento dos demais requisitos.

No que diz respeito ao controle de acesso, esta especificação contempla três tipos de requisitos:
- de controle de acesso baseado em papéis de usuário;
- de controle de acesso por grupos;
- de classificação quanto ao grau de sigilo.

Os três tipos de controle de acesso podem ser combinados e os requisitos de administração de controle de acesso devem ser adaptados a cada tipo mencionado antes ou a uma combinação deles, de acordo com a legislação vigente.

Quanto ao uso da tecnologia de criptografia, tanto para sigilo como para autenticação, o rigor dos requisitos está sujeito à legislação vigente e à política de segurança específica. Muitas vezes, a criptografia é usada como mecanismo de apoio ao controle de acesso para reforçar o sigilo das informações. Os requisitos de assinatura digital e certificação digital são necessários para aquelas <!-- p.80 -->organizações em que documentos são assinados digitalmente ou para as verificações eletrônicas de autenticidade.

Esses requisitos não esgotam o tema segurança da informação, pois a segurança integral é sistêmica e abrange não somente a tecnologia, mas também as pessoas, processos e legislação.

### 7.1 Cópias de segurança

As cópias de segurança têm por objetivo prevenir a perda de informações e garantir a disponibilidade do sistema. Os procedimentos de *backup* devem ser feitos regularmente e pelo menos uma cópia deve ser armazenada, preferencialmente *off-site*.

Podem-se distinguir vários tipos de informação necessários ao funcionamento de um SIGAD. Essas informações compreendem os documentos digitais, metadados e informações de controle associadas às camadas de *software* relacionadas ao SIGAD (sistema operacional, gerenciador de bancos de dados, *software* aplicativo). Todas essas informações devem ser incluídas nos procedimentos de cópias de segurança.

Os requisitos de cópias de segurança não são necessariamente funcionalidades do SIGAD. Na maior parte das vezes os procedimentos são realizados independentemente do sistema informatizado, pela área de infraestrutura de TI. Destaca-se, ainda, que os requisitos 7.1.2, 7.1.3, 7.1.4 e 7.1.9 são considerados *não* funcionais.

{req:7.1.1|O} Um SIGAD tem que permitir que, sob controle do seu administrador, mecanismos de *backup* criem cópias de todas as informações nele contidas (documentos arquivísticos, metadados e parâmetros do sistema).

{req:7.1.2|O} O administrador do SIGAD tem que manter o controle das cópias de segurança, prevendo testes de restauração.

{req:7.1.3|AD} É altamente desejável que as mídias removíveis tenham cópias em suportes equivalentes e armazenamento *off-site*.

{req:7.1.4|AD} É altamente desejável que os discos rígidos tenham *backups* armazenados em pelo menos dois locais diferentes e fisicamente distantes.

{req:7.1.5|AD} É altamente desejável que um SIGAD seja capaz de agendar, automaticamente, os *backups* com periodicidade estipulada pelo administrador. Deve permitir cópias incrementais ou completas.

{req:7.1.6|AD} É altamente desejável que um SIGAD disponha de mecanismos que garantam a integridade das cópias de segurança, bem como a identificação do responsável pelo procedimento.

{req:7.1.7|O} Um SIGAD tem que incluir funções para restituir os documentos de arquivo e metadados a um estado conhecido, utilizando uma combinação de cópias restauradas e rotinas de auditoria.

{req:7.1.8|AD} É altamente desejável que dados críticos de configuração e controle do sistema operacional e do gerenciador de bancos de dados sejam especialmente protegidos. Mecanismos especiais de *backup* devem ser previstos para dados críticos.

{req:7.1.9|AD} É altamente desejável que as trilhas de auditoria sejam copiadas com frequência, prevendo-se cópias a serem armazenadas em pelo menos um local *off-site*.

<!-- p.81 -->

### 7.2 Controle de acesso

Esta seção trata dos requisitos de identificação e autenticação de usuários, controle de acesso baseado em grupos de usuários e em papéis de usuários, bem como dos requisitos comuns a qualquer tipo de controle de acesso.

Observe-se que o controle de acesso pode ser uma funcionalidade do SIGAD ou pode ser utilizada uma aplicação externa de controle de acesso que interopera com o SIGAD. Assim, esse conjunto de requisitos como um todo é facultativo e a adoção e a obrigatoriedade apontadas nesta seção devem ser seguidas quando, e somente quando, o controle de acesso for realizado pelo SIGAD.

#### Identificação e autenticação de usuários

Os requisitos abaixo tratam do mapeamento da identidade do usuário legítimo e das permissões concedidas a ele, imediatamente após sua autenticação.

Usuários acessam dados, metadados e funções via interface do programa. A associação entre identidade do usuário e autorizações de acesso é feita durante a fase de identificação e autenticação do usuário por meio da interface do programa, com base nas credenciais de autenticação.

{req:7.2.1|O} Para implementar o controle de acesso, um SIGAD tem que manter pelo menos os seguintes atributos dos usuários, de acordo com a política de segurança:
- identificador do usuário;
- autorizações de acesso;
- credenciais de autenticação.
*Senha, crachá, chave criptográfica,* token *USB,* smartcard, *biometria (de impressão digital, de retina etc.) são exemplos de credenciais de autenticação.*

{req:7.2.2|O} Um SIGAD tem que exigir que o usuário esteja devidamente identificado e autenticado antes de iniciar qualquer operação no SIGAD.

{req:7.2.3|O} Um SIGAD tem que garantir que os valores dos atributos de segurança e controle de acesso, associados ao usuário, estejam dentro de conjuntos de valores válidos.

{req:7.2.4|AD} É altamente desejável que as credenciais de autenticação sejam alteradas pelo usuário proprietário ou pelo administrador, com a anuência do proprietário e em conformidade com a política de segurança.

<!-- p.82 -->

#### Aspectos gerais de controle de acesso

Os requisitos desta seção são aplicáveis a qualquer organização para condução de suas funções e atividades, independentemente do modelo de controle de acesso adotado, de acordo com a política de segurança.

{req:7.2.5|O} Um SIGAD tem que permitir acesso a funções do sistema somente a usuários autorizados e sob controle rigoroso da administração do sistema, a fim de proteger a autenticidade dos documentos arquivísticos digitais.

{req:7.2.6|AD} Se o usuário solicitar o acesso ou pesquisa de um documento arquivístico, volume ou dossiê/processo específico a que não tenha direito de acesso, é altamente desejável que um SIGAD forneça uma das seguintes respostas (estabelecidas durante a configuração):
- mostrar o título e os metadados do documento;
- demonstrar a existência do dossiê/processo ou documento, mas não o respectivo título nem outro metadado;
- não mostrar qualquer informação do documento, nem indicar a sua existência.
*Essas opções são apresentadas em ordem crescente de segurança. O requisito da terceira opção (isto é, a mais rigorosa) implica que um SIGAD tem que excluir esses documentos de qualquer listagem de resultados de pesquisa. Esse procedimento é, normalmente, adequado para documentos que requeiram elevado grau de segurança e sigilo.* \
*O SIGAD deve ser capaz de registrar e informar tentativas indevidas de acesso.* \
*Este requisito se aplica tanto a pesquisas em metadados quanto a pesquisas no próprio documento (texto livre).*

{req:7.2.7|O} Somente administradores autorizados têm que ser capazes de criar, alterar, remover ou revogar permissões associadas a papéis de usuários, grupos de usuários ou usuários individuais.

{req:7.2.8|AD} É altamente desejável que um SIGAD aplique, imediatamente, alterações ou revogações dos atributos de segurança de usuários e de documentos digitais.

{req:7.2.9|AD} É altamente desejável que um SIGAD ofereça ferramentas de aumento de produtividade ao administrador, tais como a realização de operações sobre lotes ou grupos de usuários e lotes de documentos digitais, agenda de tarefas, análises de trilhas e geração de alarmes.

{req:7.2.10|AD} Quando um SIGAD controlar o acesso por grupos de usuários, papéis de usuários e usuários individuais, é altamente desejável que obedeça a uma hierarquia de permissões preestabelecida na política de segurança.

<!-- p.83 -->

#### Controle de acesso por grupos de usuários

Grupos são conjuntos de usuários (possivelmente com papéis diferentes) reunidos para a realização de alguma atividade em comum, por tempo determinado.

Estes requisitos só são aplicáveis às organizações em que há controle de acesso por grupos de usuários.

{req:7.2.11|O} Um SIGAD tem que aplicar a política de controle de acesso a documentos por grupos de usuários considerando:
- a identidade do usuário e sua participação em grupos;
- os atributos de segurança, associados ao documento arquivístico digital, às classes e/ou aos dossiês/processos.

{req:7.2.12|O} O acesso a documentos, a dossiês/processos ou classes, tem que ser concedido se a permissão requerida para a operação estiver associada a pelo menos um dos grupos aos quais pertença o usuário.

{req:7.2.13|O} Um SIGAD tem que permitir que um usuário pertença a mais de um grupo.

{req:7.2.14|F} Um SIGAD pode permitir que alguns usuários estipulem que outros usuários, papéis ou grupos de usuários podem ter acesso aos documentos sob sua responsabilidade. Essa permissão deve ser atribuída pelo administrador, de acordo com a política de segurança do órgão ou entidade.

<!-- p.84 -->

#### Controle de acesso por papéis de usuários

Papéis são funções ou cargos com responsabilidades e autoridades bem definidas. Operações correspondem a tarefas executadas nos documentos, dossiês/processos e classes. Atribuições de usuários são as associações entre usuários e papéis. Um usuário pode estar associado a um ou mais papéis e vice-versa. Permissões constituem garantias aprovadas para realização de operações em documentos arquivísticos.

Estes requisitos só são aplicáveis aos órgãos e entidades em que há controle de acesso por papéis de usuários.

{req:7.2.15|O} Um SIGAD tem que usar os seguintes atributos do usuário ao implementar a política de controle de acesso aos documentos digitais por papéis de usuários:
- identificação do usuário;
- papéis associados ao usuário.

{req:7.2.16|O} Um SIGAD tem que usar os seguintes atributos dos documentos digitais ao implementar a política de controle de acesso por papéis:
- identificação do documento digital;
- operações permitidas aos vários papéis de usuários, sobre as classes ou unidades de arquivamento a que o documento pertence.

{req:7.2.17|O} O acesso a documentos, dossiês/processos ou classes tem que ser concedido somente se a permissão requerida para a operação estiver presente em pelo menos um dos papéis associados ao usuário.

{req:7.2.18|O} Um SIGAD tem que impedir que um usuário assuma papéis com direitos conflitantes.

{req:7.2.19|F} Um SIGAD pode permitir a criação de hierarquias de papéis e o conceito de herança de permissões entre eles.

<!-- p.85 -->

### 7.3 Classificação da informação quanto ao grau de sigilo e restrição de acesso à informação sensível

Os documentos produzidos pelos órgãos da administração pública estão sujeitos aos graus de sigilo e demais caracterizações de restrição de acesso definidos na legislação vigente.

Os requisitos descritos nesta seção referem-se aos documentos arquivísticos com classificação de grau de sigilo ou outras restrições legais de acesso. Informação com restrição legal de acesso pode estar relacionada a dados pessoais sensíveis,[^45] a documentos preparatórios cuja disponibilidade possa comprometer o andamento de uma atividade, ou, ainda, a sigilos comercial, bancário, industrial, telefônico, segredo de justiça etc., que possuem legislações específicas. Os requisitos são flexíveis para atender tanto às organizações privadas como aos órgãos públicos.

{req:7.3.1|O} Um SIGAD tem que implementar a classificação de grau de sigilo e demais caracterizações de restrição de acesso de documentos, dossiês/processos e classes do plano de classificação, e de todas as operações de usuários nos documentos.

{req:7.3.2|O} Um SIGAD tem que implementar a identificação de restrições legais de acesso baseando-se nos seguintes atributos de segurança:
- tipo de restrição legal de acesso;
- credencial de segurança do usuário.
*Os tipos de restrição legal podem ser documentos preparatórios, dados pessoais, sigilo comercial, bancário, industrial, telefônico, segredo de justiça etc.*

{req:7.3.3|O} Um SIGAD tem que tratar a classificação de grau de sigilo baseando-se nos seguintes atributos de segurança:
- grau de sigilo do documento;
- credencial de segurança do usuário;
- identificação da autoridade classificadora.
*O grau de sigilo tem que estar associado à credencial de segurança.* \
*Incluem-se também os documentos recebidos com classificação de grau de sigilo.*

{req:7.3.4|AD} É altamente desejável que um SIGAD formalize a decisão de classificação da informação em qualquer grau de sigilo, conforme legislação vigente. \
*A título de exemplo, o Poder Executivo federal utiliza o Termo de Classificação de Informação – TCI, conforme estabelecido no decreto n. 7.724, de 16 de maio de 2012, que registra as seguintes informações:*
- *código de indexação de documento;*
- *grau de sigilo;*
- *categoria na qual se enquadra a informação;*
- *tipo de documento;*
- *data da produção do documento;*
- *indicação de dispositivo legal que fundamenta a classificação;*
- *razões da classificação;*
- *indicação do prazo de sigilo, contado em anos, meses ou dias, ou do evento que defina o seu termo final;*
- *data da classificação;*
- *identificação da autoridade que classificou a informação.*

<!-- p.86 -->

{req:7.3.5|O} Um SIGAD tem que recusar o acesso de usuários a documentos que possuam grau de sigilo superior à sua credencial de segurança.

{req:7.3.6|O} Um SIGAD tem que garantir que documentos sem atribuição de grau de sigilo ou identificação de outras restrições de acesso, provenientes de fontes externas ao SIGAD, estejam sujeitos às políticas de controle de acesso e de sigilo.

{req:7.3.7|O} Um SIGAD tem que ser capaz de manter a marcação de restrição de acesso original durante a importação de documentos a partir de fontes externas ao SIGAD.

{req:7.3.8|AD} É altamente desejável que um SIGAD garanta que não haja ambiguidade na associação entre as marcações de grau de sigilo e outros atributos de segurança (permissões) do documento importado.

{req:7.3.9|O} Um SIGAD tem que permitir que um dos itens abaixo seja selecionado durante a configuração:
- graus de sigilo e restrições de acesso a serem atribuídos a classes e dossiês/processos;
- classes e dossiês/processos sem grau de sigilo ou outras restrições de acesso.

{req:7.3.10|O} Em caso de erro ou reavaliação, o administrador autorizado tem que ser capaz de alterar o grau de sigilo ou outra restrição de acesso de todos os documentos arquivísticos de um dossiê/processo ou de uma classe, numa única operação. \
*A informação quanto à desclassificação, reclassificação, redução do prazo de sigilo ou alteração de restrição de acesso deverá ser registrada conforme legislação em vigor.*

{req:7.3.11|O} Um SIGAD tem que garantir que o grau de sigilo ou outra restrição de acesso de um documento importado esteja associado a um usuário autorizado com a credencial de segurança pertinente para receber o documento.

{req:7.3.12|O} Um SIGAD tem que permitir que somente administradores autorizados sejam capazes de realizar as seguintes ações:
- remover ou revogar os atributos de segurança dos documentos;
- criar, alterar, remover ou revogar as credenciais de segurança dos usuários.

{req:7.3.13|O} Um SIGAD tem que permitir somente ao usuário autorizado, mediante confirmação, a desclassificação, redução do grau de sigilo ou alteração de restrição de acesso de um documento. \
*A informação quanto à desclassificação, reclassificação, redução do prazo de sigilo ou alteração de restrição de acesso deverá ser registrada conforme legislação em vigor.*

{req:7.3.14|AD} É altamente desejável que um SIGAD permita o armazenamento dos documentos sigilosos em meios físicos ou lógicos distintos dos documentos não sigilosos.

{req:7.3.15|O} Um SIGAD tem que impedir que um documento com classificação de sigilo seja eliminado. \
*Os documentos com classificação de sigilo têm que se tornar ostensivos antes de receberem a destinação prevista.*

{req:7.3.16|O} Um SIGAD tem que implementar metadados nos níveis de dossiê, documento ou cópia truncada de documento para controlar o acesso à informação com restrição de acesso.

<!-- p.87 -->

### 7.4 Trilhas de auditoria

A trilha de auditoria consiste num histórico de todas as intervenções, ou tentativas de intervenção, feitas no documento e no próprio SIGAD. Nesse sentido, é também um metadado sobre os documentos arquivísticos digitais e informa sobre sua autenticidade.

{req:7.4.1|O} Um SIGAD tem que ser capaz de registrar, na trilha de auditoria, informações acerca das ações a seguir:
- data e hora da captura de todos os documentos;
- responsável pela captura;
- reclassificação, desclassificação ou redução do grau de sigilo de um documento ou dossiê/processo, com a classificação inicial e final;
- qualquer alteração na tabela de temporalidade e destinação de documentos;
- qualquer ação de reavaliação de documentos;
- qualquer alteração nos metadados associados a classes, dossiês/processos ou documentos;
- data e hora de produção, aditamento e eliminação de metadados;
- ações de exportação e importação envolvendo os documentos;
- usuário, data e hora de acesso ou tentativa de acesso a documentos e ao SIGAD;
- tentativas de acesso negado a qualquer documento;
- ações de eliminação de qualquer documento e seus metadados;
- tentativas de exportação (inclusive para *backup*) e importação (inclusive *restore*);
- alterações efetuadas nas permissões de acesso que afetem um dossiê/processo, documento ou usuário;
- infrações cometidas contra mecanismos de controle de acesso;
- todas as ações administrativas sobre os atributos de segurança (papéis, grupos, permissões etc.);
- todas as ações administrativas sobre dados de usuários (cadastro, ativação, bloqueio, atualização de dados e permissões, troca de senha etc.);
- todos os eventos de administração e manutenção das trilhas de auditoria (alarmes, cópias, configuração de parâmetros etc.).

{req:7.4.2|O} Um SIGAD tem que registrar, em cada evento auditado, informações sobre a identidade do usuário, desde que essa identificação esteja de acordo com a política de privacidade da organização e a legislação vigente.

{req:7.4.3|O} Um SIGAD tem que permitir a leitura das trilhas de auditoria apenas a usuários autorizados.

{req:7.4.4|O} Um SIGAD tem que assegurar que as informações da trilha de auditoria estejam disponíveis para inspeção, a fim de que uma ocorrência específica possa ser identificada e todas as informações correspondentes sejam claras e compreensíveis.

{req:7.4.5|AD} É altamente desejável que um SIGAD possua mecanismos para realização de buscas nos eventos das trilhas de auditoria. \
*Para facilitar a visualização do relatório, os resultados podem ser apresentados de modo ordenado, mas essa ordenação não pode alterar os dados incluídos na trilha.*

{req:7.4.6|O} Um SIGAD tem que ser capaz de impedir qualquer modificação na trilha de auditoria.

<!-- p.88 -->

{req:7.4.7|O} Somente administradores autorizados têm que ser capazes de exportar as trilhas de auditoria sem afetar a trilha armazenada, ou transferir as trilhas de auditoria de um suporte de armazenamento para outro. \
*A trilha de auditoria não pode ser excluída antes da data indicada na tabela de temporalidade. Porém, a transferência implica a cópia da trilha para outro espaço de armazenamento, com a subsequente liberação do espaço original. A exportação é a cópia sem liberação do espaço.*

{req:7.4.8|AD} É altamente desejável que um SIGAD seja capaz de gerar um alarme para os administradores apropriados se o tamanho da trilha de auditoria exceder um limite preestabelecido. \
*Esse alarme deve ser usado para indicar a proximidade do esgotamento do espaço reservado à trilha de auditoria.*

{req:7.4.9|AD} Quando o espaço de armazenamento da trilha de auditoria atingir o limite preestabelecido, é altamente desejável que um SIGAD permita somente operações auditáveis originadas por administradores. \
*Todas as outras operações estarão bloqueadas até a liberação pelo administrador.*

{req:7.4.10|AD} É altamente desejável que um SIGAD seja capaz de aplicar um conjunto de regras na monitoração de eventos auditados e, com base nelas, indicar a possível violação da segurança.

{req:7.4.11|AD} É altamente desejável que um SIGAD garanta pelo menos as seguintes regras para monitoração dos eventos auditados:
- acumulação de um número predeterminado de tentativas consecutivas de *login* com erro (autenticação malsucedida), conforme especificado pela política de segurança;
- ocorrência de vários *login* simultâneos do mesmo usuário em locais (computadores) diferentes;
- *login* do usuário fora do horário autorizado, após *logoff* no período normal.

{req:7.4.12|O} Um SIGAD tem que fornecer relatórios sobre as ações que afetam classes, unidades de arquivamento e documentos, em ordem cronológica e organizados por:
- documento arquivístico, unidade de arquivamento ou classe;
- usuário;
- tipo de ação ou operação.

{req:7.4.13|F} Um SIGAD pode fornecer relatórios referentes a ações que afetem documentos e dossiês/processos organizados por posto de trabalho (nos casos em que for tecnicamente adequado), endereço de rede ou outra interface de acesso. \
*Alguns sistemas podem oferecer diversas interfaces de acesso aos documentos. Por exemplo, interface* web *externa, interface da intranet e interface* desktop. *Pode ser interessante o registro da interface de acesso usada.*

{req:7.4.14|O} Somente administradores autorizados têm que ser capazes de configurar o conjunto de eventos auditáveis e seus atributos.

{req:7.4.15|O} Um SIGAD tem que ser capaz de arquivar periodicamente a trilha de auditoria como documento arquivístico.

<!-- p.89 -->

### 7.5 Assinatura digital

O documento digital pode ser assinado por meio do uso de assinatura digital baseada em chave pública ou assinatura cadastrada mediante identificação do usuário e senha.

Assinatura digital é usada comumente como um elemento de autenticação. A autenticação é uma declaração de autenticidade por meio da adição de elementos ou afirmações. No caso dos documentos digitais esses elementos ou afirmações podem ser, por exemplo: assinatura digital baseada em chave pública, selo digital de tempo e marca d’água digital.

A assinatura digital baseada em chave pública é uma sequência de *bits* que usa algoritmos específicos, chaves criptográficas e certificados digitais para autenticar a identidade do assinante e confirmar a integridade de um documento. Certificação digital é uma técnica, baseada em uma infraestrutura de chaves públicas, de garantia da validade de assinaturas digitais.

O uso de assinaturas digitais e de certificação digital na administração pública foi padronizado e normalizado com a criação da Infraestrutura de Chaves Públicas Brasileira (ICP-Brasil).

Os requisitos só são aplicáveis quando há necessidade de utilizar assinaturas digitais para assegurar autenticação, imputabilidade e irretratabilidade (ou irrefutabilidade). Assim, esse conjunto de requisitos como um todo é facultativo e a obrigatoriedade apontada nesta seção deve ser seguida quando, e somente quando, um SIGAD fizer uso de assinaturas digitais.

{req:7.5.1|AD} É altamente desejável que um SIGAD seja capaz de prover meios para se verificar a origem e a integridade dos documentos com assinatura digital.

{req:7.5.2|O} Somente administradores autorizados têm que ser capazes de incluir, remover ou atualizar no SIGAD os certificados digitais de computadores ou de usuários.

{req:7.5.3|O} Um SIGAD tem que ser capaz de verificar a validade da assinatura digital no momento da captura do documento.

{req:7.5.4|O} Um SIGAD, no processo de verificação da assinatura digital, tem que ser capaz de registrar, como metadado, o seguinte:
- validade da assinatura verificada;
- registro da verificação da assinatura;
- data e hora em que ocorreu a verificação.

{req:7.5.5|AD} É altamente desejável que um SIGAD seja capaz de armazenar, juntamente com o componente digital, conforme os metadados do e-ARQ Brasil, as informações de certificação a seguir:
- assinatura digital;
- certificado digital (cadeia de certificação) usado na verificação da assinatura.

{req:7.5.6|AD} É altamente desejável que um SIGAD seja capaz de receber atualizações tecnológicas quanto à plataforma criptográfica de assinatura digital.

<!-- p.90 -->

### 7.6 Carimbo digital do tempo

Carimbo digital do tempo é um componente digital vinculado a um documento digital, emitido por uma Autoridade de Carimbo do Tempo (ACT) que serve como evidência de que uma informação digital existia numa determinada data e hora no passado. É um elemento diplomático de autenticação. No contexto arquivístico, pode registrar a data e a hora em que ocorreu um evento, como produção, recebimento, leitura, modificação ou eliminação de documento.

O carimbo digital do tempo, calculado a partir do *hash* do documento, é o registro da data e da hora em que a requisição do carimbo digital do tempo (*Time Stamp Request* – TSQ) com o *hash* do documento chegou à Autoridade de Carimbo do Tempo, e não se refere necessariamente à data e hora de produção do documento.

O uso de carimbo digital do tempo na administração pública foi padronizado e normalizado com a criação da Infraestrutura de Chaves Públicas Brasileira (ICP-Brasil).[^46] A utilização de carimbos de tempo no âmbito da ICP-Brasil é facultativa. Documentos assinados digitalmente são válidos com ou sem o carimbo digital do tempo. No entanto, recomenda-se sua utilização quando da produção de documentos arquivísticos.

Os requisitos são aplicáveis quando há necessidade de utilizar carimbo digital do tempo para assegurar autenticação, imputabilidade e irretratabilidade (ou irrefutabilidade) em relação a um determinado ponto no tempo. Assim, esse conjunto de requisitos como um todo é facultativo e a obrigatoriedade apontada nesta seção deve ser seguida quando, e somente quando, um SIGAD fizer uso de carimbo digital do tempo.

{req:7.6.1|O} Um SIGAD tem que ter acesso a relógios e carimbador de tempo confiáveis para seu próprio uso.

{req:7.6.2|O} Um SIGAD tem que ser capaz de verificar a validade do carimbo digital do tempo no momento da captura do documento.

{req:7.6.3|O} Um SIGAD, no processo de verificação do carimbo digital do tempo, tem que ser capaz de registrar, nos metadados do documento, o seguinte:
- validade do carimbo digital do tempo;
- registro da verificação do carimbo digital do tempo;
- data e hora em que ocorreu a verificação.

<!-- p.91 -->

### 7.7 Marcas d’água digitais

Marcas d’água servem para marcar uma imagem digital com informação sobre sua proveniência e características, e são utilizadas para proteger a propriedade intelectual. É um elemento diplomático de autenticação. As marcas d’água sobrepõem, no mapa de *bits* de uma imagem, um desenho complexo, visível ou invisível, que só pode ser suprimido mediante a utilização de um algoritmo ou de uma chave protegida. Tecnologias semelhantes podem ser aplicadas a sons e imagens em movimento digitalizadas.

O SIGAD pode manter, recuperar e assimilar novas tecnologias de marcas d’água.

Estes requisitos só são aplicáveis às organizações em que são usadas marcas d’água digitais. Assim, esse conjunto de requisitos como um todo é facultativo e a adoção e a obrigatoriedade apontadas nesta seção devem ser seguidas quando, e somente quando, um SIGAD apoiar o uso de marcas d’água digitais.

{req:7.7.1|O} Um SIGAD tem que ser capaz de recuperar informação contida em marcas d’água digitais.

{req:7.7.2|O} Um SIGAD tem que ser capaz de armazenar documentos arquivísticos digitais que contenham marcas d’água digitais.

{req:7.7.3|AD} É altamente desejável que um SIGAD possua arquitetura capaz de receber atualizações tecnológicas no que se refere à plataforma de geração e detecção de marca d’água digital.

### 7.8 Assinatura cadastrada mediante identificação do usuário e senha

A assinatura do documento pode dar-se também por meio do registro em metadados da identificação do autor. Esse registro deve ser realizado automaticamente pelo SIGAD e requer a validação da senha do usuário no momento da assinatura. A identificação do autor pode dar-se por meio do registro em metadado do seu nome, do seu id no SIGAD ou outra forma de identificação que seja reconhecida pelo SIGAD.

Estes requisitos só são aplicáveis a organizações que permitem a autenticação do documento por meio de assinatura cadastrada mediante identificação e senha do usuário. Assim, esse conjunto de requisitos como um todo é facultativo e a adoção e a obrigatoriedade apontadas nesta seção devem ser seguidas quando, e somente quando, um SIGAD fizer uso desta forma de autenticação.

{req:7.8.1|O} Um SIGAD tem que ser capaz de garantir a autoria de um documento que tenha sido autenticado por meio da identificação do autor após confirmação de senha, nos documentos produzidos e mantidos dentro do SIGAD.

{req:7.8.2|O} Um SIGAD tem que registrar a identificação do autor como metadado de autenticação do documento após verificação da senha do usuário.

{req:7.8.3|AD} É altamente desejável que um SIGAD faça uso de *checksum* para apoiar a verificação da integridade do documento que foi autenticado após confirmação de senha.

<!-- p.92 -->

### 7.9 Criptografia

Criptografia é um método de codificação de documentos segundo um código secreto (chave), de modo que não possam ser apresentados de forma legível ou inteligível por uma aplicação e somente usuários autorizados sejam capazes de restabelecer sua forma original.

Esta seção trata dos serviços de segurança apoiados em criptografia. Estes requisitos só são aplicáveis a organizações em que há elevada necessidade de garantia de sigilo. Assim, esse conjunto de requisitos como um todo é facultativo e a adoção e a obrigatoriedade apontadas nesta seção devem ser seguidas quando, e somente quando, um SIGAD fizer uso de criptografia.

É importante salientar que, no uso de criptografia em documentos que apresentam longa temporalidade, devem ser tomadas medidas administrativas para garantir a manutenção do sigilo e do acesso. Esses documentos não devem ser armazenados criptografados. Alguns fatores que põem em risco a criptografia no longo prazo são o comprometimento ou obsolescência da chave, indisponibilidade do portador da chave e evoluções tecnológicas.

É importante lembrar mais uma vez que o Conselho Internacional de Arquivos define como longo prazo para documentos digitais um período de mais de cinco anos contados a partir da data de produção.[^47]

{req:7.9.1|O} Um SIGAD tem que usar criptografia no armazenamento, na transmissão e na apresentação de documentos arquivísticos digitais ao implementar a política de sigilo.

{req:7.9.2|O} Um SIGAD tem que limitar o acesso aos documentos cifrados somente àqueles usuários portadores da chave de decifração.

{req:7.9.3|O} Um SIGAD tem que registrar os seguintes metadados sobre um documento cifrado:
- indicação sobre se está cifrado ou não;
- algoritmos usados na cifração;
- identificação do remetente;
- identificação do destinatário.

{req:7.9.4|AD} É altamente desejável que um SIGAD possa assegurar a captura de documentos cifrados, diretamente, de uma aplicação de *software* que disponha da funcionalidade de cifração.

{req:7.9.5|O} Somente usuários autorizados têm que ser capazes de realizar as operações a seguir:
- incluir, remover ou alterar parâmetros dos algoritmos criptográficos instalados no SIGAD;
- incluir, remover ou substituir chaves criptográficas de programas ou usuários do SIGAD;
- cifrar e alterar a criptografia de documentos;
- remover a criptografia de um documento.
*A remoção da cifração pode ocorrer quando sua manutenção resultar na indisponibilidade do documento. Por exemplo, se a chave de cifração/decifração estiver embarcada em* hardware *inviolável cuja vida útil esteja prestes a se esgotar ou se o documento for desclassificado.*

<!-- p.93 -->

{req:7.9.6|O} Em caso de remoção da cifração do documento, os seguintes metadados adicionais têm que ser registrados na trilha de auditoria:
- data e hora da remoção da cifração;
- identificação do executor da operação;
- motivo da remoção da cifração.

{req:7.9.7|AD} É altamente desejável que um SIGAD possua arquitetura capaz de receber atualizações tecnológicas no que se refere à plataforma criptográfica.

### 7.10 Acompanhamento de mudança de suporte ou de local

Durante seu ciclo de vida, os documentos arquivísticos digitais e seus respectivos metadados podem ser deslocados de um suporte (ou de um local) para outro, à medida que seu uso decresce e/ou se modifica. Essa mudança tanto pode ser interna, implicando, por exemplo, o deslocamento de armazenamento on-line para armazenamento off-line, como externa, envolvendo o deslocamento para outra instituição. É necessário um recurso de acompanhamento a fim de se registrar a mudança de local, para facilitar o acesso e cumprir requisitos regulamentares.

{req:7.10.1|AD} É altamente desejável que um SIGAD seja capaz de manter, para cada documento ou dossiê/processo, o histórico das mudanças de mídia sofridas por esse documento ou dossiê/processo.

{req:7.10.2|O} Um SIGAD tem que fornecer um recurso de acompanhamento para monitorar e registrar informações acerca do local atual e do deslocamento de dossiês/processos digitais e não digitais.

{req:7.10.3|O} A função de acompanhamento de mudança de suporte ou de local tem que registrar metadados que incluam:
- identificador do documento atribuído pelo SIGAD;
- localização atual e localizações anteriores (definidas pelo usuário);
- data e hora do envio/deslocamento;
- data e hora da recepção no novo local;
- destinatário;
- usuário responsável pela mudança de suporte ou de local (sempre que for adequado);
- método da mudança de suporte ou de local.

<!-- p.94 -->

### 7.11 Autoproteção

Num ambiente digital, a autoproteção consiste na capacidade do sistema informatizado de verificar a integridade de programas e dados de controle como uma medida de proteção inicial. As técnicas de autoproteção aumentam a confiança no funcionamento correto dos programas de computador.

Esta seção trata dos requisitos relativos à capacidade do SIGAD de se autoproteger contra erros, falhas ou ataques ao próprio sistema.

Além dos requisitos de autoproteção, o SIGAD deve interagir com outros sistemas de proteção, tais como antivírus, *anti-spyware* e *firewall*.

{req:7.11.1|AD} É altamente desejável que um SIGAD faça a verificação de vírus ou pragas antes da efetivação da captura.

{req:7.11.2|AD} É altamente desejável que um SIGAD tenha dispositivos e procedimentos que reduzam a possibilidade de erros, falhas e descontinuidades no seu funcionamento, capazes de causar danos ou perdas aos documentos arquivísticos digitais.

{req:7.11.3|O} Após falha ou descontinuidade do SIGAD, quando a recuperação automática não for possível, um SIGAD tem que ser capaz de entrar em modo de manutenção, no qual é oferecida a possibilidade de restaurar o SIGAD para um estado seguro. \
*Na restauração ao estado seguro, um SIGAD deve ser capaz de garantir a recuperação de perdas ocorridas, inclusive dos documentos de transações mais recentes.*

{req:7.11.4|AD} É altamente desejável que um SIGAD garanta que os dados de segurança, quando replicados, sejam consistentes. \
*Permissões de controle de acesso, chaves criptográficas e parâmetros de algoritmos criptográficos são exemplos de dados de segurança.*

{req:7.11.5|O} Um SIGAD tem que preservar um estado seguro de funcionamento, interrompendo completamente a interação com usuários comuns, quando ocorrer um dos erros a seguir:
- falha de comunicação entre cliente e servidor;
- perda de integridade das informações de controle de acesso;
- falta de espaço para registro nas trilhas de auditoria.

{req:7.11.6|AD} Quando não for possível escrever na trilha de auditoria, é altamente desejável que um SIGAD impeça toda operação de qualquer usuário e passe para o modo de manutenção.

{req:7.11.7|F} Um SIGAD pode atribuir a cada componente digital do documento, no momento da captura, um código de manutenção de integridade baseado em criptografia robusta.

<!-- p.95 -->

### 7.12 Alterar, apagar e truncar documentos arquivísticos digitais

Os documentos arquivísticos completos não podem, em regra, ser alterados e eliminados, exceto no término do seu ciclo de vida num SIGAD. No entanto, os administradores podem precisar apagar documentos arquivísticos para corrigir erros de usuário (p. ex., declarar documentos de arquivo no dossiê/processo errado) ou para cumprir requisitos jurídicos no âmbito da legislação sobre proteção de dados. A ação de eliminar pode ter um dos significados a seguir:
- eliminação definitiva;
- retenção, acompanhada de anotação nos metadados do documento arquivístico, informando que ele não está mais sob o controle da gestão de documentos arquivísticos.

A capacidade de apagar documentos tem que ser, rigorosamente, controlada para proteger a integridade dos documentos arquivísticos. Todas as informações referentes a essa ação têm que ser registradas na trilha de auditoria, e elementos indicativos da existência dos documentos arquivísticos apagados têm que permanecer nos dossiês afetados.

Às vezes, os administradores têm necessidade de publicar ou disponibilizar documentos arquivísticos que contêm informações sigilosas (seja em consequência de legislação sobre proteção de dados, seja por questões de segurança ou segredo comercial etc.). Por esse motivo, aos administradores têm que ser dada a possibilidade de retirar a informação sensível, sem afetar o documento arquivístico correspondente. Esse processo é chamado de corte, e o SIGAD armazena o documento original e a cópia truncada (produto do corte).

{req:7.12.1|O} Um SIGAD tem que permitir, a um administrador autorizado, anular a operação em caso de erro do usuário ou do sistema. \
*Anular uma operação não significa apagar um documento arquivístico capturado pelo SIGAD.* \
*A anulação da eliminação definitiva de documentos, por ser irreversível, não é possível.*

{req:7.12.2|AD} É altamente desejável que um SIGAD, para evitar erros irrecuperáveis, iniba a eliminação (permanente ou lógica) de grupos ou lotes de documentos fora do processo regular de eliminação previsto na tabela de temporalidade e destinação de documentos.

{req:7.12.3|O} Em situações excepcionais, o administrador tem que ser autorizado a apagar ou corrigir dossiês/processos, volumes e documentos. Nesse caso, um SIGAD tem que:
- registrar integralmente a ação de apagar ou corrigir na trilha de auditoria;
- produzir um relatório de anomalias para o administrador;
- eliminar todo o conteúdo de um dossiê/processo ou volume, quando forem eliminados;
- garantir que nenhum documento seja eliminado se tal ação resultar na alteração de outro documento arquivístico;
- informar o administrador sobre a existência de ligação entre um dossiê/processo ou documento prestes a ser apagado e qualquer outro dossiê/processo ou documento, solicitando confirmação antes de concluir a operação;
- manter a integridade total do metadado, a qualquer momento.

{req:7.12.4|O} Em caso de erro na inserção de metadados, o administrador terá que corrigi-lo, e o SIGAD tem que registrar essa ação na trilha de auditoria.

<!-- p.96 -->

{req:7.12.5|O} Um SIGAD tem que permitir a um usuário autorizado fazer uma cópia truncada de um documento, com o objetivo de não alterar o original. \
*Se o SIGAD não fornecer, diretamente, esses recursos, tem que permitir que outros pacotes de* software *os proporcionem.*

{req:7.12.6|O} Um SIGAD tem que possibilitar a ocultação de informação sigilosa contida no documento original, permitindo:
- retirada de páginas de um documento;
- adição de retângulos opacos para ocultar nomes ou palavras sensíveis;
- quaisquer outros recursos necessários para formatos de vídeo ou áudio, caso existam.
*É essencial que, quando os recursos para truncar documentos forem empregados, nenhuma informação retirada ou ocultada seja passível de visualização na cópia truncada, na tela, nem quando impressa ou reproduzida por meios audiovisuais, independentemente da utilização de quaisquer recursos, tais como rotação, variação focal ou qualquer outra manipulação.*

{req:7.12.7|O} Quando uma cópia truncada é produzida, um SIGAD tem que registrar essa ação nos metadados do documento e da cópia truncada, incluindo, pelo menos, data, hora, motivo e quem a produziu.

{req:7.12.8|AD} É altamente desejável que um SIGAD registre uma referência cruzada a uma cópia truncada nos mesmos dossiês/processos e documentos em que se encontra o documento original.

{req:7.12.9|O} Um SIGAD tem que armazenar, na trilha de auditoria, qualquer alteração efetuada para satisfazer os requisitos desta seção.

[^45]: Lei n. 13.709, de 14 de agosto de 2018. Inciso II do art. 5º que define “dado pessoal sensível: dado pessoal sobre origem racial ou étnica, convicção religiosa, opinião política, filiação a sindicato ou a organização de caráter religioso, filosófico ou político, dado referente à saúde ou à vida sexual, dado genético ou biométrico, quando vinculado a uma pessoa natural”. Disponível em: http://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/L13709.htm. Acesso em: 24 jan. 2020.

[^46]: Ver DOC_ICP-11, 12, 13 e 14. Disponível em: https://www.gov.br/iti/pt-br/assuntos/legislacao/documentos-principais.

[^47]: Ver CONSELHO INTERNACIONAL DE ARQUIVOS, 2005, p. 41.
