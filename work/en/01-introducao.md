<!-- p.10 -->

## Introduction

The preparation of e-ARQ Brasil was based on similar documents already published at the beginning of the 2000s by various European and American institutions. At the time, the base document used was the *Modelo de requisitos para a gestão de arquivos eletrônicos* [Model requirements for the management of electronic records] – MoReq, published in 2001 by the DLM Forum and the European Commission. The decision to prepare a requirements model of our own, distinct from MoReq, arose from the need to introduce procedures and concepts that would be understandable and suited to Brazilian legislation, as well as to our administrative and archival tradition, which differs in many respects from the European and North American context. In addition, it was considered necessary to present concepts, methods and guidelines that would underpin the planning of records management actions, in order to assist professionals in specific programmes and projects. Other important references that supported the first version were the standard DOD 5015.2-STD – *Design criteria standard for electronic records management software applications* (USA, Department of Defense, 2002), the *Requirements for electronic records management systems: functional requirements* (UK, Public Record Office, 2020), as well as the results and publications of the InterPARES Project[^2] and the standard AS ISO 15.489/2002 (STANDARDS AUSTRALIA INTERNATIONAL, 2002).

e-ARQ Brasil took into account the existence of a substantial body of digital documents that has been dealt with by specialists in various fields, among them archival science and information technology. The document started from the definition of the concepts of record and digital record, based on the foundations of diplomatics and archival science, and emphasised the concepts and practice of records management, in order to provide a set of requirements that is broad, rigorous and of high quality.

| **What is e-ARQ Brasil?** |
|---|
| It is a specification of requirements to be met by the organisation that creates/receives documents, by the archival management system and by the documents themselves, in order to ensure their reliability and authenticity, as well as access to them, for as long as necessary.<br><br>In addition, e-ARQ Brasil may be used to guide the identification of digital records. |

e-ARQ Brasil establishes minimum requirements for a Computerised Archival Records Management System (SIGAD), regardless of the technological platform on which it is developed and/or implemented.

The requirements are addressed to everyone who uses computerised systems as part of their routine work of creating, receiving, storing and accessing records. A SIGAD may include a computerised registry system, among other records management functions.

e-ARQ Brasil specifies all the activities and technical operations of records management. All these activities may be performed by the SIGAD, which, having been developed in compliance with the requirements presented here, will lend credibility to the creation and maintenance of records.

<!-- p.11 -->

### 1 Objectives

- To guide the implementation of records management for digital and non-digital records;
- to provide technical and functional specifications, as well as metadata, to guide the acquisition and/or the specification and development of computerised archival records management systems.

### 2 Scope and use

e-ARQ Brasil should be used to develop a computerised system, or to evaluate an existing one, whose main activity is records management.

e-ARQ Brasil applies to systems that create and maintain only digital documents and to systems that comprise digital, non-digital and hybrid documents. With regard to non-digital documents, the system only supports recording the metadata of those documents. In the case of digital documents, the system includes the documents themselves, or the reference to digital documents external to the SIGAD, as well as the metadata.

Provided that the organisation establishes a records management programme, e-ARQ Brasil applies to the public and private sectors in any sphere and field of action, and serves for all types of records. It is equally intended for the documents relating to the support activities and the core activities of a body or entity, and it is not restricted to a specific line of activity. It may be adopted as a standard or norm by the federal, state and municipal public administration, in the Executive, Legislative and Judicial branches, in order to standardise the development and acquisition of systems intended to create and maintain records in digital format.

e-ARQ Brasil is especially addressed to:
- records management professionals: to guide the performance of these services from an archival approach;
- information technology professionals: to guide the development of a SIGAD in compliance with the requirements laid down;
- auditors: as a basis for auditing or inspecting the installed SIGAD;
- potential users of a SIGAD: as support in drawing up a call for tenders for the supply of software;
- potential buyers of external records management services: as auxiliary material for specifying the services to be bought;
- academic institutions and professional training organisations: as a reference document and teaching resource for training in records management.

All the content of this document is in line with the policy of the National Archives Council (CONARQ), which oversees the special protection of archival documents and, in particular, the preservation of the digital archival heritage. The guidance, policies and specifications contained in this document are aligned with the need to ensure that digital records are created and maintained in a reliable and authentic manner, and remain accessible.

The content of this document is in the public domain, and there are no restrictions on its reproduction or on the use of the information it contains. It may be reproduced on any medium, without the need for specific authorisation, provided that credit is given to the National Archives Council. Use of the material, in whole or in part, for disparaging purposes will be subject <!-- p.12 -->to legal action by the National Archives Council, which is attached to the National Archives (of Brazil), a body of the Ministry of Justice and Public Security, the copyright holder.

The use of all or part of the content of this document for commercial purposes is prohibited.

### 3 Limits of the specification

e-ARQ Brasil comprises a wide variety of requirements for different spheres of action, lines of activity and types of document. However, e-ARQ Brasil alone does not cover all the requirements any body or entity needs in order to create, maintain and provide access to digital documents. Organisations have distinct legal and regulatory requirements that should be taken into account when adopting this model. Each organisation should consider its activities, the documents it creates, and the context in which the document is created and maintained, and, depending on the situation, add specific requirements and/or ensure that the requirements listed here as optional or highly desirable can be classified as mandatory. In addition, the success of the implementation depends on a series of decisions that will require the adoption of a comprehensive archival policy, which is not limited purely and simply to selecting a piece of software or adapting an existing one.

e-ARQ Brasil, although it discusses various aspects of records management, leaves it to each organisation or group of organisations to decide how to adopt it, that is, whether in modular or complete form. Some chapters or sections of requirements are not wholly mandatory to support carrying out records management, and their adoption is left to the organisation's discretion, according to its context. It should be stressed that this document was prepared for professionals in the fields of administration, archives and information technology, and requires interaction between them for the implementation to be successful.

Finally, it should be noted that the records management of image, audiovisual and sound documents, among others, demands specific management and description metadata that are not covered by this standard. Merely by way of illustration, the following are cited: a) photographs: chromaticity and expressive dimension; b) sound recordings: duration, interviewer, interviewee; c) films: chromaticity, direction and duration; d) maps: metric scale etc. When the SIGAD covers these documents, specific metadata should be implemented to ensure that they are incorporated into the institution's records management programme.

### 4 Standards and other reference guidance

#### 4.1 Standards

a. On the specification of functional security requirements:
- ISO/IEC 15408-1:2009 – Evaluation criteria for IT security.

b. On records management:
- ABNT NBR ISO 15489-1:2018 – *Gestão de documentos de arquivo. Parte 1: Conceitos e princípios* [Records management. Part 1: Concepts and principles].
- ABNT NBR ISO 30300:2016 – *Sistema de gestão de documentos de arquivo – Fundamentos e vocabulário* [Management systems for records – Fundamentals and vocabulary].
- ABNT NBR ISO 30301:2016 – *Sistema de gestão de documentos de arquivo – Requisitos* [Management systems for records – Requirements].
- ABNT NBR ISO 30302:2017 – *Sistema de gestão de documentos de arquivo – Diretrizes para implementação* [Management systems for records – Guidelines for implementation].

<!-- p.13 -->

c. On preservation:
- ISO 14721:2012 – Reference model for an open archival information system (OAIS).

d. On metadata:
- ABNT NBR ISO 23081-1:2019 – *Metadados para documentos de arquivo – Parte 1: Princípios* [Metadata for records – Part 1: Principles].
- ABNT NBR ISO 23081-2:2020 – *Gerenciamento de metadados para documentos de arquivo – Parte 2: Problemas conceituais e implementação* [Managing metadata for records – Part 2: Conceptual and implementation issues].
- ISO 15836-1:2017 – Information and documentation – the Dublin Core metadata2 element.

#### 4.2 Resolutions of the National Archives Council

- CONARQ Resolution n. 1, of 18 October 1995
Provides for the need to adopt document classification schemes and/or codes in current archives that take into account the nature of the subjects resulting from their activities and functions.

- CONARQ Resolution n. 5, of 30 September 1996
Provides for the publication of notices for the destruction of documents in the Official Gazettes of the Union, the Federal District, the States and the Municipalities.

- CONARQ Resolution n. 20, of 16 July 2004
Provides for the inclusion of digital documents in the records management programmes of the bodies and entities that are members of the National Archives System.

- CONARQ Resolution n. 24, of 3 August 2006
Establishes guidelines for the transfer and the transfer to permanent custody of digital records to public archival institutions.

- CONARQ Resolution n. 36, of 19 December 2012
Provides for the adoption of the guidelines for the records management of corporate email by the bodies and entities that are members of the National Archives System (SINAR).

- CONARQ Resolution n. 37, of 19 April 2012
Approves guidelines for the presumption of authenticity of digital records.

- CONARQ Resolution n. 39, of 29 April 2014
Establishes guidelines for the implementation of trustworthy digital repositories for the transfer and the transfer to permanent custody of digital records to archival institutions of the bodies and entities that are members of the National Archives System (SINAR). [As reworded by Resolution n. 43, of 4 September 2015]

- CONARQ Resolution n. 40, of 9 December 2014
Provides for the procedures for the destruction of documents within the bodies and entities that are members of the National Archives System (SINAR).

- CONARQ Resolution n. 45, of 14 February 2020
Deals with guidelines for the preparation and use of the technical records management instruments by the bodies and entities that are members of the National Archives System (SINAR).

<!-- p.14 -->

#### 4.3 Standards and requirements models for computerised archival records management systems

- Design criteria standard for electronic records management software applications: DOD 5015.2-STD, 2002.
- MoReq – *Modelo de requisitos para a gestão de arquivos eletrônicos*, 2002.
- MoReq 2010 – Modular Requirements for Records Systems, 2011.
- Requirements for electronic records management systems: functional requirements, United Kingdom, 2002.

#### 4.4 Metadata standards, models and schemes

- e-Government Metadata Standard – e-GMS, United Kingdom, v. 3.0, 2004.
- *Metainformação para Interoperabilidade de Portugal* [Metainformation for Interoperability of Portugal] – MIP, Lisbon, 2006.
- MoReq 2 – Model requirements for the management of electronic records update and extension, 2007.
- *Padrão de Metadados do Governo Eletrônico* [Electronic Government Metadata Standard] – e-PMG, Brazil, version 1.1, 2014.
- PREMIS Data Dictionary for Preservation Metadata – version 3, 2015.

#### 4.5 Guidance on the management and preservation of digital documents

- *Directrices para la preservación del patrimonio digital* [Guidelines for the preservation of digital heritage], UNESCO, 2002.
- *Documentos de arquivo electrónico: manual para arquivistas* [Electronic records: a workbook for archivists], ICA, Study n. 16, 2005.
- Electronic Records Management Initiative. Available at: http://www.archives.gov/ records-mgmt/initiatives/erm-overview.html.
- InterPARES Project. Available at: http://www.interpares.org.
- Management, appraisal and preservation of electronic records guidelines. The National Archives, UK.

### 5 Organisation of the specification

e-ARQ Brasil is divided into two parts. Part I, *Records management*, aims to provide a theoretical and conceptual framework so that each body or entity can develop a records management programme. Part II, *Specification of requirements for computerised archival records management systems*, describes the requirements needed to develop the SIGAD.

Part I contains nine chapters, some divided into sections, and deals with archival policy, with the planning and implementation of the records management programme, with the procedures and controls of the SIGAD and with the instruments used in records management.

Part II is organised into functional requirements, non-functional requirements, metadata, glossary and references.

Functional requirements are those that specify a function that the system should be able to perform from the end user's point of view. In e-ARQ Brasil, the functional requirements comprise eight chapters, divided into sections, and deal with the organisation of documents (including the classification scheme), capture, appraisal (including disposition), information retrieval, creation of documents, routing, security and preservation.

<!-- p.15 -->

Non-functional requirements are those that are not directly related to the functionality of the system but are relevant to its implementation. Accordingly, it should be stressed that, when a SIGAD is implemented, it is necessary to check and observe compliance with these requirements, taking into account the legal, administrative and technological contexts of each institution, so as to comply with the requirements of this specification. In e-ARQ Brasil, the non-functional requirements comprise seven chapters, and deal with storage, administrative functions, compliance with legislation and regulations, usability, interoperability, availability, performance and scalability.

Each section comprises a preamble and the list of the requirements corresponding to that section. The requirements are presented in numbered tables with the corresponding statement and the classification of the obligation levels.

The metadata scheme presents elements relating to document, class, digital component, life-cycle management events, case-file (*processo*) management events, class management events, preservation events and agent.

### Obligation of the requirements

The requirements have been classified as mandatory, highly desirable and optional, according to the greater or lesser degree to which they are needed for the SIGAD to perform its functions.

In e-ARQ Brasil, the requirements were considered:

**(O)** mandatory when indicated by the phrase: “The SIGAD **must**...”

**(AD)** highly desirable when indicated by the phrase: “It is **highly desirable** that the SIGAD ...”

**(F)** optional when indicated by the phrase: “The SIGAD **may**...”

**MUST** = the requirement is essential.

**HIGHLY DESIRABLE** = there may be valid reasons in particular circumstances to ignore a given item, but the full implications should be carefully examined before choosing a different course.

**MAY** = the requirement is optional.

For both the requirements considered highly desirable and the optional requirements, it should be noted that an implementation that does not include a given highly desirable or optional item should be prepared to interoperate with another implementation that does include the item, even if with reduced functionality. Conversely, an implementation that includes a highly desirable or optional item should be prepared to interoperate with another implementation that does not include the item.

Some chapters or sections are wholly optional, and the decision to adopt that set of requirements as a whole will depend on the organisation's context, on identified needs and on the controls and procedures adopted. These cases are indicated in the respective preambles.

### Obligation of the metadata

The metadata presented in this document have also been classified according to the greater or lesser degree to which they are needed to support the functionality of the SIGAD.

Each metadata element is classified as:

**(O)** mandatory

**(OA)** mandatory, if applicable

<!-- p.16 -->

**(F)** optional

**Mandatory** = the element should, compulsorily, be present.

**Mandatory, if applicable** = the element may or may not be applicable, but, if applicable, its presence is mandatory.

**Optional** = optional elements relate to the implementation of the SIGAD, and it is for the institution to decide whether or not to use them. The optional level may become mandatory for a given institution, depending on its specific needs.

[^2]: International Research on Permanent Authentic Records in Electronic Systems. Available at: http://www.interpares.org. Accessed on: 30 mar. 2018.
