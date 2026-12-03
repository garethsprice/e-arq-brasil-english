<!-- p.178 -->

## 5 Digital component

This information concerns the identity and characteristics of the digital component and allows these components to be identified in the records management system, as well as supporting the preservation actions for digital records.

### 5.1 Digital component identifier

| Designation | Digital component identifier |
| Label | `earq.componente.id` |
| Definition | Designation used to identify in the SIGAD the digital components that make up the document. |
| Purpose | To identify uniquely and persistently the digital components of the documents stored by the SIGAD. Each digital component held in the repository must have a unique identifier to relate it to the descriptive and technical metadata so that the SIGAD can manage it. |
| Obligation | O |
| Repeatability | Not repeatable |
| Application note | The digital component identifier must be unique within the SIGAD. |
| Examples | *IU24548*<br>*10.1016/S1057-2317(03)00016-X*<br>*http://purl.oclc.org /OCLC/PURL/FAQ* |
| Filling rule | A persistent identifier, such as DOI,[^63] Handle System, may be used, but this is not mandatory. This is an implementation decision, and the type of identifier and the rule for forming it should be clearly documented. |
| Requirement | 2.1.20 |
| Equivalence | Premis:ObjectIdentifierValue |

<!-- p.179 -->

### 5.2 Original name

| Designation | Original name |
| Label | `earq.componente.nomeOriginal` |
| Definition | Original name of the file corresponding to the digital component at the moment it was captured into the SIGAD, before being renamed with the SIGAD identifier. |
| Purpose | To allow the digital component to be identified by its original name, for various reasons: the name used within the SIGAD may not be known externally; a creator of files may look for a document by the original file name; or the SIGAD may need to rebuild original links for access purposes. |
| Obligation | F |
| Repeatability | Not repeatable |
| Application note | When a SIGAD is importing a document from another SIGAD, the original name of the component should be recorded for later verification. |
| Examples | *0078NR.TIF* |
| Filling rule | The content should be obtained automatically at the moment the document is captured into the SIGAD. |
| Requirement | See chapters 4 (Searching, retrieval and presentation of documents) and 8 (Preservation). |
| Equivalence | Premis:originalName |

<!-- p.180 -->

### 5.3 Size

| Designation | Size |
| Label | `earq.componente.tamanho` |
| Definition | States the size of the digital component in bytes. |
| Purpose | This information is useful to ensure that enough memory space is provided for moving or processing files, as well as for storage capacity planning. |
| Obligation | F |
| Repeatability | Not repeatable |
| Application note | The size should always be given in the same unit (bytes), so that the unit of measurement does not need to be recorded. If this metadata element is transferred to another system, the other party needs to be aware of the unit of measurement. |
| Examples | *Size: 345687* |
| Filling rule | Should be obtained automatically by the SIGAD. |
| Requirement | See chapter 8 (Preservation) |
| Equivalence | Premis:size |

<!-- p.181 -->

### 5.4 Creating software

| Designation | Creating software |
| Label | `earq.componente.softwareCriacao` |
| Definition | Information about the software used to create the digital component. |
| Purpose | To provide information about the software that created the component, in order to identify compatible software for presenting the document or for conversion for preservation purposes. |
| Obligation | F |
| Repeatability | Not repeatable |
| Application note | The name of the software, the version and the date of creation of the digital component should be given.<br>This metadata element should be recorded in a structured way, in three sub-elements, as follows:<br>earq.componente.SoftwareCriacao**Nome**<br>earq.componente.SoftwareCriacao**Versao**<br>earq.componente.SoftwareCriacao**Data** |
| Examples | *earq.componente.SoftwareCriacaoNome: MS Word*<br>*earq.componente.SoftwareCriacaoVersao: 7*<br>*earq.componente.SoftwareCriacaoVersao: 2009-10-06* |
| Filling rule | May be extracted automatically from the file at the moment of capture, since this metadata element is commonly recorded inside the file. |
| Requirement | See chapter 8 (Preservation) |
| Equivalence | Premis:creatingApplicationName<br>Premis:creatingApplicationVersion<br>Premis:dateCreatedByApplication |

<!-- p.182 -->

### 5.5 Composition level

| Designation | Composition level |
| Label | `earq.componente.nivelComposicao` |
| Definition | Information on whether the digital component is subject to one or more processes of compression, encryption or packaging, and what that level is. |
| Purpose | To provide information to guide the interventions needed to access the document. |
| Obligation | OA |
| Repeatability | Not repeatable |
| Application note | Composition level <**0**> (zero) indicates that the digital component is not subject to any of these processes.<br>Composition level <**1**> (one) or higher indicates that the digital component has undergone one or more processes of compression, encryption or packaging and that it must be processed before the document can be accessed. For example, a file **A** may be compressed to produce a file **B**, which in turn is encrypted to produce a file **C**. To access file **A**, file **C** must first be decrypted and then file **B** decompressed. |
| Examples | *0, 1, 2, ..., unknown* |
| Filling rule | Zero, positive whole numbers or “unknown”. |
| Requirement | See chapter 8 (Preservation) |
| Equivalence | Premis:CompositionLevel |

<!-- p.183 -->

### 5.6 Inhibitor

| Designation | Inhibitor |
| Label | `earq.componente.inibidor` |
| Definition | Features that inhibit access to, use of or migration of the digital component. |
| Purpose | To state whether a file is encrypted or password-protected, together with the information needed to decrypt and access it. |
| Obligation | F |
| Repeatability | Not repeatable |
| Application note | The type of inhibitor, the target and the access key should be given.<br>This metadata element should be recorded in a structured way, in three sub-elements, as follows:<br>Componente.InibidorTipo – refers to the method used;<br>Componente.InibidorAlvo – refers to the content or function protected by the inhibitor;<br>Componente.InibidorChave – refers to the key or password for decryption.<br>The key should be given, when known. However, it is not advisable for it to be stored as text in an unsecured database. |
| Examples | *Componente.InibidorTipo: DES*<br>*Componente.InibidorAlvo: All content*<br>*Componente.Inibidorchave: 65kgedr5* |
| Filling rule | When a document created outside the SIGAD has an inhibitor, this information needs to be supplied as metadata and sent together with the captured document.<br>Controlled forms are recommended for the “InibidorTipo” sub-element, preferably the table suggested in the PREMIS Data dictionary:[^64] DES, PGP, Blowfish and Password Protection.<br>When the “InibidorAlvo” sub-element is not given, it is assumed to be the whole content of the digital component.<br>Controlled forms are recommended for the “InibidorAlvo” sub-element, preferably the table suggested in the PREMIS Data dictionary:[^65] All content, Function:play, Function:print. |
| Requirement | See chapter 8 (Preservation) |
| Equivalence | Premis:inhibitorType<br>Premis:inhibitorTarget<br>Premis:inhibitorKey |

<!-- p.184 -->

### 5.7 File format

| Designation | Format |
| Label | `earq.componente.formato` |
| Definition | Identification of the file format of the digital component. |
| Purpose | Knowing the file format of the digital component is essential for planning and carrying out various preservation actions such as, for example, conversion because of format obsolescence. |
| Obligation | O |
| Repeatability | Not repeatable |
| Application note | This metadata element should be recorded in a structured way, in two sub-elements, as follows:<br>earq.componente.formatoNome<br>earq.componente.formatoVersao<br>Additional information about the format may also be recorded.<br>Where the format cannot be identified, it should be recorded as “unknown” and identified later. |
| Examples | *earq.componente.formatoNome: Adobe PDF*<br>*earq.componente.formatoVersao: 6.0* |
| Filling rule | Controlled forms are recommended for designating the format, such as format registry databases. E.g.: PRONOM,[^66] MIME.[^67]<br>Should be identified automatically by the SIGAD at the moment of capture. |
| Requirement | 2.1.4 |
| Equivalence | Premis:formatName<br>Premis:formatVersion |

<!-- p.185 -->

### 5.8 Location

| Designation | Location |
| Label | `earq.componente.localizacao` |
| Definition | Information about the location of the digital component. |
| Purpose | Location information is needed to find the digital component in the storage system. |
| Obligation | OA |
| Repeatability | Repeatable |
| Application note | If the SIGAD uses an identifier such as a handle, the location will be implicit in the identifier and will not need to be recorded again.<br>This metadata element should be recorded in a structured way, in two sub-elements, as follows:<br>earq.componente.localizacaoTipo<br>earq.componente.localizacaoValor |
| Examples | *earq.componente.localizacaoTipo: URI*<br>*earq.componente.localizacaoValor: https://www.gov.br/conarq/pt-br*<br>*earq.componente.localizacaoTipo: NTFS*<br>*earq.componente.localizacaoValor: C:\MyDocuments\Textos\Preservacao_digital* |
| Filling rule | In general, the location should be filled in automatically by the SIGAD. |
| Requirement | 7.1.7 |
| Equivalence | Premis:contentLocationType<br>Premis:contentLocationValue |

<!-- p.186 -->

### 5.9 Medium

| Designation | Medium |
| Label | `earq.componente.suporte` |
| Definition | Physical medium on which the digital component is stored. |
| Purpose | Information about the medium on which the digital component is stored supports the monitoring of the preservation actions needed, such as, for example, media refreshing. |
| Obligation | F |
| Repeatability | Not repeatable |
| Application note | As regards the medium, information should be recorded about the type of medium used and its useful life.<br>Those responsible for digital preservation should manage the obsolescence of storage media. In general, this monitoring is carried out at the level of the storage system, and not specifically for each documentary item or digital component. |
| Examples | *Magnetic tape, HD, CD-ROM, DVD.* |
| Filling rule | -- |
| Requirement | 7.1.7 |
| Equivalence | Premis:storageMedium |

<!-- p.187 -->

### 5.10 Software dependency

| Designation | Software dependency |
| Label | `earq.componente.sw` |
| Definition | Information about the software environment needed to present and/or use the digital components, including the application and the operating system. |
| Purpose | To make known the software environment needed to use the resource. |
| Obligation | OA |
| Repeatability | Repeatable |
| Application note | This metadata element should be recorded in a structured way, in four sub-elements, as follows:<br>earq.componente.swNome<br>earq.componente. swVersao<br>earq.componente.swTipo<br>earq.componente.swDocumentacao |
| Examples | *earq.componente.swNome: Windows*<br>*earq.componente.swVersao: XP*<br>*earq.componente.swTipo: operating system*<br>*earq.componente.swDocumentacao: system manual*<br>*earq.componente.swNome: Word*<br>*earq.componente.swVersao: 7*<br>*earq.componente.swTipo: application/viewer* |
| Filling rule | Where there is no formal version of the software, the year in which it was released may be given.<br>Suggested values for software type: operating system, application/viewer, driver, library.<br>As regards documentation, a persistent identifier may be given that points to documentation of the software, inside or outside the SIGAD. |
| Requirement | See chapter 8 (Preservation) |
| Equivalence | Premis:swName<br>Premis:swVersion<br>Premis:swType<br>Premis:swOtherInformation |

<!-- p.188 -->

### 5.11 Hardware dependency

| Designation | Hardware dependency |
| Label | `earq.componente.hw` |
| Definition | Information about the hardware components needed to run the software referred to in *earq.componente.sw*, including peripherals. |
| Purpose | To make known the hardware environment needed to use the resource. |
| Obligation | OA |
| Repeatability | Repeatable |
| Application note | This metadata element should be recorded in a structured way, in three sub-elements, as follows:<br>earq.componente.hwNome<br>earq.componente.hwTipo<br>earq.componente.hwOutrasInformacoes |
| Examples | *earq.componente.hwNome: Intel x86*<br>*earq.componente.hwTipo: processor*<br>*earq.componente.hwOutrasInformacoes: minimum configuration 60 Mhz*<br>*earq.componente.hwNome: RAM*<br>*earq.componente.hwTipo: memory*<br>*earq.componente.hwOutrasInformacoes: minimum configuration 64 Mb* |
| Filling rule | The information on the hardware name should record the manufacturer, the model and the version, where relevant.<br>Suggested values for hardware type: processor, memory, input/output devices, storage device.<br>Other information may include the recommended minimum configuration or relevant documentation. As regards documentation, a persistent identifier may be given that points to documentation of the hardware, inside or outside the SIGAD. |
| Requirement | See chapter 8 (Preservation) |
| Equivalence | Premis:hwName<br>Premis:hwType<br>Premis:hwOtherInformation |

<!-- p.189 -->

### 5.12 Other dependencies

| Designation | Other dependencies |
| Label | `earq.componente.outrasDependencias` |
| Definition | Information about dependencies other than software and hardware that are needed to present or use the documents (for example, DTD, XML Schema, fonts, style sheet). |
| Purpose | To give information about other types of dependency, besides software and hardware, needed to use the resource. |
| Obligation | OA |
| Repeatability | Repeatable |
| Application note | This metadata element should be recorded in a structured way, in two sub-elements, as follows:<br>earq.componente.outrasDependenciasTipo<br>earq.componente.outrasDependenciasId<br>In some cases the identifier of the resource already makes the type of component needed evident. |
| Examples | *earq.componente.outrasDependenciasTipo: URI*<br>*earq.componente.outrasDependenciasId: http://www.arquivonacional.gov.br/XYZ/DTD/ojns.dtd* |
| Filling rule | -- |
| Requirement | See chapter 8 (Preservation) |
| Equivalence | Premis:dependencyName<br>Premis:dependencyIdentifierType<br>Premis:dependencyIdentifierValue |

<!-- p.190 -->

### 5.13 Relationship with other digital components

| Designation | Relationship |
| Label | `earq.componente.relacao` |
| Definition | Record of the relationships of a digital component with other digital components. |
| Purpose | To make explicit the relationship between digital components so that the documents can be processed and accessed.<br>Some documents are made up of several related digital components. These relationships are structural. |
| Obligation | OA |
| Repeatability | Repeatable |
| Application note | Structural relationships are essential for presenting the document to the user.<br>The following information should be recorded for each relationship: identification of the related objects, type of relationship (for example, is part of).<br>Institutions should establish the most relevant types of relationship, which should be controlled in the metadata. These relationships may be expressed in the following ways:<br>• *has part, is part of* (expresses structural relationships);<br>• *has source* (a digital component is a version of another component, created by a transformation), *is source of* (a component derived from another component by a transformation process). |
| Examples | *“relat_2009.pdf” is source of “relat_2009.zip”* |
| Filling rule | -- |
| Requirement | See chapter 8 (Preservation) |
| Equivalence | Premis:relationshiptype<br>Premis:relationshipSubType<br>Premis:relatedObjectIdentifier |

<!-- p.191 -->

### 5.14 Fixity

| Designation | Fixity |
| Label | `earq.componente.fixidade` |
| Definition | Information used to verify whether the digital component has undergone undocumented changes. |
| Purpose | To verify whether the digital component has been altered in an undocumented or unauthorised way, compromising its authenticity. |
| Obligation | O |
| Repeatability | Not repeatable |
| Application note | This element records information on the hash code[^68] of the digital component, and on how it was generated, so as to allow fixity to be checked in the future. This element does not refer to the fixity check itself, which should be recorded in the corresponding event.<br>To carry out a fixity check, a hash code should have been generated and stored beforehand, to be compared with another one generated later. If the codes match, the object has not been altered in that interval of time.<br>This metadata element should be recorded in a structured way, in three sub-elements, as follows:<br>earq.componente.fixidadeAlgoritimo<br>earq.componente.fixidadeCodigoHash<br>earq.componente.fixidadeOriginador<br>Originator refers to the agent that calculated the stored hash code, which may have been calculated by the SIGAD itself or sent together with the document. |
| Examples | *earq.componente.fixidadeAlgoritimo: MD5*<br>*earq.componente.fixidadeCodigoHash:*<br>*da4f2ebd436f1cf88e5a39b3a257edf4a22be3c955ac49da2e2*<br>*earq.componente.fixidadeOriginador: MDS* |
| Filling rule | Calculated and stored automatically by the SIGAD.<br>Controlled forms are recommended for designating the algorithm used to generate the hash code, preferably the table suggested in the PREMIS Data Dictionary.[^69]<br>The originator should be represented by an identifier of the agent that carried out the hash calculation. If the originator is an agent known to the SIGAD, the agent’s Id may be used. |
| Requirement | See chapter 8 (Preservation) |
| Equivalence | Premis: messageDigestAlgorithm<br>Premis: messageDigest<br>Premis: messageDigestOriginator |

<!-- p.192 -->

### 5.15 Digital signature

| Designation | Digital signature |
| Label | `earq.componente.assinatura` |
| Definition | Information about the digital signature applied to the digital components. |
| Purpose | Used to authenticate who signed the digital component and/or the information it contains. Also used to store the information related to that signature so as to support later validations. |
| Obligation | OA |
| Repeatability | Repeatable |
| Application note | This metadata element should be recorded in a structured way, in six sub-elements, as follows:<br>earq.componente.assinaturaCodificacao<br>earq.signatario<br>earq.componente.assinaturaMetodo<br>earq.componente.assinaturaValor<br>earq.componente.assinaturaRegrasValidacao<br>earq.componente.assinaturaChave<br>Information on the encoding used is essential for correctly interpreting the signature value and the key.<br>The signer is the individual, institution or authority responsible for generating the signature.<br>Method refers to the algorithms used to encrypt and to calculate the hash when generating the digital signature.<br>Validation rules are the operations that should be carried out to validate the digital signature.<br>Key refers to the signer’s public key needed to validate the signature. |
| Examples | *earq.componente.assinaturaCodificacao: Base64*<br>*earq.signatario: Ministério da Saúde*<br>*earq.componente.assinaturaMetodo: DSA-SHAI*<br>*earq.componente.assinaturaValor:*<br>*da4f2ebd436f1cf88e5a39b3a257edf4a22be3c955ac49* |
| Filling rule | Calculated and stored automatically by the SIGAD.<br>Controlled forms are recommended for designating the encoding, preferably the table suggested in the PREMIS Data Dictionary.[^70]<br>If the signer is an agent known to the SIGAD, the agent’s Id may be used.<br>Controlled forms are recommended for designating the method, preferably the table suggested in the PREMIS Data Dictionary.[^71]<br>The validation rules may include information such as: the canonicalisation method used before calculating the message digest, or whether the object was normalised before signing. This metadata element may point to a file documenting these rules. |
| Requirement | 7.5.4 / 7.5.5 |
| Equivalence | Premis: signatureEncoding<br>Premis: signer<br>Premis: signatureMethod<br>Premis: signatureValue<br>Premis: signatureValidationRules<br>Premis: keyInformation |

[^63]: DOI – Digital Object Identifier. Available at: https://www.doi.org/. Accessed: 24 Jan. 2020.

[^64]: List controlled by the Library of Congress, suggested in the PREMIS Data Dictionary. Available at: http://id.loc.gov/vocabulary/preservation/inhibitorType.html. Accessed: 24 Jan. 2020.

[^65]: List controlled by the Library of Congress, suggested in the PREMIS Data Dictionary. Available at: http://id.loc.gov/vocabulary/preservation/inhibitorTarget.html. Accessed: 24 Jan. 2020.

[^66]: File format database service managed by The National Archives (TNA) of the United Kingdom. Available at: https://www.nationalarchives.gov.uk/PRONOM/Default.aspx/. Accessed: 24 Jan. 2020.

[^67]: List of the most common digital formats on the internet. Available at: https://www.iana.org/assignments/media-types/media-types.xhtml. Accessed: 24 Jan. 2020.

[^68]: Note that the terms “hash code” and “checksum” are commonly used interchangeably. However, the term “checksum” is more correctly used for the product of a cyclical redundancy check (CRC), whereas the term “hash code” refers to the result of a cryptographic hash function, which is what is meant here.

[^69]: List controlled by the Library of Congress, suggested in the PREMIS Data Dictionary. Available at: http://id.loc.gov/vocabulary/preservation/cryptographicHashFunctions.html. Accessed: 24 Jan. 2020.

[^70]: List controlled by the Library of Congress, suggested in the PREMIS Data Dictionary. Available at: http://id.loc.gov/vocabulary/preservation/cryptographicHashFunctions.html. Accessed: 24 Jan. 2020.

[^71]: List controlled by the Library of Congress, suggested in the PREMIS Data Dictionary. Available at: http://id.loc.gov/vocabulary/preservation/signatureMethod.html. Accessed: 24 Jan. 2020.
