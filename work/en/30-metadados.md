<!-- p.111 -->

## Metadata

The approach adopted in this work was based on the definition of the term metadata as “structured data that describe and make it possible to find, manage, understand and/or preserve records over time”.

The premises that guided the creation of this metadata scheme were:
- complementing the SIGAD requirements, covering the identification of documents (simple documents, case files (*processos*) or dossiers, which may be in non-digital, hybrid or digital format) and the actions for managing their life cycle;
- reusing metadata elements from similar schemes already established by national and international organisations, with a view to ensuring the interoperability of systems. We chose to align with the model under development by the Working Group on the e-Government Metadata Standard (e-PMG), part of the e-Government Interoperability Standards (e-PING).

In this second version of e-ARQ Brasil the organisation of the metadata was changed, mainly with regard to the class metadata and to the recording of events.

The class metadata were separated into “Class identification” and “Class management events”. The former concern the information relating to each class, including the information related to the scheduled retention period and disposition. The latter concern the changes made to each class, such as a change of subordination, a change of retention period etc.

The metadata relating to events (life-cycle management, case-file management, class management and preservation) were structured so as to record a set of information about each event carried out/controlled by the SIGAD, which identify the event, the agent responsible for it and the outcomes or consequences of the event. For each group of events, the types of event to be recorded in metadata were also listed. This modelling was based on the proposal presented in the PREMIS data dictionary.

<!-- p.112 -->

### Methodology

The specification of this metadata scheme involved four stages:
- identification of the metadata referred to in e-ARQ Brasil;
- supplementing the metadata on the basis of standards and bibliographic references from the fields of archival science and diplomatics;
- comparison of the initial survey with similar national and international metadata schemes, norms and standards;
- analysis, definition and approval of the scheme.

The starting point of the initial survey was the identification of the metadata referred to in e-ARQ Brasil itself, in particular in the description of the stages of records management in Part I, and in the functional and non-functional requirements of the SIGAD in Part II. This survey was limited to the functional aspects of the organisation of records (classification scheme and maintenance of documents); routing and workflow; capture; appraisal and disposition of documents; searching, retrieval and presentation of documents; security; storage; preservation; and administrative functions.

Research into the Brazilian rules that regulate registry services made it possible to supplement the definition of elements related to the identification and management of case files and dossiers. Bibliographic references from the fields of archival science and diplomatics provided input for the identification and description of metadata elements, such as writer, originator, interested party, joining etc. In the revision of this second version, the following references were consulted:
- *Dicionário brasileiro de terminologia arquivística* [Brazilian Dictionary of Archival Terminology], National Archives of Brazil, 2005;
- *Dicionário de terminologia arquivística* [Dictionary of Archival Terminology], Association of Brazilian Archivists – São Paulo Regional Branch, 1996;
- *Manual de gestão de processos e de expedientes no âmbito da Universidade Estadual de Campinas* [Manual for the management of case files and official correspondence at the State University of Campinas], State University of Campinas;
- Interministerial Ordinance MJ/MP n. 1.677, of 7 October 2015, which defines the general procedures for carrying out registry activities in the bodies and entities of the federal public administration;
- Requisitos para apoiar a presunção de autenticidade de documentos arquivísticos eletrônicos [Requirements supporting the presumption of authenticity of electronic records], InterPARES, 2006;
- *Norma geral internacional de descrição arquivística – ISAD(G)* [General International Standard Archival Description], International Council on Archives, 1999.

National and international schemes, norms and standards were used as references, and those aimed at records management were compared directly with the initial survey of metadata, in order to identify similarities and the appropriate reuse of definitions. The main ones used were:
- ABNT NBR ISO 23081-1:2019 – Informação e documentação – Processos de gestão de documentos de arquivo – Metadados para documentos de arquivo [Information and documentation – Records management processes – Metadata for records];
- ISO 15836:2017 – Dublin Core metadata element, set. 2017;
- e-Government metadata standard – e-GMS, United Kingdom, v. 3.0, 2004;
- Metainformação para interoperabilidade [Metainformation for Interoperability] of Portugal – MIP, 2006;
- Model requirements for the management of electronic records – MoReq 2, 2007;
- <!-- p.113 -->e-Government Metadata Standard – e-PMG, Brazil;
- PREMIS – Data dictionary for preservation metadata, version 3, 2015.

### Organisation of the metadata scheme

Metadata were defined for the entities: *document* (document, volume and case file/dossier), *life-cycle management event*, *case file/dossier management event*, *class*, *class management event*, *digital component*, *preservation event* and *agent*.

Below is a model that represents these entities and their relationships in simplified form. The Entity-Relationship Model (MER) drawn up from the metadata scheme, in greater detail, is given in an annex.

```mermaid
flowchart TD
  EGC["Class<br/>management<br/>event"] --- CL["CLASS"]
  CL --- PROC["Case file"]
  CL --- DOC["Document"]
  PROC --- VOL["Volume"]
  VOL --- DOC
  DOC --- CD["Digital component"]
  PROC --- EGP["Case file/dossier<br/>management event"]
  DOC --- EGP
  PROC --- ECV["Life-cycle<br/>management event"]
  DOC --- ECV
  CD --- EPR["Preservation<br/>event"]
  EGC --- AG["CLASS"]
  EGP --- AG
  ECV --- AG
  EPR --- AG
```

This model should be understood as follows:[^tn: In the printed diagram the bottom-left box is labelled “CLASSE” (class), but it is linked to all four event boxes, which is the role the text below gives to the agent; it is probably a misprint for “AGENTE” (agent). It is transcribed as printed.]

**Document** refers to the document that has been captured by the SIGAD, that is, declared as a record and incorporated into the system by means of registration, classification, filing etc. This is the most important entity of a SIGAD.

Records are related to one another, forming aggregations called case files or dossiers. Records may be classified and managed in two ways: aggregated in case files or dossiers, or individually (document by document).

Case files/dossiers, in turn, may be divided into volumes. This practice originates in non-digital documents, so that volumes are of a size and weight that are easy to handle. In the case of digital documents, this practice may prove appropriate in situations where division into volumes makes it easier to handle the case files/dossiers, for example in selection, transfer and other activities.

In general, most *case files/dossiers* do not have more than one *volume*. In this case, the concept of *volume* is transparent to users.

*Records* are:
- stored in a *volume* of a *case file/dossier*; or classified directly in some *class*.
- Every record must be related to a volume or to a class at the moment of capture into the SIGAD.
- <!-- p.114 -->Every digital record is made up of one or more digital components.
- Over the life cycle, a series of events occurs to the document, and they should be recorded in the SIGAD. Each record is related to a series of life-cycle management events and case-file management events.

**Life-cycle management event** refers to the management actions that occur to records over their life cycle, such as capture, classification, declassification, destruction, transfer, transfer to permanent custody, among others.
- A life-cycle management event is related to the document and to the agent responsible for the action.

**Case file/dossier management event** refers to the registry procedures carried out on case files, such as opening of a volume/case file/dossier, closure of a volume/case file/dossier, routing, joining, detachment, removal of documents, splitting, among others.
- A case file/dossier management event is related to the document (when applicable), to the case file and to the agent responsible for the action.

**Class** refers to the various levels of aggregation of the classification scheme: classes, subclasses, groups and subgroups, which are organised hierarchically. A classification scheme is made up of a hierarchy of classes, subclasses, groups and subgroups in a tree structure, which may be identified by codes. In the context of e-ARQ Brasil, the class entity refers generically to the levels mentioned. Thus, when a requirement deals with the class, all the levels of the classification scheme are being considered.

Each class also has associated with it information about the retention and the scheduled disposition of the documents classified in it.

A *class* that has other *classes* subordinate to it must not contain *case files/dossiers* or *records*.

All changes made to the classification scheme and to the retention and disposition schedule should be recorded in the class management events.

Classes are related to:
- other *classes* subordinate to them; or
- *case file/dossier*; and/or
- records; and
- class management event.

**Class management event** refers to the actions of maintaining the classification code and the retention and disposition schedule, which involve changing the attributes of classes, such as: change of class name, change of subordination, change of scheduled retention, among others.
- A class management event is related to the class and to the agent responsible for the action.

**Digital component** refers to the digital objects that make up the digital record. In general terms, digital components can be said to be the computer files that contain the information on content, form and composition needed to present the record.

A series of preservation events occurs to digital components to allow continued access over time, and it should be recorded by the SIGAD.
- <!-- p.115 -->Each document is related to one or more digital components.
- Each digital component is related to a series of preservation events.

**Preservation event** refers to the preservation actions carried out on digital components, such as migration (refreshing, conversion), compression, validation, decipherment.
- A preservation event is related to the digital component and to the agent responsible for the preservation action.

**Agent** refers to the users who access the SIGAD.
- An agent is related to the life-cycle management event for which it was responsible.
- An agent is related to the case file/dossier management event for which it was responsible.
- An agent is related to the preservation event for which it was responsible.
- An agent is related to the class management event for which it was responsible.

The digital record is the presentation, in a format accessible to a human being or to a system, of one or several digital components that are related to one another. In addition, as mentioned above, digital records are related to one another, forming conceptual aggregations, that is, case files and dossiers. A case file or dossier may contain one or more volumes. A volume may contain one or more documents. Each document is made up of one or more digital components.

The drawing below illustrates the relationships between records, and between a record and its digital components.

```mermaid
flowchart TD
  P["CASE FILE/DOSSIER"] --> V1["Volume 1"]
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
  D11 --> CA["DIGITAL<br/>COMPONENT a"]
  D11 --> CB["DIGITAL<br/>COMPONENT b"]
  D21 --> CC["DIGITAL<br/>COMPONENT c"]
  D21 --> CDd["DIGITAL<br/>COMPONENT d"]
  D2A ~~~ CE["DIGITAL<br/>COMPONENT e"]
  D31 --> CF["DIGITAL<br/>COMPONENT f"]
  D3A --> CH["DIGITAL<br/>COMPONENT h"]
  D3A ~~~ CX["..."]
  D3A --> CN["DIGITAL<br/>COMPONENT n"]
```

The metadata elements are grouped according to the following structure:

<!-- p.116 -->

#### 1 Document

- 1.1 Document identifier
- 1.2 Document number
- 1.3 Registry number
- 1.4 Case file/dossier identifier
- 1.5 Case file registry number
- 1.6 Volume identifier
- 1.7 Volume number
- 1.8 Medium type
- 1.9 Status
- 1.10 Version identifier
- 1.11 Title
- 1.12 Description
- 1.13 Subject
- 1.14 Author
- 1.15 Addressee
- 1.16 Originator
- 1.17 Writer
- 1.18 Interested party
- 1.19 Digital component identifier
- 1.20 Genre
- 1.21 Species
- 1.22 Type
- 1.23 Language
- 1.24 Number of sheets
- 1.25 Sequential numbering of documents
- 1.26 Indication of annexes
- 1.27 Indication of annotation
- 1.28 Unit responsible for carrying out the action
- 1.29 Relationship with other documents
- 1.30 Access levels
- 1.31 Expected declassification
- 1.32 Date of creation
- 1.33 Place of creation
- 1.34 Class
- 1.35 Scheduled disposition
- 1.36 Retention period
- 1.37 Location

<!-- p.117 -->

#### 2 Management event

- 2.1 Life-cycle management events
  - 2.1.1 Event identifier
  - 2.1.2 Event type
  - 2.1.3 Case file/dossier identifier
  - 2.1.4 Document identifier
  - 2.1.5 Batch identifier
  - 2.1.6 Event date and time
  - 2.1.7 Agent responsible for the event
  - 2.1.8 Event detail
- 2.2 Case file/dossier management events
  - 2.2.1 Event identifier
  - 2.1.2 Event type
  - 2.1.3 Case file identifier
  - 2.1.4 Volume identifier
  - 2.1.5 Event date and time
  - 2.1.6 Agent responsible for the event
  - 2.1.7 Document identifier

#### 3 Class

- 3.1 Class identifier
- 3.2 Class name
- 3.3 Class code
- 3.4 Class subordination
- 3.5 Indication of permission for use
- 3.6 Indication of active/inactive class
- 3.7 Retention period in the current phase
- 3.8 Counting event in the current phase
- 3.9 Retention period in the intermediate phase
- 3.10 Counting event in the intermediate phase
- 3.11 Final disposition
- 3.12 Secrecy associated with the class
- 3.13 Remarks

<!-- p.118 -->

#### 4 Class management events

- 4.1 Event identifier
- 4.2 Event type
- 4.3 Affected class identifier
- 4.4 Event date and time
- 4.5 Agent responsible for the event
- 4.6 Previous attribute value

#### 5 Digital component

- 5.1 Digital component identifier
- 5.2 Original name
- 5.3 Size
- 5.4 Creating software
- 5.5 Composition level
- 5.6 Inhibitor
- 5.7 File format
- 5.8 Location
- 5.9 Medium
- 5.10 Software dependency
- 5.11 Hardware dependency
- 5.12 Other dependencies
- 5.13 Relationship with other digital components
- 5.14 Fixity
- 5.15 Digital signature

#### 6 Preservation event

- 6.1 Event identifier
- 6.2 Event type
- 6.3 Digital component identification
- 6.4 Event date and time
- 6.5 Agent responsible for the event
- 6.6 Event outcome
- 6.7 Event details

#### 7 Agent

- 7.1 Agent identifier
- 7.2 Agent name
- 7.3 Agent status

<!-- p.119 -->

For the metadata elements relating to the identification of the *document*, an individual sheet was drawn up that details each element and presents the following information:

| Designation |  |
| Label |  |
| Definition |  |
| Purpose |  |
| Applies to | Case file/Dossier<br>Volume<br>Document |
| Repeatability |  |
| Application note |  |
| Examples |  |
| Filling rule |  |
| Requirement |  |
| Equivalence |  |

**Designation:** indication of the name assigned to the element.

**Label:** standard name that must be used to identify the element, in order to facilitate the interoperability of systems.

**Definition:** indicates what information should be recorded in the metadata element.

**Purpose:** the reference for what is intended to be achieved by applying the element.

**Applies to:** indicates the obligation to apply the element at each level of aggregation: document, volume, case file/dossier. The possible values are: *mandatory (O); mandatory if applicable (OA); optional (F);* or *not applicable (NA).*

**Repeatability:** indicates whether the information may be recorded more than once for the same document, volume or case file/dossier.

**Application note:** suggests ways of applying the element.

Examples: presents some examples of application that explain the element.

**Filling rule:** rule that specifies the values, the encoding or the authority list (list of authorised values) agreed for filling in the element.

**Requirement:** the functional requirements related to the metadata element.

**Equivalence:** references to equivalent elements in other metadata schemes.

<!-- p.120 -->

For the metadata elements relating to the identification *of class, agent* and *digital component*, an individual sheet was drawn up that details each element and presents the following information:

| Designation |  |
| Label |  |
| Definition |  |
| Purpose |  |
| Obligation |  |
| Repeatability |  |
| Application note |  |
| Examples |  |
| Filling rule |  |
| Requirement |  |
| Equivalence |  |

**Designation:** indication of the name assigned to the element.

**Label:** standard name that must be used to identify the element, in order to facilitate the interoperability of systems.

**Definition:** indicates which information should be recorded in the metadata element.

**Purpose:** the reference for what is intended to be achieved by applying the element.

**Obligation:** indicates the obligation to apply the element. The possible values are: *mandatory (O); mandatory if applicable (OA); optional (F); or not applicable (NA).*

**Repeatability:** indicates whether the information may be recorded more than once for the same document, volume or case file/dossier.

**Application note:** suggests ways of applying the element.

**Examples:** presents some examples of application that explain the element.

**Filling rule:** rule that specifies the values, the encoding or the authority list (list of authorised values) agreed for filling in the element.

**Requirement:** the functional requirements related to the metadata element.

**Equivalence:** references to equivalent elements in other metadata schemes.

For the metadata elements relating to the recording of *events* (life-cycle management, case file/dossier management, class management and preservation), a sheet was drawn up that specifies the information to be recorded about each event.

<!-- p.121 -->

| Designation |  |
| Label |  |
| Definition |  |
| Obligation |  |
| Repeatability |  |
| Filling rule |  |
| Requirement |  |
| Equivalence |  |

**Designation:** indication of the name assigned to the element.

**Label:** standard name that must be used to identify the element, in order to facilitate the interoperability of systems.

**Definition:** indicates what information should be recorded in the metadata element.

**Obligation:** indicates the obligation to apply the element. The possible values are: *mandatory (O); mandatory if applicable (OA); optional (F); or not applicable (NA).*

**Repeatability:** indicates whether the information may be recorded more than once for the same document, volume or case file/dossier.

**Filling rule:** rule that specifies the values, the encoding or the authority list (list of authorised values) agreed for filling in the element.

**Requirement:** the functional requirements related to the metadata element.

**Equivalence:** references to equivalent elements in other metadata schemes.

### Note on filling in date/time

The metadata elements referring to date and time information should be recorded in accordance with ISO 8601:2019 *Date and time - Representations for information interchange.*
