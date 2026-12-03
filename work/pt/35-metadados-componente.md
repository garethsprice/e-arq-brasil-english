<!-- p.178 -->

## 5 Componente digital

Estas informações referem-se à identidade e às características do componente digital e possibilitam a identificação destes componentes no sistema de gestão arquivística de documentos, além de apoiar as ações de preservação de documentos digitais.

### 5.1 Identificador do componente digital

| Designação | Identificador do componente digital |
| Rótulo | `earq.componente.id` |
| Definição | Designação usada para identificar no SIGAD os componentes digitais que integram o documento. |
| Objetivo | Identificar de forma unívoca e persistente os componentes digitais dos documentos armazenados pelo SIGAD. Cada componente digital mantido no repositório tem que possuir um identificador único para relacioná-lo aos metadados descritivos e técnicos de forma que o SIGAD possa gerenciá-lo. |
| Obrigatoriedade | O |
| Repetibilidade | Não repetível |
| Nota de aplicação | O identificador do componente digital tem que ser único no âmbito do SIGAD. |
| Exemplos | *IU24548*<br>*10.1016/S1057-2317(03)00016-X*<br>*http://purl.oclc.org /OCLC/PURL/FAQ* |
| Regra de preenchimento | Pode ser utilizado um identificador persistente, tal como DOI,[^63] Handle System, mas isso não é obrigatório. Esta é uma decisão de implementação, e o tipo de identificador e a regra de formação deste devem estar claramente documentados. |
| Requisito | 2.1.20 |
| Equivalência | Premis:ObjectIdentifierValue |

<!-- p.179 -->

### 5.2 Nome original

| Designação | Nome original |
| Rótulo | `earq.componente.nomeOriginal` |
| Definição | Nome original do arquivo referente ao componente digital no momento em que foi capturado no SIGAD, antes de ser renomeado com o identificador do SIGAD. |
| Objetivo | Possibilitar a identificação do componente digital por meio de seu nome original devido a razões diversas: o nome utilizado dentro do SIGAD pode não ser conhecido externamente; um produtor de arquivos pode procurar um documento pelo nome original do arquivo ou, ainda, o SIGAD pode necessitar reconstruir *links* originais com objetivo de acesso. |
| Obrigatoriedade | F |
| Repetibilidade | Não repetível |
| Nota de aplicação | Quando um SIGAD está importando documento de outro SIGAD, deve-se registrar o nome original do componente para verificação posterior. |
| Exemplos | *0078NR.TIF* |
| Regra de preenchimento | O conteúdo deve ser obtido automaticamente no momento da captura do documento para o SIGAD. |
| Requisito | Ver capítulo 4 (Pesquisa, localização e apresentação dos documentos) e 8 (Preservação). |
| Equivalência | Premis:originalName |

<!-- p.180 -->

### 5.3 Tamanho

| Designação | Tamanho |
| Rótulo | `earq.componente.tamanho` |
| Definição | Informa o tamanho do componente digital em bytes. |
| Objetivo | Esta informação é útil para garantir a previsão de espaço de memória suficiente para mover ou processar arquivos, bem como para previsão de capacidade de armazenamento. |
| Obrigatoriedade | F |
| Repetibilidade | Não repetível |
| Nota de aplicação | O tamanho deve ser sempre indicado na mesma unidade (bytes), pois dessa forma fica dispensado o registro da unidade de medida. No caso de transferência desse metadado para outro sistema, é necessário que a outra parte esteja ciente da unidade de medida. |
| Exemplos | *Tamanho: 345687* |
| Regra de preenchimento | Deve ser obtido automaticamente pelo SIGAD. |
| Requisito | Ver capítulo 8 (Preservação) |
| Equivalência | Premis:size |

<!-- p.181 -->

### 5.4 *Software* de criação

| Designação | *Software* de criação |
| Rótulo | `earq.componente.softwareCriacao` |
| Definição | Informação a respeito do *software* utilizado para criar o componente digital. |
| Objetivo | Fornecer informações a respeito do *software* que criou o componente, para identificação de um *software* compatível para apresentação do documento ou para fins de conversão visando à preservação. |
| Obrigatoriedade | F |
| Repetibilidade | Não repetível |
| Nota de aplicação | Devem ser informados o nome do *software*, a versão e a data da criação do componente digital.<br>Esse metadado deve ser registrado de forma estruturada, em três subelementos, conforme a seguir:<br>earq.componente.SoftwareCriacao**Nome**<br>earq.componente.SoftwareCriacao**Versao**<br>earq.componente.SoftwareCriacao**Data** |
| Exemplos | *earq.componente.SoftwareCriacaoNome: MS Word*<br>*earq.componente.SoftwareCriacaoVersao: 7*<br>*earq.componente.SoftwareCriacaoVersao: 2009-10-06* |
| Regra de preenchimento | Pode ser extraído automaticamente do arquivo no momento da captura, uma vez que esse metadado é comumente registrado internamente no arquivo. |
| Requisito | Ver capítulo 8 (Preservação) |
| Equivalência | Premis:creatingApplicationName<br>Premis:creatingApplicationVersion<br>Premis:dateCreatedByApplication |

<!-- p.182 -->

### 5.5 Nível de composição

| Designação | Nível de composição |
| Rótulo | `earq.componente.nivelComposicao` |
| Definição | Informação sobre se o componente digital está sujeito a um ou mais processos de compressão, criptografia ou empacotamento, bem como qual é esse nível. |
| Objetivo | Fornecer informações para orientar as intervenções necessárias para o acesso ao documento. |
| Obrigatoriedade | OA |
| Repetibilidade | Não repetível |
| Nota de aplicação | Nível de composição <**0**> (zero) indica que o componente digital não está sujeito a nenhum desses processos.<br>Nível de composição <**1**> (um) ou maior indica que o componente digital foi submetido a um ou mais processos de compressão, criptografia ou empacotamento e que deve ser processado para que o documento possa ser acessado. Por exemplo, um arquivo **A** pode ser comprimido e gerar um arquivo **B**, que por sua vez é cifrado e gera um arquivo **C**. Para se ter acesso ao arquivo **A** é necessário decifrar o arquivo **C** e depois descomprimir o arquivo **B**. |
| Exemplos | *0, 1, 2, ..., desconhecido* |
| Regra de preenchimento | Zero, números inteiros positivos ou “desconhecido”. |
| Requisito | Ver capítulo 8 (Preservação) |
| Equivalência | Premis:CompositionLevel |

<!-- p.183 -->

### 5.6 Inibidor

| Designação | Inibidor |
| Rótulo | `earq.componente.inibidor` |
| Definição | Recursos que inibem o acesso, uso ou migração do componente digital. |
| Objetivo | Informar se um arquivo está criptografado, se tem proteção por senha, bem como as informações necessárias para sua decifração e acesso. |
| Obrigatoriedade | F |
| Repetibilidade | Não repetível |
| Nota de aplicação | Devem ser informados o tipo de inibidor, o alvo e a chave de acesso.<br>Esse metadado deve ser registrado de forma estruturada, em três subelementos, conforme a seguir:<br>Componente.InibidorTipo – refere-se ao método utilizado;<br>Componente.InibidorAlvo – refere-se ao conteúdo ou à função protegida pelo inibidor;<br>Componente.InibidorChave – refere-se à chave ou senha para decifração.<br>A chave deve ser indicada, quando conhecida. No entanto, não é recomendável ser armazenada na forma de texto em um banco de dados não seguro. |
| Exemplos | *Componente.InibidorTipo: DES*<br>*Componente.InibidorAlvo: All content*<br>*Componente.Inibidorchave: 65kgedr5* |
| Regra de preenchimento | Quando um documento produzido externamente ao SIGAD tem um inibidor, é preciso que estas informações sejam fornecidas como metadados e enviadas juntamente com o documento capturado.<br>Recomenda-se o uso de formas controladas para o subelemento “InibidorTipo”, preferencialmente a tabela sugerida no PREMIS Data dictionary:[^64] DES, PGP, Blowfish e Password Protection.<br>Quando o subelemento “InibidorAlvo” não é informado, assume-se que é todo o conteúdo do componente digital.<br>Recomenda-se o uso de formas controladas para o subelemento “InibidorAlvo”, preferencialmente a tabela sugerida no PREMIS Data dictionary:[^65] All content, Function:play, Function:print. |
| Requisito | Ver capítulo 8 (Preservação) |
| Equivalência | Premis:inhibitorType<br>Premis:inhibitorTarget<br>Premis:inhibitorKey |

<!-- p.184 -->

### 5.7 Formato de arquivo

| Designação | Formato |
| Rótulo | `earq.componente.formato` |
| Definição | Identificação do formato de arquivo do componente digital. |
| Objetivo | O conhecimento do formato de arquivo do componente digital é essencial para o planejamento e a implementação de diversas ações de preservação como, por exemplo, a conversão devido à obsolescência do formato. |
| Obrigatoriedade | O |
| Repetibilidade | Não repetível |
| Nota de aplicação | Esse metadado deve ser registrado de forma estruturada, em dois subelementos, conforme a seguir:<br>earq.componente.formatoNome<br>earq.componente.formatoVersao<br>Informações adicionais sobre o formato também podem ser registradas.<br>Nos casos em que não for possível identificar o formato, este deve ser registrado como “desconhecido”, e posteriormente identificado. |
| Exemplos | *earq.componente.formatoNome: Adobe PDF*<br>*earq.componente.formatoVersao: 6.0* |
| Regra de preenchimento | Recomenda-se o uso de formas controladas para a designação do formato, como bases de dados de registro de formato. Ex.: PRONOM,[^66] MIME.[^67]<br>Deve ser identificado automaticamente pelo SIGAD no momento da captura. |
| Requisito | 2.1.4 |
| Equivalência | Premis:formatName<br>Premis:formatVersion |

<!-- p.185 -->

### 5.8 Localização

| Designação | Localização |
| Rótulo | `earq.componente.localizacao` |
| Definição | Informações sobre a localização do componente digital. |
| Objetivo | As informações sobre localização são necessárias para encontrar o componente digital no sistema de armazenamento. |
| Obrigatoriedade | OA |
| Repetibilidade | Repetível |
| Nota de aplicação | Caso o SIGAD utilize um identificador como o *handle*, a localização estará implícita no identificador e não será necessário registrá-la novamente.<br>Esse metadado deve ser registrado de forma estruturada, em dois subelementos, conforme a seguir:<br>earq.componente.localizacaoTipo<br>earq.componente.localizacaoValor |
| Exemplos | *earq.componente.localizacaoTipo: URI*<br>*earq.componente.localizacaoValor: https://www.gov.br/conarq/pt-br*<br>*earq.componente.localizacaoTipo: NTFS*<br>*earq.componente.localizacaoValor: C:\MyDocuments\Textos\Preservacao_digital* |
| Regra de preenchimento | De forma geral, a localização deve ser preenchida automaticamente pelo SIGAD. |
| Requisito | 7.1.7 |
| Equivalência | Premis:contentLocationType<br>Premis:contentLocationValue |

<!-- p.186 -->

### 5.9 Suporte

| Designação | Suporte |
| Rótulo | `earq.componente.suporte` |
| Definição | Suporte físico no qual o componente digital está armazenado. |
| Objetivo | As informações sobre o suporte em que o componente digital está armazenado apoiam o monitoramento das ações de preservação necessárias, como, por exemplo, a atualização de suporte. |
| Obrigatoriedade | F |
| Repetibilidade | Não repetível |
| Nota de aplicação | Quanto ao suporte, devem ser registradas informações a respeito do tipo de suporte utilizado e sua vida útil.<br>Os responsáveis pela preservação digital devem gerenciar a obsolescência das mídias de armazenamento. Em geral, esse monitoramento é realizado no nível do sistema de armazenamento, e não especificamente para cada item documental ou componente digital. |
| Exemplos | *Fita magnética, HD, CD-ROM, DVD.* |
| Regra de preenchimento | -- |
| Requisito | 7.1.7 |
| Equivalência | Premis:storageMedium |

<!-- p.187 -->

### 5.10 Dependência de *software*

| Designação | Dependência de *software* |
| Rótulo | `earq.componente.sw` |
| Definição | Informações sobre o ambiente de *software* necessário para apresentar e/ou usar os componentes digitais, incluindo a aplicação e o sistema operacional. |
| Objetivo | Dar conhecimento do ambiente de *software* necessário para uso do recurso. |
| Obrigatoriedade | OA |
| Repetibilidade | Repetível |
| Nota de aplicação | Esse metadado deve ser registrado de forma estruturada, em quatro subelementos, conforme a seguir:<br>earq.componente.swNome<br>earq.componente. swVersao<br>earq.componente.swTipo<br>earq.componente.swDocumentacao |
| Exemplos | *earq.componente.swNome: Windows*<br>*earq.componente.swVersao: XP*<br>*earq.componente.swTipo: sistema operacional*<br>*earq.componente.swDocumentacao: manual do sistema*<br>*earq.componente.swNome: Word*<br>*earq.componente.swVersao: 7*<br>*earq.componente.swTipo: aplicativo/visualizador* |
| Regra de preenchimento | No caso de não haver uma versão formal do *software*, pode se indicar o ano em que foi lançado.<br>Valores sugeridos para tipo de *software*: sistema operacional, aplicativo/visualizador, *driver*, biblioteca.<br>Com relação à documentação, pode se indicar um identificador persistente que aponte para documentação do *software*, dentro ou fora do SIGAD. |
| Requisito | Ver capítulo 8 (Preservação) |
| Equivalência | Premis:swName<br>Premis:swVersion<br>Premis:swType<br>Premis:swOtherInformation |

<!-- p.188 -->

### 5.11 Dependência de *hardware*

| Designação | Dependência de *hardware* |
| Rótulo | `earq.componente.hw` |
| Definição | Informações sobre os componentes de *hardware* necessários para operar o *software* referenciado em *earq.componente.sw*, incluindo periféricos. |
| Objetivo | Dar conhecimento do ambiente de *hardware* necessário para uso do recurso. |
| Obrigatoriedade | OA |
| Repetibilidade | Repetível |
| Nota de aplicação | Esse metadado deve ser registrado de forma estruturada, em três subelementos, conforme a seguir:<br>earq.componente.hwNome<br>earq.componente.hwTipo<br>earq.componente.hwOutrasInformacoes |
| Exemplos | *earq.componente.hwNome: Intel x86*<br>*earq.componente.hwTipo: processador*<br>*earq.componente.hwOutrasInformacoes: configuração mínima 60 Mhz*<br>*earq.componente.hwNome: RAM*<br>*earq.componente.hwTipo: memória*<br>*earq.componente.hwOutrasInformacoes: configuração mínima 64 Mb* |
| Regra de preenchimento | Na informação sobre o nome do *hardware*, deve se registrar o fabricante, o modelo e a versão, quando pertinente.<br>Valores sugeridos para tipo de *hardware*: processador, memória, dispositivos de entrada/saída, dispositivo de armazenamento.<br>Outras informações podem incluir a configuração mínima recomendada ou documentação pertinente. Com relação à documentação, pode se indicar um identificador persistente que aponte para documentação do *hardware*, dentro ou fora do SIGAD. |
| Requisito | Ver capítulo 8 (Preservação) |
| Equivalência | Premis:hwName<br>Premis:hwType<br>Premis:hwOtherInformation |

<!-- p.189 -->

### 5.12 Outras dependências

| Designação | Outras dependências |
| Rótulo | `earq.componente.outrasDependencias` |
| Definição | Informações sobre outras dependências, que não sejam as de *software* e *hardware*, necessárias para apresentar ou usar os documentos (por exemplo, DTD, XML Schema, fontes, folha de estilo). |
| Objetivo | Dar informação sobre outros tipos de dependências, além de *software* e *hardware*, necessárias para uso do recurso. |
| Obrigatoriedade | OA |
| Repetibilidade | Repetível |
| Nota de aplicação | Esse metadado deve ser registrado de forma estruturada, em dois subelementos, conforme a seguir:<br>earq.componente.outrasDependenciasTipo<br>earq.componente.outrasDependenciasId<br>Em alguns casos o identificador do recurso já torna evidente o tipo do componente necessário. |
| Exemplos | *earq.componente.outrasDependenciasTipo: URI*<br>*earq.componente.outrasDependenciasId: http://www.arquivonacional.gov.br/XYZ/DTD/ojns.dtd* |
| Regra de preenchimento | -- |
| Requisito | Ver capítulo 8 (Preservação) |
| Equivalência | Premis:dependencyName<br>Premis:dependencyIdentifierType<br>Premis:dependencyIdentifierValue |

<!-- p.190 -->

### 5.13 Relação com outros componentes digitais

| Designação | Relação |
| Rótulo | `earq.componente.relacao` |
| Definição | Registro das relações de um componente digital com outros componentes digitais. |
| Objetivo | Tornar explícito o relacionamento entre componentes digitais para possibilitar o processamento e acesso aos documentos.<br>Alguns documentos são formados por diversos componentes digitais relacionados. Estas relações são estruturais. |
| Obrigatoriedade | OA |
| Repetibilidade | Repetível |
| Nota de aplicação | As relações estruturais são fundamentais para apresentar o documento ao usuário.<br>Devem ser registradas as seguintes informações para cada relacionamento: identificação dos objetos relacionados, tipo da relação (por exemplo, é parte de).<br>As instituições devem estabelecer os tipos de relacionamentos mais relevantes, que deverão ser controlados nos metadados. Estas relações podem ser expressas das seguintes formas:<br>• *tem parte de, é parte de* (expressa as relações estruturais);<br>• *tem fonte de* (um componente digital é uma versão de outro componente, criado por uma transformação), *é fonte de* (um componente derivado de outro componente por um processo de transformação). |
| Exemplos | *“relat_2009.pdf” é fonte de “relat_2009.zip”* |
| Regra de preenchimento | -- |
| Requisito | Ver capítulo 8 (Preservação) |
| Equivalência | Premis:relationshiptype<br>Premis:relationshipSubType<br>Premis:relatedObjectIdentifier |

<!-- p.191 -->

### 5.14 Fixidade

| Designação | Fixidade |
| Rótulo | `earq.componente.fixidade` |
| Definição | Informações utilizadas para verificar se o componente digital sofreu mudanças não documentadas. |
| Objetivo | Verificar se o componente digital foi alterado de forma não documentada ou não autorizada, comprometendo sua autenticidade. |
| Obrigatoriedade | O |
| Repetibilidade | Não repetível |
| Nota de aplicação | Esse elemento registra informações do código *hash*[^68] do componente digital, e de como este foi gerado, de forma a permitir a verificação da fixidade no futuro. Esse elemento não se refere à verificação da fixidade, que deve ser registrada no evento correspondente.<br>Para se realizar a verificação da fixidade, um código *hash* deve ser previamente gerado e armazenado, para ser comparado a outro gerado posteriormente. Se os códigos coincidirem, significa que o objeto não foi alterado nesse intervalo de tempo.<br>Esse metadado deve ser registrado de forma estruturada, em três subelementos, conforme a seguir:<br>earq.componente.fixidadeAlgoritimo<br>earq.componente.fixidadeCodigoHash<br>earq.componente.fixidadeOriginador<br>Originador refere-se ao agente que fez o cálculo do código *hash* armazenado, que pode ser calculado pelo próprio SIGAD ou ter sido enviado junto com o documento. |
| Exemplos | *earq.componente.fixidadeAlgoritimo: MD5*<br>*earq.componente.fixidadeCodigoHash:*<br>*da4f2ebd436f1cf88e5a39b3a257edf4a22be3c955ac49da2e2*<br>*earq.componente.fixidadeOriginador: MDS* |
| Regra de preenchimento | Calculado e armazenado automaticamente pelo SIGAD.<br>Recomenda-se o uso de formas controladas para a designação do algoritmo usado para gerar o código *hash*, preferencialmente a tabela sugerida no PREMIS Data Dictionary.[^69]<br>O originador deve ser representado por um identificador do agente que realizou o cálculo *hash*. Caso o originador seja um agente conhecido do SIGAD, pode se usar o Id do agente. |
| Requisito | Ver capítulo 8 (Preservação) |
| Equivalência | Premis: messageDigestAlgorithm<br>Premis: messageDigest<br>Premis: messageDigestOriginator |

<!-- p.192 -->

### 5.15 Assinatura digital

| Designação | Assinatura digital |
| Rótulo | `earq.componente.assinatura` |
| Definição | Informações sobre a assinatura digital aplicada aos componentes digitais. |
| Objetivo | Usada para autenticar quem assinou o componente digital e/ou a informação contida nele. Também é usado para armazenar as informações relacionadas a essa assinatura de forma a apoiar validações posteriores. |
| Obrigatoriedade | OA |
| Repetibilidade | Repetível |
| Nota de aplicação | Esse metadado deve ser registrado de forma estruturada, em seis subelementos, conforme a seguir:<br>earq.componente.assinaturaCodificacao<br>earq.signatario<br>earq.componente.assinaturaMetodo<br>earq.componente.assinaturaValor<br>earq.componente.assinaturaRegrasValidacao<br>earq.componente.assinaturaChave<br>A informação da codificação utilizada é essencial para se interpretar corretamente o valor da assinatura e a chave.<br>O signatário é o indivíduo, instituição ou autoridade responsável por gerar a assinatura.<br>Método refere-se aos algoritmos utilizados para criptografar e calcular o *hash* na geração da assinatura digital.<br>Regras de validação são as operações que devem ser realizadas para validar a assinatura digital.<br>Chave refere-se à chave pública do signatário necessária para validar a assinatura. |
| Exemplos | *earq.componente.assinaturaCodificacao: Base64*<br>*earq.signatario: Ministério da Saúde*<br>*earq.componente.assinaturaMetodo: DSA-SHAI*<br>*earq.componente.assinaturaValor:*<br>*da4f2ebd436f1cf88e5a39b3a257edf4a22be3c955ac49* |
| Regra de preenchimento | Calculado e armazenado automaticamente pelo SIGAD.<br>Recomenda-se o uso de formas controladas para a designação da codificação, preferencialmente a tabela sugerida no PREMIS Data Dictionary.[^70]<br>Caso o signatário seja um agente conhecido do SIGAD, pode se usar o Id do agente.<br>Recomenda-se o uso de formas controladas para a designação do método, preferencialmente a tabela sugerida no PREMIS Data Dictionary.[^71]<br>As regras de validação podem incluir informações tais como: o método de canonização usado antes de calcular o resumo da mensagem ou se o objeto foi normalizado antes de assinar. Esse metadado pode apontar para um arquivo com a documentação dessas regras. |
| Requisito | 7.5.4 / 7.5.5 |
| Equivalência | Premis: signatureEncoding<br>Premis: signer<br>Premis: signatureMethod<br>Premis: signatureValue<br>Premis: signatureValidationRules<br>Premis: keyInformation |

[^63]: DOI – Digital Object Identifier. Disponível em: https://www.doi.org/. Acesso em: 24 jan. 2020.

[^64]: Lista controlada pela Library of Congress, sugerida no PREMIS Data Dictionary. Disponível em: http://id.loc.gov/vocabulary/preservation/inhibitorType.html. Acesso em: 24 jan. 2020.

[^65]: Lista controlada pela Library of Congress, sugerida no PREMIS Data Dictionary. Disponível em: http://id.loc.gov/vocabulary/preservation/inhibitorTarget.html. Acesso em: 24 jan. 2020.

[^66]: Serviço de base de dados de formatos de arquivo gerenciada pelo The National Archives (TNA), do Reino Unido. Disponível em: https://www.nationalarchives.gov.uk/PRONOM/Default.aspx/. Acesso em: 24 jan. 2020.

[^67]: Lista de formatos digitais mais comuns na internet. Disponível em: https://www.iana.org/assignments/media-types/media-types.xhtml. Acesso em: 24 jan. 2020.

[^68]: Note que os termos “código hash” e “checksum” são comumente usados de forma intercambiável. No entanto, o termo “checksum” é mais corretamente utilizado para o produto de uma verificação de redundância cíclica (*cyclical redundancy check* - CRC), enquanto o termo “código hash” se refere ao resultado de uma função de *hash* criptográfica, que é ao que aqui se refere.

[^69]: Lista controlada pela Library of Congress, sugerida no PREMIS Data Dictionary. Disponível em: http://id.loc.gov/vocabulary/preservation/cryptographicHashFunctions.html. Acesso em: 24 jan. 2020.

[^70]: Lista controlada pela Library of Congress, sugerida no PREMIS Data Dictionary. Disponível em: http://id.loc.gov/vocabulary/preservation/cryptographicHashFunctions.html. Acesso em: 24 jan. 2020.

[^71]: Lista controlada pela Library of Congress, sugerida no PREMIS Data Dictionary. Disponível em: http://id.loc.gov/vocabulary/preservation/signatureMethod.html. Acesso em: 24 jan. 2020.
