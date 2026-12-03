<!-- p.122 -->

## 1 Document

This information concerns the identity and the integrity (components of authenticity) of the document and supports its identification in the records management system.

Some identification metadata elements should be applied at all three, at two or at only one of the levels of aggregation (case file (*processo*)/dossier, volume and document). The descriptive table below indicates the level of aggregation at which each is to be applied.

### 1.1 Document identifier

| Designation | Document identifier |
| Label | `earq.documento.id` |
| Definition | Unique identifier assigned by the SIGAD to the document when it is captured[^52] into the system. |
| Purpose | To identify the document unambiguously so that the SIGAD can manage it. |
| Applies to | Case file/dossier: NA – see element 1.4 (Case file/dossier identifier)<br>Volume: NA – see element 1.6 (Volume identifier)<br>Document: O |
| Repeatability | Case file/dossier: -<br>Volume: -<br>Document: Not repeatable |
| Application note | Applicable within the scope of the SIGAD.<br>This identifier must be unambiguous and persistent.<br>This metadata element should be recorded in a structured way, in two sub-elements, as follows:<br>documento.idTipo<br>documento.idValor<br>If only one type of identifier is used in the SIGAD, it need not be stated; recording the value of the identifier is enough.<br>It may be a simple identifier element and contain a component for location in an electronic environment. |
| Examples | documento.idTipo: *handle*[^53]<br>documento.idValor: *loc.music/gottlieb.09601*<br>documento.idTipo: *institutional identifier*<br>documento.idValor: *CD269/CD269/70/10596.PCD* |
| Filling rule | Should preferably be generated automatically by the SIGAD.<br>Institutions should follow the specific rules within their field of action or sphere of competence for generating this identifier. |
| Requirement | 2.1.4 / 2.1.6 / 2.1.8 / 4.2.6 / 5.5.2 / 7.10.3 |
| Equivalence | e-PMG: identificador.idDoSistema (*identifier.systemID*) |

<!-- p.123 -->

### 1.2 Document number

| Designation | Document number |
| Label | `earq.documento.numero` |
| Definition | Number or alphanumeric code assigned to the document when it is created. |
| Purpose | To allow a document to be identified precisely. |
| Applies to | Case file/dossier: NA – see element 1.5 (Case file registry number)<br>Volume: NA – see element 1.7 (Volume number)<br>Document: OA |
| Repeatability | Case file/dossier: -<br>Volume: -<br>Document: Not repeatable |
| Application note | It is generally a serial number corresponding to a documentary species, such as memoranda, official letters, notices, ordinances, service orders and others.<br>It may be supplemented with the date of creation and the acronym of the creating body. |
| Examples | *Mem.119/COAD/DIRHU;*<br>*Ofício n. 78/2008/GABIN-AN;*<br>*Aviso 123/2008-SCT-PR.* |
| Filling rule | Should preferably be generated automatically by the SIGAD.<br>Institutions should follow the specific rules within their field of action or sphere of competence for generating this number. |
| Requirement | 2.1.9 |
| Equivalence | -- |

<!-- p.124 -->

### 1.3 Registry number

| Designation | Registry number |
| Label | `earq.documento.protocolo` |
| Definition | Number or alphanumeric code assigned to the document when it is registered in the registry. |
| Purpose | To allow the document to be identified and its routing controlled. |
| Applies to | Case file/dossier: NA – see element 1.5 (Case file registry number)<br>Volume: NA – see element 1.7 (Volume number)<br>Document: OA |
| Repeatability | Case file/dossier: -<br>Volume: -<br>Document: Not repeatable |
| Application note | It may be supplemented with the date of registration.<br>This number should be visible to the user. |
| Examples | *Carta: AB/11.000/2008;*<br>*Número de protocolo: 00400.001412/2000-26.* |
| Filling rule | Bodies and entities should follow the specific rules within their field of action or sphere of competence.<br>Should preferably be generated automatically by the SIGAD. |
| Requirement | 2.1.9 |
| Equivalence | -- |

<!-- p.125 -->

### 1.4 Case file/dossier identifier

| Designation | Case file/dossier identifier |
| Label | `earq.processoDossie.id` |
| Definition | Unique identifier assigned by the SIGAD to the case file or dossier when it is captured into the system. |
| Purpose | To identify the case file or dossier unambiguously and persistently so that the SIGAD can manage it.<br>To establish the relationship between the case file or dossier and the volumes and documents that make it up. |
| Applies to | Case file/dossier: O<br>Volume: NA<br>Document: NA |
| Repeatability | Case file/dossier: Not repeatable<br>Volume: -<br>Document: - |
| Application note | Applicable within the scope of the SIGAD.<br>It may be a simple identifier element and contain a component for location in an electronic environment.<br>This identifier is not available to the user. It is an internal control of the system.<br>This identifier must be unambiguous and persistent. |
| Examples | -- |
| Filling rule | Should preferably be generated automatically by the SIGAD.<br>Institutions should follow the specific rules within their field of action or sphere of competence. |
| Requirement | 2.1.6 / 2.1.8 / 4.2.6 / 5.5.2 |
| Equivalence | e-PMG: identificador.idDoSistema (*identifier.systemID*) |

<!-- p.126 -->

### 1.5 Case file registry number

| Designation | Case file registry number |
| Label | `earq.processo.protocolo` |
| Definition | Number or alphanumeric code of the case file's registration in the registry. |
| Purpose | To identify the case file's registration number in the registry.<br>To allow control of the records of case-file formation (*autuação*).<br>To allow searching for case files. |
| Applies to | Case file: O – see element 1.3 (Registry number)<br>Volume: NA<br>Document: NA – see element 1.2 (Document number) |
| Repeatability | Case file: Not repeatable<br>Volume: -<br>Document: - |
| Application note | In some cases the registry number of a stand-alone document is assigned following the same system as that of the case file. The metadata elements 1.5 and 1.3 may therefore be treated as the same metadata element and recorded in the same field.<br>A dossier does not receive a registry number. |
| Examples | *Processo n. 00302.000125/2008;*<br>*Processo n. 04060.001412/2000-26.* |
| Filling rule | Institutions should follow the specific rules within their field of action or sphere of competence.<br>Should preferably be generated automatically by the SIGAD. |
| Requirement | 2.1.9 |
| Equivalence | -- |

<!-- p.127 -->

### 1.6 Volume identifier

| Designation | Volume identifier |
| Label | `earq.volume.id` |
| Definition | Unique identifier assigned to the volume of the case file or dossier when it is captured into the SIGAD. |
| Purpose | To identify the volume of the case file or dossier unambiguously so that the SIGAD can manage it.<br>To establish the relationship between the case file or dossier and the volumes and documents that make it up. |
| Applies to | Case file/dossier: NA – see element 1.4 (Case file/dossier identifier)<br>Volume: O<br>Document: NA – see element 1.1 (Document identifier) |
| Repeatability | Case file/dossier: -<br>Volume: Not repeatable<br>Document: - |
| Application note | Applicable within the scope of the SIGAD. Should preferably be generated automatically by the SIGAD.<br>It may be a simple identifier element and contain a component for location in an electronic environment.<br>It is recommended that it be able to integrate with persistent identifier systems.<br>The volume identifier does not apply to stand-alone documents, that is, those that have not been placed in case files or dossiers. |
| Examples | -- |
| Filling rule | Should preferably be generated automatically by the SIGAD.<br>Institutions should follow the specific rules within their field of action or sphere of competence. |
| Requirement | 2.1.6 / 2.1.8 / 4.2.6 / 5.4 / 5.5.2 |
| Equivalence | e-PMG: identificador.idDoSistema (*identifier.systemID*) |

<!-- p.128 -->

### 1.7 Volume number

| Designation | Volume number |
| Label | `earq.volume.numero` |
| Definition | Registration number of the volume of the case file or dossier. |
| Purpose | To identify the volume of the case file or dossier. |
| Applies to | Case file/dossier: NA – see element 1.5 (Case file registry number)<br>Volume: O<br>Document: NA – see element 1.2 (Document number) |
| Repeatability | Case file/dossier: -<br>Volume: Not repeatable<br>Document: - |
| Application note | The control of volumes should comply with the institutions' rules. |
| Examples | -- |
| Filling rule | Should preferably be generated automatically by the SIGAD. |
| Requirement | See section 5.4 (Volumes: opening, closure and metadata) |
| Equivalence | -- |

<!-- p.129 -->

### 1.8 Medium type

| Designation | Medium type |
| Label | `earq.documento.meio`<br>`earq.processo.meio` |
| Definition | Identification of the medium of the document/volume/case file/dossier: *digital, non-digital* or *hybrid*. |
| Purpose | To identify whether the document/volume/case file/dossier is digital, non-digital or hybrid, in order to control the relationships between the media and the preservation monitoring. |
| Applies to | Case file/dossier: F<br>Volume: NA<br>Document: O |
| Repeatability | Case file/dossier: Not repeatable<br>Volume: -<br>Document: Not repeatable |
| Application note | In a hybrid document/volume/case file/dossier, the relationships should be recorded so as to identify the non-digital part and the digital part.<br>See element *1.29* (Relationship with other documents). |
| Examples | -- |
| Filling rule | -- |
| Requirement | 2.4 / 3.2.13 / 5.5.1 / 5.5.2 |
| Equivalence | Nobrade: 1.5 Dimensão e suporte / 4.4 Características físicas e requisitos técnicos |

<!-- p.130 -->

### 1.9 Status

| Designation | Status |
| Label | `earq.documento.status` |
| Definition | Indication of the degree of formalisation of the document:<br>*draft* - preliminary version of the document;<br>*original* – first complete and effective document;<br>*copy* – result of the reproduction of the document. |
| Purpose | To identify the degree of formalisation of the document and the relationships between the originals, the drafts and the copies.<br>To keep control over the disposition of copies. |
| Applies to | Case file/dossier: NA<br>Volume: NA<br>Document: O |
| Repeatability | Case file/dossier: -<br>Volume: -<br>Document: Not repeatable |
| Application note | There should be relationships between the various degrees of formalisation of the documents.<br>The organisation should have a plan for organising and recording the status of documents and the way of relating them.<br>Where the SIGAD supports the creation of documents, the status metadata element records the degree of formalisation of the document: draft, while it is still being created; original, when it becomes complete and effective; copy, when a reproduction is made from the original. In general, drafts are not captured, that is, they are not registered and filed in the general space. However, in some cases, drafts of stand-alone documents are placed in a case file/dossier, for analysis and to take the action forward. |
| Examples | -- |
| Filling rule | Should preferably be generated automatically by the SIGAD.<br>Suggested values: draft, original, copy. |
| Requirement | 6.2.1 |
| Equivalence | -- |

<!-- p.131 -->

### 1.10 Version identifier

| Designation | Version identifier |
| Label | `earq.documento.versao` |
| Definition | Identification of the version of the document. |
| Purpose | To identify the version of the document and establish the relationship between earlier and later versions. |
| Applies to | Case file/dossier: NA<br>Volume: NA<br>Document: OA |
| Repeatability | Case file/dossier: -<br>Volume: -<br>Document: Not repeatable |
| Application note | Record information on: the version identifier, a description of changes, the date/time of creation of the version and of its transmission, and the relationship between the versions.<br>Versions of documents may form part of case files and/or dossiers. |
| Examples | -- |
| Filling rule | It is recommended that it be generated automatically by the SIGAD. |
| Requirement | 2.1.4 / 2.1.17 / 6.2.2 |
| Equivalence | e-PMG: identificador.versao |

<!-- p.132 -->

### 1.11 Title

| Designation | Title |
| Label | `dc.title` |
| Definition | Element of description that names the document or case file/dossier. It may be formal or assigned:<br>*formal* - designation recorded in the document;<br>*assigned* - designation provided to identify a document that formally has no title. |
| Purpose | To identify the document.<br>To serve as an access point to the document. |
| Applies to | Case file/dossier: F<br>Volume: NA<br>Document: O |
| Repeatability | Case file/dossier: Not repeatable<br>Volume: -<br>Document: Not repeatable |
| Application note | -- |
| Examples | *Case file for the acquisition of IT equipment;*<br>*Trial balance of University ACD 2007.* |
| Filling rule | Each institution should set criteria for assigned titles. |
| Requirement | 2.1.4 / 4.2.6 / 5.5.2 |
| Equivalence | Nobrade: 1.2 Título<br>e-PMG: Título (*Title*)<br>Dublin Core: Título (*dc.title*) |

<!-- p.133 -->

### 1.12 Description

| Designation | Description |
| Label | `dc.description` |
| Definition | Concise account of the content of the document, case file or dossier. |
| Purpose | To identify the content of the document.<br>To make searching easier. |
| Applies to | Case file/dossier: F<br>Volume: NA<br>Document: F |
| Repeatability | Case file/dossier: Not repeatable<br>Volume: -<br>Document: Not repeatable |
| Application note |  |
| Examples | *Cooperation agreement for the development of laser applications between institution A and institution B, with funds from the ABC National Programme.* |
| Filling rule | Each institution should set criteria and models with basic elements for writing the description. |
| Requirement | 2.1.4 / 2.1.10 |
| Equivalence | e-PMG: Descrição (*description.abstract*)<br>Dublin Core: Descrição (*dc.description*) |

<!-- p.134 -->

### 1.13 Subject

| Designation | Subject |
| Label | `dc.subject` |
| Definition | Keywords that represent the content of the document.<br>Different from what is already established in the classification code. |
| Purpose | To state briefly the general tenor of the document. |
| Applies to | Case file/dossier: F<br>Volume: NA<br>Document: F |
| Repeatability | Case file/dossier: Repeatable<br>Volume: -<br>Document: Repeatable |
| Application note | Institutions should define their indexing policy. |
| Examples | -- |
| Filling rule | May be filled in freely or with the use of a controlled vocabulary or thesaurus. |
| Requirement | 2.1.4 / 2.1.10 / 4.2.6 |
| Equivalence | e-PMG: Assunto.palavra-chave (*subject.keyword*)<br>Dublin Core: Assunto (*dc.subject*) |

<!-- p.135 -->

### 1.14 Author

| Designation | Author |
| Label | `earq.documento.autor`<br>`earq.processo.autor` |
| Definition | Natural or legal person with the authority to issue the document and in whose name, or by whose order or under whose responsibility, the document is issued. |
| Purpose | To identify the author of the document.<br>To provide information on the context of creation of the document.<br>To demonstrate the authenticity of a document, by indicating who is directly responsible for its creation. |
| Applies to | Case file/dossier: O<br>Volume: NA<br>Document: O |
| Repeatability | Case file/dossier: Repeatable<br>Volume: -<br>Document: Repeatable |
| Application note | Not to be confused with the *autor* (plaintiff) of a lawsuit (plaintiff v. defendant). |
| Examples | *Santos, José or José Santos*<br>*Ministério da Justiça* |
| Filling rule | Institutions should establish rules to control name entries. |
| Requirement | 2.1.4 / 4.2.6 |
| Equivalence | Nobrade: 1.2 Título[^54]<br>e-PMG: criador.autor (*creator.autor*) |

<!-- p.136 -->

### 1.15 Addressee

| Designation | Addressee |
| Label | `earq.documento.destinatario`<br>`earq.processo.destinatario` |
| Definition | Natural and/or legal person to whom the information contained in the document was addressed.<br>It may be named or general:<br>*named* – specific persons;<br>*general* – refers to a larger, indeterminate entity. E.g.: citizens, the people, students, to whom it may concern, to all those involved. |
| Purpose | To identify the addressee of the document.<br>To provide information on the context of creation of the document.<br>To demonstrate the authenticity of a document, by indicating to whom it is addressed. |
| Applies to | Case file/dossier: F<br>Volume: NA<br>Document: O |
| Repeatability | Case file/dossier: Repeatable<br>Volume: -<br>Document: Repeatable |
| Application note | -- |
| Examples | *Santos, José or José Santos*<br>*Ministério da Economia*<br>*Brazilian citizens* |
| Filling rule | Institutions should establish rules to control name entries. |
| Requirement | 2.1.4 |
| Equivalence | e-PMG: Destinatário (*addressee*) |

<!-- p.137 -->

### 1.16 Originator

| Designation | Originator |
| Label | `earq.documento.originador` |
| Definition | Natural or legal person designated in the email address or login from which the document is generated and/or sent. |
| Purpose | To identify the originator of the document.<br>To provide information on the context of creation of the document.<br>To demonstrate the authenticity of a document, by indicating who is legally responsible for issuing it. |
| Applies to | Case file/dossier: NA<br>Volume: NA<br>Document: OA |
| Repeatability | Case file/dossier: -<br>Volume: -<br>Document: Not repeatable |
| Application note | Applies when the name of the originator is different from the name of the author or of the writer. |
| Examples | *Santos, José or José Santos* |
| Filling rule | Institutions should establish rules to control name entries. |
| Requirement | 2.1.4 / 4.2.6 |
| Equivalence | -- |

<!-- p.138 -->

### 1.17 Writer

| Designation | Writer |
| Label | `earq.documento.redator` |
| Definition | Person responsible for drawing up the content of the document. |
| Purpose | To identify the writer of the document.<br>To provide information on the context of creation of the document.<br>To demonstrate the authenticity of a document, by indicating who is responsible for articulating its content. |
| Applies to | Case file/dossier: NA<br>Volume: NA<br>Document: O |
| Repeatability | Case file/dossier: -<br>Volume: -<br>Document: Repeatable |
| Application note | Record even when the name of the writer is the same as the name of the author. |
| Examples | *Santos, José or José Santos* |
| Filling rule | Institutions should establish rules to control name entries. |
| Requirement | 2.1.4 / 4.2.6 |
| Equivalence | -- |

<!-- p.139 -->

### 1.18 Interested party

| Designation | Interested party |
| Label | `earq.documento.interessado` |
| Definition | Name and/or identification of the natural or legal person who is involved in, or has an interest in, the subject of the document. |
| Purpose | To make searching easier. |
| Applies to | Case file/dossier: O<br>Volume: NA<br>Document: NA |
| Repeatability | Case file/dossier: Repeatable<br>Volume: -<br>Document: - |
| Application note | The interested party may be qualified as, for example: defendant, victim, estate administrator, deceased whose estate is being administered, appellant, appellee, petitioner, applicant.<br>This metadata element should be recorded in a structured way, in two sub-elements, as follows:<br>interessadoNome<br>interessadoTipo |
| Examples | interessadoId: *José da Silva*<br>interessadoTipo: applicant<br>interessadoId: *987.745.465-73 (CPF)*[^tn: CPF and CNPJ are the Brazilian taxpayer registration numbers of natural persons and of legal entities respectively.]<br>interessadoTipo: petitioner<br>interessadoId: *59873/0001-38 (CNPJ)*<br>interessadoTipo: appellee<br>interessadoId: *8783000238 (staff registration number)*<br>interessadoTipo: victim |
| Filling rule | Institutions should establish rules to control name entries.<br>The organisation's internal interested parties may be registered by category, with identification data, to make automatic recording easier. E.g.: staff registration number, name, identity document. |
| Requirement | 2.1.5 / 4.2.6 |
| Equivalence | -- |

<!-- p.140 -->

### 1.19 Digital component identifier

| Designation | Digital component identifier |
| Label | `earq.componente.id` |
| Definition | Identifier of the digital components that make up the document. |
| Purpose | To establish the relationship between the document and the digital components needed to present it. |
| Applies to | Case file/dossier: NA<br>Volume: NA<br>Document: O |
| Repeatability | Case file/dossier: -<br>Volume: -<br>Document: Repeatable |
| Application note | A document may be made up of one or more digital components, which are the physical components of the document. In general, it can be said that the digital components are the computer files that make up a document.<br>Each component should be identified individually so that the document can be retrieved in full. |
| Examples | *A multimedia document may be stored in several files containing the text, images and sound and the relationships between them. The computer system needs to read each of them in order to present it to the user.*<br>*A document in .pdf format with a digital signature external to it, stored in two digital components.*<br>*The same situation applies to documents structured in databases.* |
| Filling rule | Should be filled in from the metadata element Digital component identifier: componente.Id. |
| Requirement | 2.1.6 / 2.1.8 / 2.1.20 |
| Equivalence | -- |

<!-- p.141 -->

### 1.20 Genre

| Designation | Genre |
| Label | `earq.documento.genero` |
| Definition | Indicates the documentary genre, that is, the configuration of the information in the document according to the system of signs used in communicating the document. |
| Purpose | To monitor the various documentary genres in a body of holdings for records management purposes.<br>To make searching easier. |
| Applies to | Case file/dossier: NA<br>Volume: NA<br>Document: F |
| Repeatability | Case file/dossier: --<br>Volume: --<br>Document: Not repeatable |
| Application note | -- |
| Examples | *Audiovisual; textual; cartographic; iconographic; multimedia.* |
| Filling rule | The institution needs to draw up a table of the genres and their designations, to make it easier to indicate them when recording. |
| Requirement | 2.1.4 |
| Equivalence | Nobrade: 1.5 Dimensão e suporte[^55]<br>e-PMG: Tipo[^56] (*type*) |

<!-- p.142 -->

### 1.21 Species

| Designation | Species |
| Label | `earq.documento.especie` |
| Definition | Indicates the documentary species, that is, the configuration of the information in the document according to the arrangement and nature of the information it contains. |
| Purpose | To complement the description of the document or the identification of the title.<br>To make searching easier. |
| Applies to | Case file/dossier: NA<br>Volume: NA<br>Document: F |
| Repeatability | Case file/dossier: -<br>Volume: -<br>Document: Not repeatable |
| Application note | Institutions may prepare, as a complementary management instrument, glossaries of the species of documents that are created in carrying out their functions and activities. The existence of tables may make it easier to record this element.<br>It relates to documentary type; description and title. |
| Examples | *Case file; official letter; minutes; report; project; record file.* |
| Filling rule | -- |
| Requirement | 2.1.4 |
| Equivalence | Nobrade: 1.5 Dimensão e suporte[^57] |

<!-- p.143 -->

### 1.22 Type

| Designation | Type |
| Definition | Indicates the documentary type, that is, the configuration of the documentary species according to the activity that generated it. |
| Purpose | To complement the description of the document or the identification of the title.<br>Allows searching limited to a given type. |
| Applies to | Case file/dossier: NA<br>Volume: NA<br>Document: F |
| Repeatability | Case file/dossier: -<br>Volume: -<br>Document: Not repeatable |
| Application note | Some institutions prepare, as a complementary instrument for managing their documents, glossaries of the documentary types that are created in carrying out their functions and activities. The existence of these tables may make it easier to record this element.<br>It relates to documentary species. |
| Examples | *Research report; letter rogatory; circular official letter; medical record; employee record.* |
| Filling rule | -- |
| Requirement | 2.1.4 |
| Equivalence | Nobrade: 1.5 Dimensão e suporte[^58] |

<!-- p.144 -->

### 1.23 Language

| Designation | Language |
| Label | `dc.language` |
| Definition | Language(s) in which the content of the document is expressed. |
| Purpose | To identify the language(s) of the content of the document.<br>To allow searching limited to a given language. |
| Applies to | Case file/dossier: NA<br>Volume: NA<br>Document: F |
| Repeatability | Case file/dossier: -<br>Volume: -<br>Document: Repeatable |
| Application note | More than one language may be recorded in the case of multilingual documents. |
| Examples | -- |
| Filling rule | Institutions should preferably use standards to identify languages, such as, for example, the standard ISO 639-2: 1998 – *Part 2: alpha-3 code* (*Codes for the representation of names of languages*). |
| Requirement | -- |
| Equivalence | Nobrade: 4.3 Idioma<br>e-PMG: Idioma (*Language*)<br>Dublin Core: Linguagem (*dc.Language*) |

<!-- p.145 -->

### 1.24 Number of sheets

| Designation | Number of sheets |
| Label | `earq.documento.folhaNum`<br>`earq.volume.folhaNum`<br>`earq.processo.folhaNum` |
| Definition | Indication of the number of sheets of a document. |
| Purpose | To allow control of sheets per case file and per volume.<br>To make it easier to register and access a specific document within the case file or dossier. |
| Applies to | Case file/dossier: OA<br>Volume: OA<br>Document: F |
| Repeatability | Case file/dossier: Not repeatable<br>Volume: Not repeatable<br>Document: Not repeatable |
| Application note | Used especially for managing non-digital case files, which limit the number of sheets, prompting the opening of volumes.<br>Institutions should set the rules for this type of action. |
| Examples | -- |
| Filling rule | -- |
| Requirement | 5.3.3 / See section 5.4 (Volumes: opening, closure and metadata) |
| Equivalence | -- |

<!-- p.146 -->

### 1.25 Sequential numbering of documents

| Designation | Sequential numbering of documents |
| Label | `earq.documento.sequencia` |
| Definition | Sequential numbering of the documents placed in a case file. |
| Purpose | To put the documents in a case file in order.<br>To control the integrity of the case file.<br>To make it easier to refer to a specific document. |
| Applies to | Case file/dossier: NA<br>Volume: NA<br>Document: OA<br>\*applies only to documents that form part of a case file. |
| Repeatability | Case file/dossier: -<br>Volume: -<br>Document: Not repeatable |
| Application note | Used to put the documents (and not the sheets) in order in digital case files. |
| Examples | -- |
| Filling rule | The documents should be numbered in the order in which they are placed in the case file, so as to guarantee its integrity. |
| Requirement | 5.3.3 |
| Equivalence | -- |

### 1.26 Indication of annexes

| Designation | Indication of annexes |
| Label | `earq.documento.anexo` |
| Definition | Indicates whether the document has annexes. |
| Purpose | To record the existence of annexes to a given document, to support control of its integrity and make access easier. |
| Applies to | Case file/dossier: NA<br>Volume: NA<br>Document: O |
| Repeatability | Case file/dossier: -<br>Volume: -<br>Document: Not repeatable |
| Examples | -- |
| Filling rule | -- |
| Requirement | 2.1.4 |
| Equivalence | -- |

<!-- p.147 -->

### 1.27 Indication of annotation

| Designation | Indication of annotation |
| Label | `earq.documento.anotacao` |
| Definition | Indicates whether the document has annotations. |
| Purpose | To record the existence of annotations made on a document after it was issued, to support its authenticity. |
| Applies to | Case file/dossier: NA<br>Volume: NA<br>Document: O |
| Repeatability | Case file/dossier: -<br>Volume: -<br>Document: Not repeatable |
| Examples | *Some common annotations are: noted, circulate for information, underlining, assignment of tasks.* |
| Filling rule | The system only indicates whether an annotation exists. The possible values are: yes / no.<br>The annotation itself ***is*** recorded in another metadata element or in a specific field and should be displayed together with the document. |
| Requirement | 2.1.4 |
| Equivalence | -- |

### 1.28 Unit responsible for carrying out the action

| Designation | Unit responsible for carrying out the action |
| Label | `earq.documento.unidadeExecucao` |
| Definition | Records the unit responsible for carrying out the action recorded in the document. |
| Purpose | To indicate the main unit responsible for the action, which is responsible for keeping the document before its transfer, transfer to permanent custody or destruction. |
| Applies to | Case file/dossier: NA<br>Volume: NA<br>Document: O |
| Repeatability | Case file/dossier: -<br>Volume: -<br>Document: Not repeatable |
| Examples | *Purchasing and tendering section (in the case of acquisition case files), human resources unit (in the case of a personnel dossier), school administration unit (students' dossiers).* |
| Filling rule | Fill in with the name of the unit. |
| Requirement | 2.1.4 |
| Equivalence | -- |

<!-- p.148 -->

### 1.29 Relationship with other documents

| Designation | Relationship with other documents |
| Label | `dc.Relation` |
| Qualifiers | `dc.Relation.isReferencedBy`<br>`dc.Relation.References`<br>References to other documents. |
|  | `dc.Relation.isPartOf`<br>`dc.Relation.hasPart`<br>Relates an extract of a document to the original document. |
| Definition | Record of the significant relationships of a document with other documents. |
| Purpose | To make the relationship explicit and to facilitate automatic processing and archival management.<br>To demonstrate the organic relationship of the documents.<br>To make it easier to search for information in related documents. |
| Applies to | Case file/dossier: OA<br>Volume: NA<br>Document: OA |
| Repeatability | Case file/dossier: Repeatable<br>Volume: -<br>Document: Repeatable |
| Application note | Institutions should establish the types of relationship that are to be controlled and their restrictions or conditions. These relationships may be expressed in the following ways:<br>• referenced or see also;<br>• has extract, is extract of.<br>The relationships between document, volume and case file/dossier are recorded in specific metadata elements, such as case file identifier and dossier identifier. |
| Examples | -- |
| Filling rule | -- |
| Requirement | 2.1.4 / 2.1.9 / 2.4 / 12.1.21 |
| Equivalence | e-PMG: Relação (*Relation*)<br>Dublin Core: Relação (*dc.Relation*) |

<!-- p.149 -->

### 1.30 Access levels

| Designation | Access levels |
| Label | `earq.nivelDeAcesso` |
| Definition | Indication of the levels of access to the document on the basis of secrecy classification and the protection of personal data. |
| Purpose | To ensure access only by authorised persons. |
| Applies to | Case file/dossier: O<br>Volume: NA<br>Document: O |
| Repeatability | Case file/dossier: Repeatable<br>Volume: -<br>Document: Repeatable |
| Application note | Institutions should establish the rules for the conditions of access and the indication of secrecy, according to their context and on the basis of the legislation.<br>It relates to the security classification table. |
| Examples | *Unclassified*<br>*Restricted*<br>*Secret*<br>*Top secret*<br>*Tax secrecy*<br>*Personal information*<br>*Patent* |
| Filling rule | It should be stated whether the document is unclassified or has some secrecy classification level, indicating the level of secrecy and any other grounds for secrecy. |
| Requirement | 2.1.4 / 7.3.1 / 7.3.2 |
| Equivalence | Nobrade: 4.1 condições de acesso<br>e-PMG:Direitos.classificacaodoGrauDesigilo (*rights.descriptor*)<br>Dublin Core: Direitos (*dc.rights*) |

<!-- p.150 -->

### 1.31 Expected declassification

| Designation | Expected declassification |
| Label | `earq.documento.previsaoDesclassificacao`<br>`earq.processo.nivelDeAcesso` |
| Definition | Indication of the date on which the access restriction is expected to end. |
| Purpose | To allow the identification of documents that may become unclassified when the time limit expires. |
| Applies to | Case file/dossier: O<br>Volume: NA<br>Document: O |
| Repeatability | Case file/dossier: Not repeatable<br>Volume: -<br>Document: Not repeatable |
| Application note | -- |
| Examples | -- |
| Filling rule | It is recommended to follow the ISO 8601 standard. |
| Requirement | -- |
| Equivalence | -- |

<!-- p.151 -->

### 1.32 Date of creation

| Designation | Date of creation |
| Label | `dc.date.created` |
| Definition | Chronological record (date and time) of the creation of the document. |
| Purpose | To indicate the place and date at which the document was created. |
| Applies to | Case file/dossier: O<br>Volume: NA<br>Document: O |
| Repeatability | Case file/dossier: Not repeatable<br>Volume: --<br>Document: Not repeatable |
| Application note | -- |
| Examples | -- |
| Filling rule | It is recommended to follow the ISO 8601 standard. |
| Requirement | 2.1.4 / 2.3.1 / 4.2.6 / 5.2.1 |
| Equivalence | Nobrade: 1.3 Data(s)<br>e-PMG: data.criação (*date.created*)<br>Dublin Core: Data (*dc.date.created*) |

### 1.33 Place of creation

| Designation | Place of creation |
| Label | `earq.documento.local` |
| Definition | Record of the place of creation of the document, also called the topical date. |
| Purpose | To indicate the place at which the document was created. |
| Applies to | Case file/dossier: NA<br>Volume: NA<br>Document: O |
| Repeatability | Case file/dossier: -<br>Volume: -<br>Document: Not repeatable |
| Application note | -- |
| Examples | -- |
| Filling rule | -- |
| Requirement | 2.1.4 / 2.3.1 / 4.2.6 / 5.2.1 |
| Equivalence | Nobrade: 1.3 Data(s) |

<!-- p.152 -->

### 1.34 Class

| Designation | Class |
| Label | `earq.classeId` |
| Definition | Identification of the class[^59] of the document on the basis of a classification scheme. |
| Purpose | To identify the intellectual location of the document within the organisational or functional structure. |
| Applies to | Case file/dossier: O<br>Volume: NA<br>Document: O |
| Repeatability | Case file/dossier: Not repeatable<br>Volume: -<br>Document: Not repeatable |
| Application note | Institutions should establish a classification scheme in order to apply this element. |
| Examples | -- |
| Filling rule | The code and/or the full name of the class in which the document is classified may be recorded. |
| Requirement | 1.3.1 / 2.1.4 / 2.1.9 / 4.2.6 / 5.4.3 |
| Equivalence | -- |

<!-- p.153 -->

### 1.35 Expected disposition

| Designation | Expected disposition |
| Label | `earq.documento.destinacao`<br>`earq.processo.destinacao` |
| Definition | Indication of the next disposition action (transfer, destruction or transfer to permanent custody) expected for the document, in compliance with the retention schedule. |
| Purpose | To support control of the life cycle of the document. |
| Applies to | Case file/dossier: O<br>Volume: NA<br>Document: O |
| Repeatability | Case file/dossier: Not repeatable<br>Volume: -<br>Document: Not repeatable |
| Application note | For the purposes of this instrument, transfer is considered a disposition action.<br>Institutions should establish a retention schedule associated with the classification scheme in order to apply this element.<br>This element is related to *1.33*. |
| Examples | -- |
| Filling rule | Should be filled in automatically by the SIGAD.<br>Permitted values: destruction, transfer and transfer to permanent custody. |
| Requirement | 1.3.13 / 3.1.4 / 5.4.3 |
| Equivalence | Nobrade: 3.2 Avaliação, eliminação e temporalidade[^60]<br>e-PMG: Destinação.ação (*disposal.action*) |

<!-- p.154 -->

### 1.36 Retention period

| Designation | Retention period |
| Label | `earq.documento.prazoGuarda`<br>`earq.processo.prazoGuarda` |
| Definition | Indication of the period set in the retention and disposition schedule for carrying out the disposition. |
| Purpose | To support control of the life cycle of the document. |
| Applies to | Case file/dossier: O<br>Volume: NA<br>Document: O |
| Repeatability | Case file/dossier: Not repeatable<br>Volume: -<br>Document: Not repeatable |
| Application note | Institutions should establish a retention and disposition schedule associated with the classification scheme in order to apply this element.<br>This element is related to *1.32*. |
| Examples | -- |
| Filling rule | Should be filled in automatically by the SIGAD. |
| Requirement | 1.3.13/ 2.1.4 / 3.1.4 / 5.4.3 |
| Equivalence | Nobrade: 3.2 Avaliação, eliminação e temporalidade[^61]<br>e-PMG: Destinação.prazoDeGuarda (*disposal.timePeriod*) |

<!-- p.155 -->

### 1.37 Location

| Designation | Location |
| Label | `earq.documento.localização`<br>`earq.volume.localização`<br>`earq.processo.localização` |
| Definition | Current storage location of the document.<br>It may be a place (storeroom, shelving unit, digital repository), a physical notation. |
| Purpose | To allow documents to be located on any media.<br>To monitor the storage of documents. |
| Applies to | Case file/dossier: OA<br>Volume: F<br>Document: OA |
| Repeatability | Case file/dossier: Not repeatable<br>Volume: Not repeatable<br>Document: Not repeatable |
| Application note | Should be used, as mandatory, when the document is kept in another storage area, whether virtual or physical.<br>Used mainly for non-digital documents, for the non-digital part of hybrid documents. |
| Examples | *Storeroom 201, shelving unit 8, shelf 2;*<br>*Box 3.456;*<br>*IFP documentation centre, alpha repository;*<br>*Notation XY.2540.* |
| Filling rule | Institutions should establish rules for recording the location of non-digital documents, according to their custody and storage environment. |
| Requirement | 2.1.4 / 2.4.1 / 2.4.2 / 5.5.1 / 5.5.3 / 5.5.4 / 5.5.7 / 7.10.3 |
| Equivalence | e-PMG: Locao (*location*) |

[^52]: See the definition of capture in Part I, section 8.1 of e-ARQ Brasil.

[^53]: The *Handle System* is an information service that provides a persistent identifier on networks such as the internet. Available at: www.handle.net.

[^54]: According to the *Norma brasileira de descrição arquivística* [Brazilian Standard for Archival Description] – Nobrade (2006), the author should be recorded as a sub-element of the title. Available at: https://www.gov.br/conarq/pt-br/centrais-de-conteudo/publicacoes/nobrade.pdf. Accessed on: 4 fev. 2022.

[^55]: The dimension information should be recorded in association with the genre.

[^56]: In the case of records, the genre of the document should be given in this element.

[^57]: The dimension information should be recorded in association with the genre, species or type. According to Nobrade, with the exception of textual documents, all other genres should preferably be quantified by species or type.

[^58]: The dimension information should be recorded in association with the genre, species or type. According to Nobrade, with the exception of textual documents, all other genres should preferably be quantified by species or type.

[^59]: The term *class* should be understood as a generic designation that includes the other levels of the classification scheme, that is, subclass, group and subgroup.

[^60]: Record of information on disposition, retention periods and dates for carrying out the planned actions relating to the unit of description. Recommended in Nobrade for documents in the intermediate stage.

[^61]: Same as the previous note.
