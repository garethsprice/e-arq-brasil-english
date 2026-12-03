<!-- p.122 -->

## 1 Documento

Estas informações referem-se à identidade e à integridade (componentes da autenticidade) do documento e apoiam sua identificação no sistema de gestão arquivística de documentos.

Alguns elementos de metadados de identificação devem ser aplicados nos três, em dois ou em apenas um dos níveis de agregação (processo/dossiê, volume e documento). A tabela descritiva a seguir indica o nível de agregação a ser aplicado.

### 1.1 Identificador do documento

| Designação | Identificador do documento |
| Rótulo | `earq.documento.id` |
| Definição | Identificador único atribuído pelo SIGAD ao documento no ato de sua captura[^52] para o sistema. |
| Objetivo | Identificar de forma unívoca o documento para que o SIGAD possa gerenciá-lo. |
| Aplica-se a | Processo/dossiê: NA – ver elemento 1.4 (Identificador do processo/dossiê)<br>Volume: NA – ver elemento 1.6 (Identificador do volume)<br>Documento: O |
| Repetibilidade | Processo/dossiê: -<br>Volume: -<br>Documento: Não repetível |
| Nota de aplicação | Aplicável no âmbito do SIGAD.<br>Esse identificador tem de ser unívoco e persistente.<br>Esse metadado deve ser registrado de forma estruturada, em dois subelementos, conforme a seguir:<br>documento.idTipo<br>documento.idValor<br>Caso seja utilizado somente um tipo de identificador no SIGAD, não é necessário explicitá-lo, bastando registrar o valor do identificador.<br>Pode ser um elemento identificador simples e conter um componente para localização em ambiente eletrônico. |
| Exemplos | documento.idTipo: *handle*[^53]<br>documento.idValor: *loc.music/gottlieb.09601*<br>documento.idTipo: *identificador institucional*<br>documento.idValor: *CD269/CD269/70/10596.PCD* |
| Regra de preenchimento | Deve, preferencialmente, ser gerado de forma automática pelo SIGAD.<br>As instituições devem seguir normas específicas em seu âmbito de atuação ou esfera de competência para geração desse identificador. |
| Requisito | 2.1.4 / 2.1.6 / 2.1.8 / 4.2.6 / 5.5.2 / 7.10.3 |
| Equivalência | e-PMG: identificador.idDoSistema (*identifier.systemID*) |

<!-- p.123 -->

### 1.2 Número do documento

| Designação | Número do documento |
| Rótulo | `earq.documento.numero` |
| Definição | Número ou código alfanumérico atribuído ao documento no ato da sua produção. |
| Objetivo | Permitir a identificação precisa de um documento. |
| Aplica-se a | Processo/dossiê: NA – ver elemento 1.5 (Número de protocolo do processo)<br>Volume: NA – ver elemento 1.7 (Número do volume)<br>Documento: OA |
| Repetibilidade | Processo/dossiê: -<br>Volume: -<br>Documento: Não repetível |
| Nota de aplicação | Em geral é uma numeração seriada correspondente a uma espécie documental, tal como memorandos, ofícios, avisos, portarias, ordens de serviço e outros.<br>Pode ser acrescido da data de produção e da sigla do órgão produtor. |
| Exemplos | *Mem.119/COAD/DIRHU;*<br>*Ofício n. 78/2008/GABIN-AN;*<br>*Aviso 123/2008-SCT-PR.* |
| Regra de preenchimento | Deve, preferencialmente, ser gerado de forma automática pelo SIGAD.<br>As instituições devem seguir normas específicas em seu âmbito de atuação ou esfera de competência para geração desse número. |
| Requisito | 2.1.9 |
| Equivalência | -- |

<!-- p.124 -->

### 1.3 Número do protocolo

| Designação | Número do protocolo |
| Rótulo | `earq.documento.protocolo` |
| Definição | Número ou código alfanumérico atribuído ao documento no ato do seu registro no protocolo. |
| Objetivo | Permitir a identificação e o controle da tramitação do documento. |
| Aplica-se a | Processo/dossiê: NA – ver elemento 1.5 (Número de protocolo do processo)<br>Volume: NA – ver elemento 1.7 (Número do volume)<br>Documento: OA |
| Repetibilidade | Processo/dossiê: -<br>Volume: -<br>Documento: Não repetível |
| Nota de aplicação | Pode ser acrescido da data de registro.<br>Esse número deve estar visível para o usuário. |
| Exemplos | *Carta: AB/11.000/2008;*<br>*Número de protocolo: 00400.001412/2000-26.* |
| Regra de preenchimento | Os órgãos e entidades devem seguir normas específicas em seu âmbito de atuação ou esfera de competência.<br>Deve, preferencialmente, ser gerado automaticamente pelo SIGAD. |
| Requisito | 2.1.9 |
| Equivalência | -- |

<!-- p.125 -->

### 1.4 Identificador do processo/dossiê

| Designação | Identificador do processo/dossiê |
| Rótulo | `earq.processoDossie.id` |
| Definição | Identificador único atribuído pelo SIGAD ao processo ou dossiê no ato de sua captura para o sistema. |
| Objetivo | Identificar de forma unívoca e persistente o processo ou dossiê para que o SIGAD possa gerenciá-lo.<br>Estabelecer a relação entre o processo ou dossiê e os volumes e documentos que os integram. |
| Aplica-se a | Processo/dossiê: O<br>Volume: NA<br>Documento: NA |
| Repetibilidade | Processo/dossiê: Não repetível<br>Volume: -<br>Documento: - |
| Nota de aplicação | Aplicável no âmbito do SIGAD.<br>Pode ser um elemento identificador simples e conter um componente para localização em ambiente eletrônico.<br>Esse identificador não está disponível para o usuário. É um controle interno do sistema.<br>Esse identificador tem de ser unívoco e persistente. |
| Exemplos | -- |
| Regra de preenchimento | Deve, preferencialmente, ser gerado automaticamente pelo SIGAD.<br>As instituições devem seguir normas específicas em seu âmbito de atuação ou esfera de competência. |
| Requisito | 2.1.6 / 2.1.8 / 4.2.6 / 5.5.2 |
| Equivalência | e-PMG: identificador.idDoSistema (*identifier.systemID*) |

<!-- p.126 -->

### 1.5 Número de protocolo do processo

| Designação | Número de protocolo do processo |
| Rótulo | `earq.processo.protocolo` |
| Definição | Número ou código alfanumérico de registro no protocolo do processo. |
| Objetivo | Identificar o número de registro no protocolo do processo.<br>Permitir o controle dos registros de autuações de processos.<br>Permitir a pesquisa sobre processos. |
| Aplica-se a | Processo: O – ver elemento 1.3 (Número do protocolo)<br>Volume: NA<br>Documento: NA – ver elemento 1.2 (Número do documento) |
| Repetibilidade | Processo: Não repetível<br>Volume: -<br>Documento: - |
| Nota de aplicação | Em alguns casos o número de registro no protocolo do documento avulso é atribuído seguindo a mesma sistemática do processo. Assim, os metadados 1.5 e 1.3 podem ser tratados como o mesmo elemento de metadados e registrados no mesmo campo.<br>Dossiê não recebe número de protocolo. |
| Exemplos | *Processo n. 00302.000125/2008;*<br>*Processo n. 04060.001412/2000-26.* |
| Regra de preenchimento | As instituições devem seguir normas específicas em seu âmbito de atuação ou esfera de competência.<br>Deve, preferencialmente, ser gerado automaticamente pelo SIGAD. |
| Requisito | 2.1.9 |
| Equivalência | -- |

<!-- p.127 -->

### 1.6 Identificador do volume

| Designação | Identificador do volume |
| Rótulo | `earq.volume.id` |
| Definição | Identificador único atribuído ao volume do processo ou dossiê no ato de sua captura para o SIGAD. |
| Objetivo | Identificar de forma unívoca o volume do processo ou dossiê para que o SIGAD possa gerenciá-lo.<br>Estabelecer a relação entre o processo ou dossiê e os volumes e documentos que os integram. |
| Aplica-se a | Processo/dossiê: NA – ver elemento 1.4 (Identificador do processo/dossiê)<br>Volume: O<br>Documento: NA – ver elemento 1.1 (Identificador do documento) |
| Repetibilidade | Processo/dossiê: -<br>Volume: Não repetível<br>Documento: - |
| Nota de aplicação | Aplicável no âmbito do SIGAD. Deve, preferencialmente, ser gerado automaticamente pelo SIGAD.<br>Pode ser um elemento identificador simples e conter um componente para localização em ambiente eletrônico.<br>É recomendável que possa se integrar a sistemas de identificadores persistentes.<br>O identificador de volume não se aplica aos documentos avulsos, ou seja, os que não foram inseridos em processos ou dossiês. |
| Exemplos | -- |
| Regra de preenchimento | Deve, preferencialmente, ser gerado automaticamente pelo SIGAD.<br>As instituições devem seguir normas específicas em seu âmbito de atuação ou esfera de competência. |
| Requisito | 2.1.6 / 2.1.8 / 4.2.6 / 5.4 / 5.5.2 |
| Equivalência | e-PMG: identificador.idDoSistema (*identifier.systemID*) |

<!-- p.128 -->

### 1.7 Número do volume

| Designação | Número do volume |
| Rótulo | `earq.volume.numero` |
| Definição | Número de registro do volume do processo ou dossiê. |
| Objetivo | Identificar o volume do processo ou dossiê. |
| Aplica-se a | Processo/dossiê: NA – ver elemento 1.5 (Número de protocolo do processo)<br>Volume: O<br>Documento: NA – ver elemento 1.2 (Número do documento) |
| Repetibilidade | Processo/dossiê: -<br>Volume: Não repetível<br>Documento: - |
| Nota de aplicação | O controle de volumes deve obedecer às normas das instituições. |
| Exemplos | -- |
| Regra de preenchimento | Deve, preferencialmente, ser gerado automaticamente pelo SIGAD. |
| Requisito | Ver seção 5.4 (Volumes: abertura, encerramento e metadados) |
| Equivalência | -- |

<!-- p.129 -->

### 1.8 Tipo de meio

| Designação | Tipo de meio |
| Rótulo | `earq.documento.meio`<br>`earq.processo.meio` |
| Definição | Identificação do meio do documento/volume/processo/dossiê: *digital, não digital* ou *híbrido*. |
| Objetivo | Identificar se o documento/volume/processo/dossiê é digital, não digital ou híbrido para controlar as relações entre os meios e o monitoramento de preservação. |
| Aplica-se a | Processo/dossiê: F<br>Volume: NA<br>Documento: O |
| Repetibilidade | Processo/dossiê: Não repetível<br>Volume: -<br>Documento: Não repetível |
| Nota de aplicação | No documento/volume/processo/dossiê híbrido, os relacionamentos deverão ser registrados para identificar a parte não digital e a parte digital.<br>Ver elemento *1.29* (Relação com outros documentos). |
| Exemplos | -- |
| Regra de preenchimento | -- |
| Requisito | 2.4 / 3.2.13 / 5.5.1 / 5.5.2 |
| Equivalência | Nobrade: 1.5 Dimensão e suporte / 4.4 Características físicas e requisitos técnicos |

<!-- p.130 -->

### 1.9 Status

| Designação | Status |
| Rótulo | `earq.documento.status` |
| Definição | Indicação do grau de formalização do documento:<br>*minuta* - versão preliminar do documento;<br>*original* – primeiro documento completo e efetivo;<br>*cópia* – resultado da reprodução do documento. |
| Objetivo | Identificar o grau de formalização do documento e as relações existentes entre os originais, as minutas e as cópias.<br>Manter um controle sobre a disposição de cópias. |
| Aplica-se a | Processo/dossiê: NA<br>Volume: NA<br>Documento: O |
| Repetibilidade | Processo/dossiê: -<br>Volume: -<br>Documento: Não repetível |
| Nota de aplicação | Deverá haver relacionamento entre os vários graus de formalização dos documentos.<br>A organização deverá ter um plano de organização e registro do status dos documentos e da forma de relacioná-los.<br>No caso do SIGAD apoiar a elaboração de documentos, o metadado status registra o grau de formalização do documento: minuta, quando ainda está sendo elaborado; original, quando se torna completo e efetivo; cópia, quando é feita uma reprodução a partir do original. Em geral, as minutas não são capturadas, ou seja, não são registradas e arquivadas no espaço geral. No entanto, em alguns casos, minutas de documentos avulsos são inseridas em um processo/dossiê, para fins de análise e prosseguimento da ação. |
| Exemplos | -- |
| Regra de preenchimento | Deve, preferencialmente, ser gerado automaticamente pelo SIGAD.<br>Valores sugeridos: minuta, original, cópia. |
| Requisito | 6.2.1 |
| Equivalência | -- |

<!-- p.131 -->

### 1.10 Identificador de versão

| Designação | Identificador de versão |
| Rótulo | `earq.documento.versao` |
| Definição | Identificação da versão do documento. |
| Objetivo | Identificar a versão do documento e estabelecer a relação entre as versões anteriores e posteriores. |
| Aplica-se a | Processo/dossiê: NA<br>Volume: NA<br>Documento: OA |
| Repetibilidade | Processo/dossiê: -<br>Volume: -<br>Documento: Não repetível |
| Nota de aplicação | Registrar informações relativas a: identificador da versão, descrição de alterações, data/hora da produção da versão e da transmissão, e o relacionamento entre as versões.<br>Versões de documentos podem integrar processos e/ou dossiês. |
| Exemplos | -- |
| Regra de preenchimento | É recomendável que seja gerado automaticamente pelo SIGAD. |
| Requisito | 2.1.4 / 2.1.17 / 6.2.2 |
| Equivalência | e-PMG: identificador.versao |

<!-- p.132 -->

### 1.11 Título

| Designação | Título |
| Rótulo | `dc.title` |
| Definição | Elemento de descrição que nomeia o documento ou processo/dossiê. Pode ser formal ou atribuído:<br>*formal* - designação registrada no documento;<br>*atribuído* - designação providenciada para identificação de um documento formalmente desprovido de título. |
| Objetivo | Identificar o documento.<br>Servir como elemento de acesso ao documento. |
| Aplica-se a | Processo/dossiê: F<br>Volume: NA<br>Documento: O |
| Repetibilidade | Processo/dossiê: Não repetível<br>Volume: -<br>Documento: Não repetível |
| Nota de aplicação | -- |
| Exemplos | *Processo de aquisição de equipamentos de informática;*<br>*Balancete da Universidade ACD 2007.* |
| Regra de preenchimento | Cada instituição deverá fixar critérios para títulos atribuídos. |
| Requisito | 2.1.4 / 4.2.6 / 5.5.2 |
| Equivalência | Nobrade: 1.2 Título<br>e-PMG: Título (*Title*)<br>Dublin Core: Título (*dc.title*) |

<!-- p.133 -->

### 1.12 Descrição

| Designação | Descrição |
| Rótulo | `dc.description` |
| Definição | Exposição concisa do conteúdo do documento, processo ou dossiê. |
| Objetivo | Identificar o conteúdo do documento.<br>Facilitar a pesquisa. |
| Aplica-se a | Processo/dossiê: F<br>Volume: NA<br>Documento: F |
| Repetibilidade | Processo/dossiê: Não repetível<br>Volume: -<br>Documento: Não repetível |
| Nota de aplicação |  |
| Exemplos | *Convênio de cooperação para desenvolvimento de aplicações do laser entre a instituição A e a instituição B, com recursos do Programa Nacional ABC.* |
| Regra de preenchimento | Cada instituição deverá fixar critérios e modelos com elementos básicos para a elaboração da descrição. |
| Requisito | 2.1.4 / 2.1.10 |
| Equivalência | e-PMG: Descrição (*description.abstract*)<br>Dublin Core: Descrição (*dc.description*) |

<!-- p.134 -->

### 1.13 Assunto

| Designação | Assunto |
| Rótulo | `dc.subject` |
| Definição | Palavras-chave que representam o conteúdo do documento.<br>Diferente do já estabelecido no código de classificação. |
| Objetivo | Referir de forma sucinta o teor geral do documento. |
| Aplica-se a | Processo/dossiê: F<br>Volume: NA<br>Documento: F |
| Repetibilidade | Processo/dossiê: Repetível<br>Volume: -<br>Documento: Repetível |
| Nota de aplicação | As instituições devem definir sua política de indexação. |
| Exemplos | -- |
| Regra de preenchimento | Pode ser de preenchimento livre ou com o uso de vocabulário controlado ou tesauro. |
| Requisito | 2.1.4 / 2.1.10 / 4.2.6 |
| Equivalência | e-PMG: Assunto.palavra-chave (*subject.keyword*)<br>Dublin Core: Assunto (*dc.subject*) |

<!-- p.135 -->

### 1.14 Autor

| Designação | Autor |
| Rótulo | `earq.documento.autor`<br>`earq.processo.autor` |
| Definição | Pessoa física ou jurídica com autoridade para emitir o documento e em cujo nome ou sob cuja ordem ou responsabilidade o documento é emitido. |
| Objetivo | Identificar o autor do documento.<br>Fornecer informação sobre o contexto de produção do documento.<br>Demonstrar a autenticidade de um documento, indicando o responsável direto pela sua produção. |
| Aplica-se a | Processo/dossiê: O<br>Volume: NA<br>Documento: O |
| Repetibilidade | Processo/dossiê: Repetível<br>Volume: -<br>Documento: Repetível |
| Nota de aplicação | Não confundir com autor de processo judicial (autor x réu). |
| Exemplos | *Santos, José ou José Santos*<br>*Ministério da Justiça* |
| Regra de preenchimento | As instituições devem estabelecer normas para controlar as entradas de nomes. |
| Requisito | 2.1.4 / 4.2.6 |
| Equivalência | Nobrade: 1.2 Título[^54]<br>e-PMG: criador.autor (*creator.autor*) |

<!-- p.136 -->

### 1.15 Destinatário

| Designação | Destinatário |
| Rótulo | `earq.documento.destinatario`<br>`earq.processo.destinatario` |
| Definição | Pessoa física e/ou jurídica a quem foi dirigida a informação contida no documento.<br>Pode ser nominal ou geral:<br>*nominal* – pessoas específicas;<br>*geral* – refere-se a uma entidade maior, indeterminada. Ex.: cidadãos, povo, estudantes, a quem possa interessar, a todos os envolvidos. |
| Objetivo | Identificar o destinatário do documento.<br>Fornecer informação sobre o contexto de produção do documento.<br>Demonstrar a autenticidade de um documento, indicando a quem ele é dirigido. |
| Aplica-se a | Processo/dossiê: F<br>Volume: NA<br>Documento: O |
| Repetibilidade | Processo/dossiê: Repetível<br>Volume: -<br>Documento: Repetível |
| Nota de aplicação | -- |
| Exemplos | *Santos, José ou José Santos*<br>*Ministério da Economia*<br>*Cidadãos brasileiros* |
| Regra de preenchimento | As instituições devem estabelecer normas para controlar as entradas de nomes. |
| Requisito | 2.1.4 |
| Equivalência | e-PMG: Destinatário (*addressee*) |

<!-- p.137 -->

### 1.16 Originador

| Designação | Originador |
| Rótulo | `earq.documento.originador` |
| Definição | Pessoa física ou jurídica designada no endereço eletrônico ou login em que o documento é gerado e/ou enviado. |
| Objetivo | Identificar o originador do documento.<br>Fornecer informação sobre o contexto de produção do documento.<br>Demonstrar a autenticidade de um documento, indicando o responsável legal pela sua emissão. |
| Aplica-se a | Processo/dossiê: NA<br>Volume: NA<br>Documento: OA |
| Repetibilidade | Processo/dossiê: -<br>Volume: -<br>Documento: Não repetível |
| Nota de aplicação | Aplica-se quando o nome do originador for diferente do nome do autor ou do redator. |
| Exemplos | *Santos, José ou José Santos* |
| Regra de preenchimento | As instituições devem estabelecer normas para controlar as entradas de nomes. |
| Requisito | 2.1.4 / 4.2.6 |
| Equivalência | -- |

<!-- p.138 -->

### 1.17 Redator

| Designação | Redator |
| Rótulo | `earq.documento.redator` |
| Definição | Responsável pela elaboração do conteúdo do documento. |
| Objetivo | Identificar o redator do documento.<br>Fornecer informação sobre o contexto de produção do documento.<br>Demonstrar a autenticidade de um documento, indicando o responsável pela articulação de seu conteúdo. |
| Aplica-se a | Processo/dossiê: NA<br>Volume: NA<br>Documento: O |
| Repetibilidade | Processo/dossiê: -<br>Volume: -<br>Documento: Repetível |
| Nota de aplicação | Registrar mesmo quando o nome do redator for igual ao nome do autor. |
| Exemplos | *Santos, José ou José Santos* |
| Regra de preenchimento | As instituições devem estabelecer normas para controlar as entradas de nomes. |
| Requisito | 2.1.4 / 4.2.6 |
| Equivalência | -- |

<!-- p.139 -->

### 1.18 Interessado

| Designação | Interessado |
| Rótulo | `earq.documento.interessado` |
| Definição | Nome e/ou identificação da pessoa física ou jurídica que tem envolvimento ou a quem interessa o assunto do documento. |
| Objetivo | Facilitar a pesquisa. |
| Aplica-se a | Processo/dossiê: O<br>Volume: NA<br>Documento: NA |
| Repetibilidade | Processo/dossiê: Repetível<br>Volume: -<br>Documento: - |
| Nota de aplicação | O interessado pode ser qualificado como, por exemplo: réu, vítima, inventariante, inventariado, apelante, apelado, requerente, solicitante.<br>Esse metadado deve ser registrado de forma estruturada, em dois subelementos, conforme a seguir:<br>interessadoNome<br>interessadoTipo |
| Exemplos | interessadoId: *José da Silva*<br>interessadoTipo: solicitante<br>interessadoId: *987.745.465-73 (CPF)*<br>interessadoTipo: requerente<br>interessadoId: *59873/0001-38 (CNPJ)*<br>interessadoTipo: apelado<br>interessadoId: *8783000238 (número de matrícula)*<br>interessadoTipo: vítima |
| Regra de preenchimento | As instituições devem estabelecer normas para controlar as entradas de nomes.<br>Pode-se fazer o cadastro de interessados internos da organização por categorias para facilitar o registro automático, com dados de identificação. Ex.: número de matrícula, nome, documento de identificação. |
| Requisito | 2.1.5 / 4.2.6 |
| Equivalência | -- |

<!-- p.140 -->

### 1.19 Identificador do componente digital

| Designação | Identificador do componente digital |
| Rótulo | `earq.componente.id` |
| Definição | Identificador dos componentes digitais que integram o documento. |
| Objetivo | Estabelecer a relação entre o documento e os componentes digitais necessários para apresentá-lo. |
| Aplica-se a | Processo/dossiê: NA<br>Volume: NA<br>Documento: O |
| Repetibilidade | Processo/dossiê: -<br>Volume: -<br>Documento: Repetível |
| Nota de aplicação | Um documento pode ser formado por um ou mais componentes digitais, que são os componentes físicos do documento. De forma geral, pode se dizer que os componentes digitais são os arquivos de computador que formam um documento.<br>Cada componente deve ser identificado individualmente a fim de que o documento possa ser recuperado de maneira completa. |
| Exemplos | *Um documento multimídia pode estar armazenado em diversos arquivos com as informações de texto, imagens, som e relação entre eles. É necessário que o sistema computacional leia cada um deles para apresentá-lo ao usuário.*<br>*Um documento em formato .pdf com assinatura digital externa a ele, armazenado em dois componentes digitais.*<br>*A mesma situação aplica-se a documentos estruturados em bases de dados.* |
| Regra de preenchimento | Deve ser preenchido a partir do metadado Identificador do componente digital: componente.Id. |
| Requisito | 2.1.6 / 2.1.8 / 2.1.20 |
| Equivalência | -- |

<!-- p.141 -->

### 1.20 Gênero

| Designação | Gênero |
| Rótulo | `earq.documento.genero` |
| Definição | Indica o gênero documental, ou seja, a configuração da informação no documento de acordo com o sistema de signos utilizado na comunicação do documento. |
| Objetivo | Monitorar os diversos gêneros documentais de um acervo para fins de gestão arquivística.<br>Facilitar a pesquisa. |
| Aplica-se a | Processo/dossiê: NA<br>Volume: NA<br>Documento: F |
| Repetibilidade | Processo/dossiê: --<br>Volume: --<br>Documento: Não repetível |
| Nota de aplicação | -- |
| Exemplos | *Audiovisual; textual; cartográfico; iconográfico; multimídia.* |
| Regra de preenchimento | É necessário que a instituição elabore uma tabela com os gêneros e suas designações, para facilitar sua indicação no registro. |
| Requisito | 2.1.4 |
| Equivalência | Nobrade: 1.5 Dimensão e suporte[^55]<br>e-PMG: Tipo[^56] (*type*) |

<!-- p.142 -->

### 1.21 Espécie

| Designação | Espécie |
| Rótulo | `earq.documento.especie` |
| Definição | Indica a espécie documental, ou seja, a configuração da informação no documento de acordo com a disposição e a natureza das informações nele contidas. |
| Objetivo | Complementar a descrição do documento ou a identificação de título.<br>Facilitar a pesquisa. |
| Aplica-se a | Processo/dossiê: NA<br>Volume: NA<br>Documento: F |
| Repetibilidade | Processo/dossiê: -<br>Volume: -<br>Documento: Não repetível |
| Nota de aplicação | As instituições podem preparar, como instrumento complementar de gestão, glossários de espécies de documentos que são produzidos no cumprimento de suas funções e atividades. A existência de tabelas pode facilitar o registro desse elemento.<br>Relaciona-se com tipo documental; descrição e título. |
| Exemplos | *Processo; ofício; ata; relatório; projeto; prontuário.* |
| Regra de preenchimento | -- |
| Requisito | 2.1.4 |
| Equivalência | Nobrade: 1.5 Dimensão e suporte[^57] |

<!-- p.143 -->

### 1.22 Tipo

| Designação | Tipo |
| Definição | Indica o tipo documental, ou seja, a configuração da espécie documental de acordo com a atividade que a gerou. |
| Objetivo | Complementar à descrição do documento ou à identificação do título.<br>Permite a pesquisa limitada a um determinado tipo. |
| Aplica-se a | Processo/dossiê: NA<br>Volume: NA<br>Documento: F |
| Repetibilidade | Processo/dossiê: -<br>Volume: -<br>Documento: Não repetível |
| Nota de aplicação | Há instituições que preparam, como instrumento complementar de gestão de seus documentos, glossários de tipos documentais que são produzidos no cumprimento de suas funções e atividades. A existência dessas tabelas pode facilitar o registro desse elemento.<br>Relaciona-se com espécie documental. |
| Exemplos | *Relatório de pesquisa; carta precatória; ofício-circular; prontuário médico; prontuário de funcionário.* |
| Regra de preenchimento | -- |
| Requisito | 2.1.4 |
| Equivalência | Nobrade: 1.5 Dimensão e suporte[^58] |

<!-- p.144 -->

### 1.23 Idioma

| Designação | Idioma |
| Rótulo | `dc.language` |
| Definição | Idioma(s) em que é expresso o conteúdo do documento. |
| Objetivo | Identificar o(s) idioma(s) do conteúdo do documento.<br>Permitir a pesquisa limitada a um determinado idioma. |
| Aplica-se a | Processo/dossiê: NA<br>Volume: NA<br>Documento: F |
| Repetibilidade | Processo/dossiê: -<br>Volume: -<br>Documento: Repetível |
| Nota de aplicação | Pode ser registrado mais de um idioma no caso de documentos multilíngues. |
| Exemplos | -- |
| Regra de preenchimento | As instituições devem, preferencialmente, utilizar padrões para identificar idiomas, como, por exemplo, a norma ISO 639-2: 1998 – *Part 2: alpha-3 code* (*Codes for the representation of names of languages*). |
| Requisito | -- |
| Equivalência | Nobrade: 4.3 Idioma<br>e-PMG: Idioma (*Language*)<br>Dublin Core: Linguagem (*dc.Language*) |

<!-- p.145 -->

### 1.24 Quantidade de folhas

| Designação | Quantidade de folhas |
| Rótulo | `earq.documento.folhaNum`<br>`earq.volume.folhaNum`<br>`earq.processo.folhaNum` |
| Definição | Indicação da quantidade de folhas de um documento. |
| Objetivo | Permitir o controle de folhas por processo e por volume.<br>Facilitar o registro e o acesso a um documento específico dentro do processo ou dossiê. |
| Aplica-se a | Processo/dossiê: OA<br>Volume: OA<br>Documento: F |
| Repetibilidade | Processo/dossiê: Não repetível<br>Volume: Não repetível<br>Documento: Não repetível |
| Nota de aplicação | Usado especialmente para gerenciamento de processos não digitais, que limitam a quantidade de folhas, sugerindo a abertura de volumes.<br>As instituições devem determinar as normas para esse tipo de ação. |
| Exemplos | -- |
| Regra de preenchimento | -- |
| Requisito | 5.3.3 / Ver seção 5.4 (Volumes: abertura, encerramento e metadados) |
| Equivalência | -- |

<!-- p.146 -->

### 1.25 Numeração sequencial dos documentos

| Designação | Numeração sequencial dos documentos |
| Rótulo | `earq.documento.sequencia` |
| Definição | Numeração sequencial dos documentos inseridos em um processo. |
| Objetivo | Ordenar os documentos em um processo.<br>Controlar a integridade do processo.<br>Facilitar a referência a um documento específico. |
| Aplica-se a | Processo/dossiê: NA<br>Volume: NA<br>Documento: OA<br>\*aplica-se somente aos documentos que integram um processo. |
| Repetibilidade | Processo/dossiê: -<br>Volume: -<br>Documento: Não repetível |
| Nota de aplicação | Usado para ordenar os documentos (e não as folhas) nos processos digitais. |
| Exemplos | -- |
| Regra de preenchimento | Devem-se numerar os documentos na ordem em que são inseridos no processo a fim de garantir sua integridade. |
| Requisito | 5.3.3 |
| Equivalência | -- |

### 1.26 Indicação de anexos

| Designação | Indicação de anexos |
| Rótulo | `earq.documento.anexo` |
| Definição | Indica se o documento tem anexos. |
| Objetivo | Registrar a existência de anexos de um determinado documento para apoiar o controle de sua integridade e facilitar o acesso. |
| Aplica-se a | Processo/dossiê: NA<br>Volume: NA<br>Documento: O |
| Repetibilidade | Processo/dossiê: -<br>Volume: -<br>Documento: Não repetível |
| Exemplos | -- |
| Regra de preenchimento | -- |
| Requisito | 2.1.4 |
| Equivalência | -- |

<!-- p.147 -->

### 1.27 Indicação de anotação

| Designação | Indicação de anotação |
| Rótulo | `earq.documento.anotacao` |
| Definição | Indica se o documento tem anotações. |
| Objetivo | Registrar a existência de anotações feitas em um documento após sua emissão, para apoiar sua autenticidade. |
| Aplica-se a | Processo/dossiê: NA<br>Volume: NA<br>Documento: O |
| Repetibilidade | Processo/dossiê: -<br>Volume: -<br>Documento: Não repetível |
| Exemplos | *Algumas anotações comuns são: ciente, circular para ciência, grifos, atribuição de tarefas.* |
| Regra de preenchimento | O sistema indica apenas se existe anotação. Os valores possíveis são: sim / não.<br>A anotação em si ***é*** registrada em outro metadado ou em campo específico e deve ser exibida junto com o documento. |
| Requisito | 2.1.4 |
| Equivalência | -- |

### 1.28 Unidade responsável pela execução da ação

| Designação | Unidade responsável pela execução da ação |
| Rótulo | `earq.documento.unidadeExecucao` |
| Definição | Registra a unidade responsável pela execução da ação registrada no documento. |
| Objetivo | Indicar a principal unidade responsável pela ação e que fica responsável pela guarda do documento antes da sua transferência, recolhimento ou eliminação. |
| Aplica-se a | Processo/dossiê: NA<br>Volume: NA<br>Documento: O |
| Repetibilidade | Processo/dossiê: -<br>Volume: -<br>Documento: Não repetível |
| Exemplos | *Setor de compras e licitação (no caso de processos de aquisição), unidade de recursos humanos (no caso de dossiê funcional), unidade de administração escolar (dossiês dos alunos).* |
| Regra de preenchimento | Preencher com o nome da unidade. |
| Requisito | 2.1.4 |
| Equivalência | -- |

<!-- p.148 -->

### 1.29 Relação com outros documentos

| Designação | Relação com outros documentos |
| Rótulo | `dc.Relation` |
| Qualificadores | `dc.Relation.isReferencedBy`<br>`dc.Relation.References`<br>Referências a outros documentos. |
|  | `dc.Relation.isPartOf`<br>`dc.Relation.hasPart`<br>Relaciona extrato de documento com o documento original. |
| Definição | Registro das relações significantes de um documento com outros documentos. |
| Objetivo | Tornar explícito o relacionamento e facilitar o processamento automático e o gerenciamento arquivístico.<br>Demonstrar a relação orgânica dos documentos.<br>Facilitar a pesquisa de informações de documentos relacionados. |
| Aplica-se a | Processo/dossiê: OA<br>Volume: NA<br>Documento: OA |
| Repetibilidade | Processo/dossiê: Repetível<br>Volume: -<br>Documento: Repetível |
| Nota de aplicação | As instituições devem estabelecer os tipos de relacionamentos que deverão ser controlados e suas restrições ou condições. Estas relações podem ser expressas das seguintes formas:<br>• referenciado ou ver também;<br>• tem extrato, é extrato de.<br>Os relacionamentos entre documento, volume e processo/dossiê são registrados em metadados específicos, tais como identificador do processo e identificador do dossiê. |
| Exemplos | -- |
| Regra de preenchimento | -- |
| Requisito | 2.1.4 / 2.1.9 / 2.4 / 12.1.21 |
| Equivalência | e-PMG: Relação (*Relation*)<br>Dublin Core: Relação (*dc.Relation*) |

<!-- p.149 -->

### 1.30 Níveis de acesso

| Designação | Níveis de acesso |
| Rótulo | `earq.nivelDeAcesso` |
| Definição | Indicação dos níveis de acesso ao documento a partir da classificação de sigilo e da proteção de dados pessoais. |
| Objetivo | Garantir o acesso somente a pessoas autorizadas. |
| Aplica-se a | Processo/dossiê: O<br>Volume: NA<br>Documento: O |
| Repetibilidade | Processo/dossiê: Repetível<br>Volume: -<br>Documento: Repetível |
| Nota de aplicação | As instituições devem estabelecer as normas para as condições de acesso e indicação de sigilo, de acordo com seu contexto e com base na legislação.<br>Relaciona-se com tabela de classificação de segurança. |
| Exemplos | *Ostensivo*<br>*Reservado*<br>*Secreto*<br>*Ultrassecreto*<br>*Sigilo fiscal*<br>*Informação pessoal*<br>*Patente* |
| Regra de preenchimento | Deve ser informado se o documento é ostensivo ou se possui algum grau de sigilo, indicando o nível de sigilo e demais hipóteses de sigilo. |
| Requisito | 2.1.4 / 7.3.1 / 7.3.2 |
| Equivalência | Nobrade: 4.1 condições de acesso<br>e-PMG:Direitos.classificacaodoGrauDesigilo (*rights.descriptor*)<br>Dublin Core: Direitos (*dc.rights*) |

<!-- p.150 -->

### 1.31 Previsão de desclassificação

| Designação | Previsão de desclassificação |
| Rótulo | `earq.documento.previsaoDesclassificacao`<br>`earq.processo.nivelDeAcesso` |
| Definição | Indicação da data prevista para término da restrição de acesso. |
| Objetivo | Permitir a identificação dos documentos que podem se tornar ostensivos por decurso de prazo. |
| Aplica-se a | Processo/dossiê: O<br>Volume: NA<br>Documento: O |
| Repetibilidade | Processo/dossiê: Não repetível<br>Volume: -<br>Documento: Não repetível |
| Nota de aplicação | -- |
| Exemplos | -- |
| Regra de preenchimento | É recomendável seguir o padrão da ISO 8601. |
| Requisito | -- |
| Equivalência | -- |

<!-- p.151 -->

### 1.32 Data de produção

| Designação | Data de produção |
| Rótulo | `dc.date.created` |
| Definição | Registro cronológico (data e hora) da produção do documento. |
| Objetivo | Indicar local e data em que foi produzido o documento. |
| Aplica-se a | Processo/dossiê: O<br>Volume: NA<br>Documento: O |
| Repetibilidade | Processo/dossiê: Não repetível<br>Volume: --<br>Documento: Não repetível |
| Nota de aplicação | -- |
| Exemplos | -- |
| Regra de preenchimento | É recomendável seguir o padrão da ISO 8601. |
| Requisito | 2.1.4 / 2.3.1 / 4.2.6 / 5.2.1 |
| Equivalência | Nobrade: 1.3 Data(s)<br>e-PMG: data.criação (*date.created*)<br>Dublin Core: Data (*dc.date.created*) |

### 1.33 Local de produção

| Designação | Local de produção |
| Rótulo | `earq.documento.local` |
| Definição | Registro do local da produção do documento, também denominado de data tópica. |
| Objetivo | Indicar local em que foi produzido o documento. |
| Aplica-se a | Processo/dossiê: NA<br>Volume: NA<br>Documento: O |
| Repetibilidade | Processo/dossiê: -<br>Volume: -<br>Documento: Não repetível |
| Nota de aplicação | -- |
| Exemplos | -- |
| Regra de preenchimento | -- |
| Requisito | 2.1.4 / 2.3.1 / 4.2.6 / 5.2.1 |
| Equivalência | Nobrade: 1.3 Data(s) |

<!-- p.152 -->

### 1.34 Classe

| Designação | Classe |
| Rótulo | `earq.classeId` |
| Definição | Identificação da classe[^59] do documento com base em um plano de classificação. |
| Objetivo | Identificar a localização intelectual do documento no âmbito da estrutura orgânica ou funcional. |
| Aplica-se a | Processo/dossiê: O<br>Volume: NA<br>Documento: O |
| Repetibilidade | Processo/dossiê: Não repetível<br>Volume: -<br>Documento: Não repetível |
| Nota de aplicação | As instituições devem estabelecer um plano de classificação para aplicar esse elemento. |
| Exemplos | -- |
| Regra de preenchimento | Pode se registrar o código e/ou o nome completo da classe em que o documento está classificado. |
| Requisito | 1.3.1 / 2.1.4 / 2.1.9 / 4.2.6 / 5.4.3 |
| Equivalência | -- |

<!-- p.153 -->

### 1.35 Destinação prevista

| Designação | Destinação prevista |
| Rótulo | `earq.documento.destinacao`<br>`earq.processo.destinacao` |
| Definição | Indicação da próxima ação de destinação (transferência, eliminação ou recolhimento) prevista para o documento, em cumprimento à tabela de temporalidade. |
| Objetivo | Apoiar o controle do ciclo de vida do documento. |
| Aplica-se a | Processo/dossiê: O<br>Volume: NA<br>Documento: O |
| Repetibilidade | Processo/dossiê: Não repetível<br>Volume: -<br>Documento: Não repetível |
| Nota de aplicação | Para a finalidade deste instrumento, considera-se a transferência como uma ação de destinação.<br>As instituições devem estabelecer uma tabela de temporalidade associada ao plano de classificação para aplicar este elemento.<br>Este elemento está relacionado ao *1.33*. |
| Exemplos | -- |
| Regra de preenchimento | Deve ser preenchido de forma automática pelo SIGAD.<br>Valores permitidos: eliminação, transferência e recolhimento. |
| Requisito | 1.3.13 / 3.1.4 / 5.4.3 |
| Equivalência | Nobrade: 3.2 Avaliação, eliminação e temporalidade[^60]<br>e-PMG: Destinação.ação (*disposal.action*) |

<!-- p.154 -->

### 1.36 Prazo de guarda

| Designação | Prazo de guarda |
| Rótulo | `earq.documento.prazoGuarda`<br>`earq.processo.prazoGuarda` |
| Definição | Indicação do prazo estabelecido em tabela de temporalidade e destinação de documentos para o cumprimento da destinação. |
| Objetivo | Apoiar o controle do ciclo de vida do documento. |
| Aplica-se a | Processo/dossiê: O<br>Volume: NA<br>Documento: O |
| Repetibilidade | Processo/dossiê: Não repetível<br>Volume: -<br>Documento: Não repetível |
| Nota de aplicação | As instituições devem estabelecer uma tabela de temporalidade e destinação de documentos associada ao plano de classificação para aplicar esse elemento.<br>Este elemento está relacionado ao *1.32*. |
| Exemplos | -- |
| Regra de preenchimento | Deve ser preenchido de forma automática pelo SIGAD. |
| Requisito | 1.3.13/ 2.1.4 / 3.1.4 / 5.4.3 |
| Equivalência | Nobrade: 3.2 Avaliação, eliminação e temporalidade[^61]<br>e-PMG: Destinação.prazoDeGuarda (*disposal.timePeriod*) |

<!-- p.155 -->

### 1.37 Localização

| Designação | Localização |
| Rótulo | `earq.documento.localização`<br>`earq.volume.localização`<br>`earq.processo.localização` |
| Definição | Local de armazenamento atual do documento.<br>Pode ser um lugar (depósito, estante, repositório digital), uma notação física. |
| Objetivo | Permitir a localização dos documentos em qualquer mídia.<br>Monitorar o armazenamento de documentos. |
| Aplica-se a | Processo/dossiê: OA<br>Volume: F<br>Documento: OA |
| Repetibilidade | Processo/dossiê: Não repetível<br>Volume: Não repetível<br>Documento: Não repetível |
| Nota de aplicação | Deve ser utilizado, obrigatoriamente, quando o documento é mantido em outra área de armazenamento, seja virtual ou física.<br>Utilizado principalmente para os documentos não digitais, para a parte não digital dos documentos híbridos. |
| Exemplos | *Depósito 201, estante 8, prateleira 2;*<br>*Caixa 3.456;*<br>*Centro de documentação do IFP, repositório alfa;*<br>*Notação XY.2540.* |
| Regra de preenchimento | As instituições devem estabelecer normas para o registro da localização dos documentos não digitais, de acordo com seu ambiente de guarda e armazenamento. |
| Requisito | 2.1.4 / 2.4.1 / 2.4.2 / 5.5.1 / 5.5.3 / 5.5.4 / 5.5.7 / 7.10.3 |
| Equivalência | e-PMG: Locao (*location*) |

[^52]: Observar a definição de captura na Parte I, seção 8.1 do e-ARQ Brasil.

[^53]: O *Handle System* é um serviço de informação que provê um identificador persistente em redes como a internet. Disponível em: www.handle.net.

[^54]: De acordo com a *Norma brasileira de descrição arquivística* – Nobrade (2006), o autor deve ser registrado como um subelemento do título. Disponível em: https://www.gov.br/conarq/pt-br/centrais-de-conteudo/publicacoes/nobrade.pdf. Acesso em: 4 fev. 2022.

[^55]: A informação de dimensão deve ser registrada associada ao gênero.

[^56]: No caso de documentos arquivísticos, deve-se informar o gênero do documento nesse elemento.

[^57]: A informação de dimensão deve ser registrada associada ao gênero, espécie ou tipo. Conforme a Nobrade, à exceção dos documentos textuais, todos os demais gêneros devem ser, preferencialmente, quantificados por espécie ou tipo.

[^58]: A informação de dimensão deve ser registrada associada ao gênero, espécie ou tipo. Conforme a Nobrade, à exceção dos documentos textuais, todos os demais gêneros devem ser, preferencialmente, quantificados por espécie ou tipo.

[^59]: O termo *classe* deverá ser entendido como designação genérica que inclui os demais níveis do plano de classificação, isto é, subclasse, grupo e subgrupo.

[^60]: Registro de informações quanto a destinação, prazos de guarda e datas para cumprimento das ações previstas relativas à unidade de descrição. Recomendado na Nobrade para documentos em idade intermediária.

[^61]: Idem ao anterior.
