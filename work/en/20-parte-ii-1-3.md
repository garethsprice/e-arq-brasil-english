<!-- p.50 -->

## Part II — Specification of requirements for computerised archival records management systems (SIGAD)

Of the requirements presented below, those in the following chapters are considered essential for a SIGAD:

1. Organisation of records

2. Capture

3. Appraisal: retention and disposition

7. Security

8. Preservation

Where the SIGAD supports the creation of documents within the system, those in the following chapters are also considered essential:

5. Creation of documents

6. Routing and workflow

### Functional requirements

### 1 Organisation of records

Records are organised on the basis of a classification scheme or code. This instrument is the central core of any SIGAD. Through it, the hierarchy and the organic relationship of the documents are established, duly demonstrated in the way they are organised into filing units.[^35]

The documents created or received in the course of the activities of the body or entity are accumulated in filing units and organised hierarchically into classes, according to a classification scheme. From here on, class should be understood as a generic term that includes the other levels of the classification scheme, that is, subclass, group and subgroup.

As digital documents are not necessarily grouped physically, they are brought together in logical filing units by means of metadata such as, for example, identifier number, title and code.

Records management activities, such as control of retention and disposition, are carried out on the basis of filing units. Thus, at the time of filing, documents should be placed in a filing unit, which is hierarchically subordinate to the classification scheme. The following diagram illustrates this hierarchical organisation of documents.

<!-- p.51 -->

**Diagram of the organisation of documents**

```mermaid
flowchart TD
  C1["CLASS"] --- S1["SUBCLASS"]
  S1 --- U1["FILING<br/>UNIT"]
  U1 --- I1["DOCUMENTARY ITEM"]
  C2["CLASS"] --- S2["SUBCLASS"]
  S2 --- G2["GROUP"]
  G2 --- U2["FILING<br/>UNIT"]
  U2 --- I2["DOCUMENTARY ITEM"]
  C3["CLASS"] --- S3["SUBCLASS"]
  C4["CLASS"] --- S4["SUBCLASS"]
  S4 --- G4["GROUP"]
  G4 --- SG4["SUBGROUP"]
  SG4 --- U4["FILING<br/>UNIT"]
  U4 --- I4["DOCUMENTARY ITEM"]
```

#### 1.1 Configuring and administering the classification scheme in the SIGAD

The requirements in this section concern the SIGAD functionality that supports configuring the classification scheme in the SIGAD, that is, how to create and maintain a classification scheme in a SIGAD.

{req:1.1.1|O} A SIGAD must include, and be compatible with, the classification scheme of the body or entity, with the following information:[^36]
- class identifier;
- class name;
- class code;
- class subordination;
- indication of permission for use;
- indication of whether the class is active/inactive.
*The classification scheme of the members of SINAR should comply with the legislation and be approved by the archival institution in the specific sphere of competence.*

{req:1.1.2|O} A SIGAD must ensure that classes, subclasses, groups and subgroups can be created at the levels of the classification scheme in accordance with the coding method adopted.

{req:1.1.3|O} A SIGAD must allow authorised users to add new classes whenever necessary.

{req:1.1.4|O} A SIGAD must record the opening date of a new class in the corresponding metadata element.

<!-- p.52 -->

{req:1.1.5|O} A SIGAD must record a change to the name, identifier and code of an existing class in the corresponding metadata element.

{req:1.1.6|O} A SIGAD must allow an entire class, including the subclasses, group, subgroups and documents classified in it, to be relocated to another point in the classification scheme, as well as the splitting or merging of classes. In this case, the relocation must be recorded in the metadata of the classification scheme.

{req:1.1.7|O} A SIGAD must allow only authorised users to make inactive a class in which documents are no longer classified.

{req:1.1.8|O} A SIGAD must allow an authorised user to delete an inactive class.

{req:1.1.9|O} A SIGAD must prevent the destruction of a class that has documents classified in it. This destruction may take place once all the documents classified there have been transferred to permanent custody or destroyed, or once those documents have been reclassified.

{req:1.1.10|O} A SIGAD must allow metadata to be associated with classes, as laid down in the metadata standard, and should restrict the inclusion and alteration of those metadata to authorised users only.

{req:1.1.11|O} A SIGAD must provide at least two mechanisms for assigning identifiers to classes of the classification scheme, allowing for the possibility of using both, separately or together, in the same application:
- assignment of a numeric or alphanumeric code;
- assignment of a term that identifies each class.

{req:1.1.12|AD} It is highly desirable that a SIGAD provide an attribute associated with classes to record the permission to use that class to classify a document. \
*In some classes, documents may not be included. In this case, the documents should be classified only at the subordinate levels.* \
*For example, in the Classification code and Retention and disposition schedule for documents relating to the support activities of the federal Executive Branch:* \
*Documents may not be classified in group 021 (GENERAL ADMINISTRATION:PERSONNEL:RECRUITMENT AND SELECTION). Recruitment and selection documents should be classified in subgroups 021.1 (GENERAL ADMINISTRATION:PERSONNEL: RECRUITMENT AND SELECTION: CANDIDATES FOR PUBLIC OFFICE AND EMPLOYMENT) and 021.2 (GENERAL ADMINISTRATION:PERSONNEL: RECRUITMENT AND SELECTION:SELECTION EXAMINATIONS).*

{req:1.1.13|O} A SIGAD must use the full term to identify a class. \
*The full term means the whole hierarchy relating to that class. For example:* \
*MATERIAL: ACQUISITION: PERMANENT MATERIAL: PURCHASE* \
*MATERIAL: ACQUISITION: CONSUMABLE MATERIAL: PURCHASE*

{req:1.1.14|O} A SIGAD must ensure that the full terms identifying each class are unique within the classification scheme.

{req:1.1.15|F} A SIGAD may provide searching and navigation of the structure of the classification scheme by means of a graphical interface.

{req:1.1.16|AD} It is highly desirable that a SIGAD be able to import and export a classification scheme, in whole or in part. \
See chapter 13 – Interoperability

<!-- p.53 -->

{req:1.1.17|O} A SIGAD must provide functionality for producing reports that support the management of the classification scheme, including the capacity to:
- generate a complete report of the classification scheme;
- generate a partial report of the classification scheme from a given point in the hierarchy;
- generate a report of the documents or dossiers/case files (*processos*) classified in one or more classes of the classification scheme;
- generate a report of documents classified by administrative unit.

{req:1.1.18|AD} It is highly desirable that a SIGAD allow the classification scheme to be queried on any attribute or combination of attributes, and issue a report with the results obtained.

#### 1.2 Configuring the retention and disposition schedule

These requirements concern the creation and maintenance of retention schedules in a SIGAD.

{req:1.2.1|O} A SIGAD must provide functionality for defining and maintaining a retention and disposition schedule, associated with the classification scheme of the body or entity.

{req:1.2.2|O} A SIGAD must maintain a retention and disposition schedule with the following information:
- class identifier;
- retention period in the current phase;
- event that determines the start of the count of the retention period in the current phase;
- retention period in the intermediate phase;
- event that determines the start of the count of the retention period in the intermediate phase;
- final disposition;
- secrecy associated with the class;
- remarks.
*The retention and disposition schedule of the members of SINAR should comply with the legislation and be approved by the archival institution in the specific sphere of competence.*

{req:1.2.3|O} A SIGAD must provide for at least the following disposition situations:
- presentation of the documents for reappraisal at a future date;
- destruction;
- export for transfer;
- export for transfer to permanent custody (permanent retention).

<!-- p.54 -->

{req:1.2.4|O} A SIGAD must provide for the automatic start of the count of the retention periods referred to in the retention and disposition schedule, at least from the following events:
- opening of a dossier/case file;
- filing of a dossier/case file;
- unfiling of a dossier/case file;
- inclusion of a classified document in a dossier/case file, if applicable.
*Specific occurrences described in the retention and disposition schedule such as, for example, “five years from the date the accounts are approved”, when they cannot be detected automatically by the system, should be notified to the SIGAD by an authorised user.*

{req:1.2.5|O} A SIGAD must provide for retention periods to be defined as:
- a whole number of months or
- a whole number of years.

{req:1.2.6|O} A SIGAD must limit the definition and maintenance (alteration, inclusion and deletion) of the retention and disposition schedule to authorised users.

{req:1.2.7|O} A SIGAD must allow an authorised user to change the period or disposition laid down in an item of the retention and disposition schedule, and must ensure that the change takes effect on all the documents or dossiers/case files associated with that item. \
*Changes to the retention and disposition schedule may only be made as the result of a reappraisal process carried out by the appraisal committee of the body or entity because of a change in the administrative, legal or cultural context.* \
*The members of SINAR should also have their schedules approved by the archival institution in the specific sphere of competence.*

{req:1.2.8|AD} It is highly desirable that a SIGAD be able to keep a history of the changes made to the retention and disposition schedule.

{req:1.2.9|AD} It is highly desirable that a SIGAD be able to import and export a retention and disposition schedule in whole or in part. \
See chapter 13 – Interoperability

{req:1.2.10|O} A SIGAD must provide functionality for producing reports that support the management of the retention and disposition schedule, including the capacity to:
- generate a complete report of the retention and disposition schedule;
- generate a partial report of the retention and disposition schedule from a given point in the hierarchy of the classification scheme;
- generate a report of the documents or dossiers/case files to which a given retention period has been assigned.

<!-- p.55 -->

#### 1.3 Classification and metadata of filing units

The requirements in this section concern the formation, classification and reclassification of filing units (dossiers/case files) and the association of metadata.

{req:1.3.1|O} A SIGAD must allow filing units to be classified only in authorised classes. \
See requirement 1.1.12

{req:1.3.2|O} A SIGAD must allow an unlimited number of filing units to be classified within a class.

{req:1.3.3|O} A SIGAD must use the full term of the class to identify a filing unit, as specified in requirement 1.1.13.

{req:1.3.4|O} A SIGAD must allow metadata to be associated with filing units and should restrict the inclusion and alteration of those metadata to authorised users. \
*A metadata element should only be altered to correct an error.*

{req:1.3.5|O} A SIGAD must associate the metadata of filing units as laid down in the metadata standard.

{req:1.3.6|O} A SIGAD must allow a new filing unit to inherit some predefined metadata from the class in which it was classified. \
*Examples of this inheritance are retention periods laid down in the retention and disposition schedule, and access restrictions.*

{req:1.3.7|O} A SIGAD must link inherited metadata so that a change to the metadata element of a class is automatically incorporated into the filing unit that inherited that metadata element.

{req:1.3.8|F} A SIGAD may allow a given metadata element to be altered jointly across a previously selected group of filing units.

{req:1.3.9|O} A SIGAD must allow a filing unit and its volumes and/or documents to be reclassified by an authorised user, and all the documents already placed in them to remain in the filing units and volumes being transferred, maintaining the relationship between documents, volumes and filing units.

{req:1.3.10|AD} When a filing unit or document is reclassified, it is highly desirable that a SIGAD keep a record of its positions prior to reclassification, so as to maintain a history.

{req:1.3.11|AD} When a filing unit or document is reclassified, it is highly desirable that a SIGAD allow the administrator to enter the reasons for the reclassification.

{req:1.3.12|F} A SIGAD may allow users to create cross-references to related filing units.

{req:1.3.13|O} A SIGAD must automatically associate with the dossier/case file the period and disposition laid down for the class in which the document was placed.

<!-- p.56 -->

### 2 Capture

Capture consists of declaring a document to be a record by incorporating it into a SIGAD through the actions of registration, classification, indexing, assignment of metadata, assignment of access restrictions, and filing.[^37]

Filing involves different procedures for digital and non-digital documents. Whereas the former are filed within the SIGAD, non-digital documents follow the traditional form, that is, in folders or equivalents, and are referenced in the SIGAD. If a non-digital document is accompanied by digital attachments stored on removable media (floppy disks, optical or magneto-optical discs, magnetic tapes, etc.), those attachments *should preferably be kept in the SIGAD.*

Digital documents may be captured into a SIGAD in several ways:
- individual capture of a digital document created outside the SIGAD, in a specific application and format (*.doc, .pdf, .rtf*) – the initial registration is done by the user when capturing the document into the SIGAD;
- individual capture of a document created in a *workflow* or in another system integrated with the SIGAD – registration and attachment to the records management system may be automatic, supplemented by the SIGAD user;
- batch capture – inclusion in the system of a group of documents of the same type coming from another SIGAD, from a GED[^tn: *Gerenciamento eletrônico de documentos*: an electronic document management (EDM) system, which manages documents but not as records.] or from a business system. E.g.: daily invoices, dossiers, case files, payrolls, student report cards, financing applications.

#### 2.1 General procedures

{req:2.1.1|O} Capture must ensure that the following functions are carried out:
- register and manage all non-digital documents;
- register and manage all digital or hybrid documents, regardless of the technological context;
- classify all documents according to the classification scheme or code;
- control and validate the entry of metadata.

{req:2.1.2|O} A SIGAD must be able to capture digital documents in the following ways:
- capture of documents created within the SIGAD;
- capture of a digital document created outside the SIGAD;
- capture of a document created in a *workflow* or in other systems integrated with the SIGAD;
- batch capture of documents.

{req:2.1.3|O} A SIGAD must be able to capture and maintain all the digital components of the document. \
*The digital components store information on content and documentary form, and the relationships between them.*

<!-- p.57 -->

{req:2.1.4|O} A SIGAD must allow metadata to be recorded in accordance with the section devoted to them in this requirements model, and must ensure that they remain associated with the document, digital component or class.

{req:2.1.5|O} A SIGAD must provide for the entry of the mandatory metadata laid down in specific legislation in the relevant sphere and field of competence at the time case files are captured.

{req:2.1.6|O} A SIGAD must be able to assign an identifier number to each dossier/case file and document captured, which serves to identify it from the moment of capture until its final disposition in the SIGAD.

{req:2.1.7|O} The format of the identifier number assigned by the SIGAD should be defined when the SIGAD is configured. \
*The identifier may be numeric or alphanumeric, or may include the concatenated identifiers of the higher-level entities in the appropriate branch of the hierarchy.*

{req:2.1.8|O} In a SIGAD, the identifier number assigned by the system must:
- be generated automatically, its manual entry and later alteration being prohibited; or
- be assigned by the user and validated by the SIGAD before being accepted.
*One option would be to generate the identifier number automatically but, in that case, to hide it from the user and allow the user to enter a not necessarily unique sequence as an “identifier”. The user would use this sequence as an identifier, but the SIGAD would treat it as a user-defined searchable metadata element.*

{req:2.1.9|O} A SIGAD must provide for the adoption of the unique numbering of official case files and/or documents in accordance with the specific legislation, in order to guarantee the integrity of the number assigned to the case file and/or document in the originating registry unit.

{req:2.1.10|AD} It is highly desirable that a SIGAD use a thesaurus or controlled vocabulary to support the assignment of the subject/descriptor metadata element. \
*In the case of the federal public administration, the Government Subject List (Lista de Assuntos de Governo) should be used, as directed by the e-Government Interoperability Standards (e-Ping).*

{req:2.1.11|O} A SIGAD must ensure that the metadata associated with a document are entered only by authorised users.

{req:2.1.12|O} A SIGAD must ensure that the metadata associated with a document are altered only by authorised users and duly recorded in audit trails.

{req:2.1.13|AD} It is highly desirable that a SIGAD be able to enter automatically the metadata provided for in the SIGAD for as many documents as possible, as this reduces the SIGAD user's tasks and ensures greater rigour in entering the metadata. \
*For example, in the case of documents with a standardised form (forms, templates for applications, memoranda, etc.), some metadata may be entered automatically, such as identifier number, title, classification, retention period.*

<!-- p.58 -->

{req:2.1.14|O} A SIGAD must ensure that the entry record of the document in the system can be viewed, with all the metadata entered automatically and the others to be assigned by the user. \
*For example, the SIGAD may automatically assign the identifier number, the capture date, the title and the originator, and require the user to fill in the other metadata.*

{req:2.1.15|O} A SIGAD must ensure that other metadata can be entered after capture. \
*For example, date and time of alteration and change of medium.*

{req:2.1.16|O} Whenever a document has more than one version, the SIGAD must allow users to select at least one of the following actions:
- register all the versions of the document as a single record;
- register a single version of the document as a record;
- register each of the versions of the document separately as a record.
*A SIGAD should not treat drafts as versions. Each version should be complete.*

{req:2.1.17|AD} It is highly desirable that a SIGAD assist users with the classification of documents through some or all of the following actions:
- making accessible to the user only the subset of the classification scheme that concerns their activity;
- indicating the user's most recent classifications;
- indicating dossiers that contain related records;
- indicating possible classifications based on the metadata already entered, such as, for example, the title;
- indicating possible classifications based on the content of the document.

{req:2.1.18|AD} It is highly desirable that a SIGAD allow a user to pass documents to another user to complete the capture process, where the capture procedures are distributed among several users.

{req:2.1.19|O} In the case of documents made up of more than one digital component, the SIGAD must:
- treat the document as an indivisible unit, ensuring the relationship between the digital components;
- preserve the integrity of the document, maintaining the relationship between the digital components;
- guarantee the integrity of the document upon its later retrieval, viewing and management;
- manage the disposition of all the digital components that make up the document as an indivisible unit.

<!-- p.59 -->

#### 2.2 Batch capture

{req:2.2.1|O} A SIGAD must provide for the batch capture of documents generated by other systems. This procedure must:
- allow predefined transactions to be imported from batch files;
- automatically register each of the imported documents contained in the batch;
- allow and control the editing of the registration of the imported documents;
- validate the integrity of the metadata.
*Examples of document batches: email messages, correspondence digitised by scanner, documents coming from a department, group or individual, transactions from computer applications or, also, documents coming from a document management system or business system.*

#### 2.3 Capture of email messages

Email is a system used to create, transmit and receive electronic messages and other digital documents over computer networks. The characteristics of email can make it difficult to manage. Thus, a SIGAD must allow management controls that give users the capacity to capture previously selected messages and attachments.

Note: this last procedure requires users to assess the relevance and importance of the items, as well as the possibility that they may not be captured.

{req:2.3.1|O} A SIGAD must capture email messages once those that are to be registered have been selected.

{req:2.3.2|F} A SIGAD may allow users to handle and capture incoming messages from their own email system. The user should be able to handle each message in the inbox as follows:
- view each email message and an indication of its attachments, if any;
- view the contents of the attachments using a viewer for documents in different formats;
- register the email message and its attachments in the SIGAD as a new record;
- link the message and its attachments to a document already in the SIGAD;
- automatically capture metadata on the date and time the message was transmitted and all its addressees.

{req:2.3.3|AD} It is highly desirable that a SIGAD ensure that the name, and not only the address, of the originator of the email is captured. For example, “Luís Santos”, as well as “lsa25@ab.br”.

<!-- p.60 -->

#### 2.4 Capture of non-digital or hybrid documents

The records management programme of a body or entity is one and the same for non-digital, digital and hybrid documents. Thus, the SIGAD must capture all these types of document.

The capture of a non-digital document will be carried out by the SIGAD through the activities of registration, classification and indexing. Filing will be done in the manner appropriate to the medium, format and type of document.

{req:2.4.1|O} The SIGAD must also be able to capture non-digital and/or hybrid documents.

{req:2.4.2|O} The SIGAD must add information on their location to the metadata of non-digital documents. \
*This information will only be accessed by authorised users.*

{req:2.4.3|O} The SIGAD must ensure that the digital part of a hybrid document or case file/dossier is handled in the same way as wholly digital documents or case files/dossiers.

{req:2.4.4|O} The SIGAD must treat a hybrid document or case file/dossier as an indivisible unit, ensuring the relationship between the digital part and the non-digital part.

#### 2.5 File format and structure of the documents to be captured[^38]

Bodies and entities need to capture a wide range of documents with different file formats and structures. The technical requirements for capture vary according to the complexity of the documents. In some environments it is not possible to identify in advance all the possible file formats and structures of the documents, since some are received from external sources.

##### Self-modifying documents

Some documents appear to have their content altered without user intervention. For example, a template for producing correspondence whose date is inserted automatically by the SIGAD and stored as a “field” or “code”. In this case, each time the document is displayed, the date shown is updated. However, the logical document does not change; it is only its display (the conceptual document) that changes, depending on the *software* used to view it.

Other documents may contain code that actually modifies them. This is the case of a spreadsheet with a sophisticated macro that alters it (by means of the application *software* used for viewing) and then saves the spreadsheet automatically.

Self-modifying documents should be avoided. Where this is not possible, they should be stored in formats that disable the self-modifying code, or viewed using *software* that does not trigger the alteration. For example: a spreadsheet containing “macros” should be converted to a stable format, such as *.pdf*, before being captured into the SIGAD.

<!-- p.61 -->

When it is not possible to convert self-modifying documents to a stable format or to view them using *software* that does not trigger the alteration, their capture into the SIGAD should be accompanied by the recording, in the metadata, of information on the self-modifying functions.

{req:2.5.1|O} A SIGAD must have the capacity to capture documents with different file formats and structures.

{req:2.5.2|O} A SIGAD must capture documents that have the following structures:
- simple: text, images, email messages, digital *slides*, sound.
- compound: email messages with attachments, electronic publications.

{req:2.5.3|AD} It is highly desirable that a SIGAD be able to capture, among others, the following documents:
- electronic diaries;
- information from other applications – accounting, payroll, computer-aided design (CAD);
- paper documents digitised by scanner;
- sound documents;
- video clips;
- digital diagrams and maps;
- structured data (EDI);
- databases;
- multimedia documents;
- web pages.
*The list of documents that a SIGAD must support varies from body to body.* \
*When it is not feasible for the SIGAD to capture the digital object, it must be able to carry out the capture by registering the document, so that it can be managed.*

{req:2.5.4|O} A SIGAD must be able to include new file formats as they are adopted by the body or entity.

{req:2.5.5|O} A SIGAD must be able to record in metadata information on *software* dependency when it captures documents in formats other than those provided for by the records management programme of the body or entity.

<!-- p.62 -->

#### 2.6 Structure of management procedures

Records management of digital documents provides for the establishment of three domains in the electronic environment: *individual space*, *group space* and *general space*. The *individual space* corresponds to the domain defined for each staff member; the *group space*, to the domain for each group, team or committee; and the *general space*, to the registry and archives service of the body or entity, and its main characteristic is that, once there, the document can no longer be altered.

The rules established by the records management system define:
- the spaces in which documents can be created, received, altered, captured (registered, classified, indexed and filed or forwarded), stored and destroyed;
- the space in which metadata will be entered;
- the access rights to each space and the way in which documents will be routed inside and outside the body or entity.

Once captured in the general space, documents and their metadata must be kept in their definitive version and protected against deliberate or accidental alteration. The content, context and form of captured documents should be maintained throughout their life cycle in order to preserve their authenticity.

{req:2.6.1|O} Where the SIGAD supports the creation of documents, it must be able to recognise three domains for the control of management procedures: individual space, group space and general space.

{req:2.6.2|O} Where the SIGAD supports the creation of documents, it must be able to put into operation the rules established by the records management system in the three spaces.

{req:2.6.3|O} A SIGAD must prevent the content of a document from being altered by users and administrators, unless the alteration is part of the documentary process. \
See section 7.12 – Altering, deleting and truncating digital records

{req:2.6.4|AD} It is highly desirable that a SIGAD be able to issue a warning if an attempt is made to capture a document so incomplete or inconsistent that its future authenticity would be compromised. \
*For example, a letter without a valid digital signature, or an invoice from an unidentified supplier.*

{req:2.6.5|AD} It is highly desirable that a SIGAD be able to issue a warning if an attempt is made to capture a document whose authenticity cannot be verified in the future.

<!-- p.63 -->

### 3 Appraisal: retention and disposition

The requirements in this chapter concern functionality that serves to support the appraisal and disposition procedures for the documents managed by the SIGAD.

In the context of a SIGAD, the appraisal of documents refers to the application of the retention and disposition schedule. This schedule defines the period for which documents must be kept in a SIGAD and their disposition after that period, that is, transfer to permanent custody or destruction.

To carry out the disposition laid down in the retention and disposition schedule, a document should be exported from the SIGAD. In addition, a SIGAD may export documents to another system for other reasons, such as routing and migration.

This chapter sets out requirements for the application of the retention and disposition schedule in the SIGAD and for the export and destruction of documents from a SIGAD.

#### 3.1 Application of the retention and disposition schedule

These requirements concern the application of the retention and disposition schedule, that is, the procedures for controlling and checking the periods and disposition laid down, which should be carried out before the disposition actions proper are taken.

{req:3.1.1|O} A SIGAD must provide features integrated with the retention and disposition schedule to implement disposition actions.

{req:3.1.2|O} For each dossier/case file, a SIGAD must automatically track the retention periods set for the class to which it belongs.

{req:3.1.3|O} A SIGAD must provide functionality to inform the authorised user about the documents or dossiers/case files that have reached, or are about to reach, the retention period laid down.

{req:3.1.4|O} A SIGAD must provide functionality to manage the disposition process, which must be started by an authorised user and carry out the following steps:
- automatically identify the documents or dossiers/case files that have reached the retention periods laid down;
- inform the authorised user about all the documents or dossiers/case files identified in the previous step;
- allow the period or disposition laid down for those documents or dossiers/case files to be changed, if necessary;
- carry out the disposition action when confirmed by the authorised user.

{req:3.1.5|O} A SIGAD must always ask for confirmation before carrying out disposition actions.

{req:3.1.6|AD} It is highly desirable that a SIGAD provide, in certain cases, a warning mechanism before a disposition action begins. \
*For example, issuing a warning to the administrator if a record is subject to an access restriction.*

{req:3.1.7|O} A SIGAD must restrict disposition functions to authorised users.

{req:3.1.8|O} When an administrator transfers documents or dossiers/case files from one class to another as a result of a reclassification, the SIGAD must automatically adopt the retention and disposition in force for the new class.

<!-- p.64 -->

#### 3.2 Export of documents

It is highly desirable that a SIGAD have the capacity to export documents to support the transfer of documents and their transfer to permanent custody, or else to carry out a migration or send a copy to another location or system.

In some cases the documents will be removed from the SIGAD after export; in others, they will be kept. In all cases, it is absolutely necessary that the actions be carried out in a controlled manner, recording them in the metadata and the audit trail and checking the related documents.

{req:3.2.1|O} A SIGAD must be able to export digital documents and dossiers/case files and their metadata to another system inside or outside the body or entity.

{req:3.2.2|O} When a SIGAD exports the documents and dossiers/case files of a class to carry out a transfer or a transfer to permanent custody, it must be able to export all the documents and dossiers/case files of the class included in the disposition action, with their associated volumes, documents and metadata.

{req:3.2.3|O} A SIGAD must be able to export a document and dossier/case file, or a group of documents and dossiers/case files, in a sequence of operations, so that:
- the content, context and structure of the documents are not degraded;
- all the components of a digital document are exported as a unit. For example, an email message and its attachments;
- all the metadata of the document are linked to it so that the links can be maintained in the new system;
- all the links between documents, volumes and dossiers/case files are maintained.

{req:3.2.4|AD} It is highly desirable that a SIGAD be able to export dossiers/case files:
- in their native format (or in the format to which they have been migrated);
- in accordance with the formats defined in interoperability standards;
- in accordance with the format defined by the archival institution that will receive the documentation, in the case of transfer or transfer to permanent custody.

{req:3.2.5|AD} It is highly desirable that a SIGAD be able to export metadata in the formats laid down in government interoperability standards.

{req:3.2.6|O} A SIGAD must be able to export all the types of document that it is able to capture.

{req:3.2.7|O} A SIGAD must produce a detailed report on any failure that occurs during an export. The report must identify the documents and dossiers/case files that caused processing errors or whose export was not successful.

{req:3.2.8|O} A SIGAD must keep all the digital documents and dossiers/case files that have been exported, at least until they have been successfully imported into the receiving system.

{req:3.2.9|O} A SIGAD must keep metadata relating to documents and dossiers/case files that have been exported. \
*The administrator should specify the subset of metadata to be kept.*

<!-- p.65 -->

{req:3.2.10|O} A SIGAD must generate a list describing the digital documents and dossiers/case files that are being exported. \
*This requirement applies mainly where export is for transfer, or transfer to permanent custody, to a public archival institution. In that case, the list should be produced in the documentary form established by the receiving archival institution.*

{req:3.2.11|AD} It is highly desirable that a SIGAD allow the inclusion of the metadata needed for the management of the permanent archives in the documents and dossiers/case files that will be exported for transfer to permanent custody.

{req:3.2.12|F} A SIGAD may allow the digital documents and dossiers/case files to be exported to be sorted according to metadata elements selected by the user.

{req:3.2.13|AD} When hybrid documents and dossiers/case files are exported, it is highly desirable that a SIGAD require the authorised user to confirm that the non-digital part of the same documents and dossiers/case files has undergone the appropriate disposition procedure before confirming the export of the digital part.

#### 3.3 Destruction

The destruction of records should be carried out as laid down in the retention and disposition schedule, after the documents have been appraised and in accordance with the legislation in force.[^39]

As with export, the actions for destroying records in a SIGAD must be carried out in a controlled manner, recording them in the metadata and audit trail and checking the related documents.

These requirements concern functionality that supports the person responsible for carrying out the destruction of documents.

{req:3.3.1|O} A SIGAD must restrict the function of destroying documents or dossiers/case files to authorised users only.

{req:3.3.2|O} A SIGAD must ask an authorised user for confirmation of the destruction before any action is taken on the document and dossier/case file, and must cancel the destruction process if confirmation is not given.

{req:3.3.3|O} A SIGAD must always prevent the destruction of a digital filing unit or of any part of its content, except where this is in accordance with the retention and disposition schedule. \
*The destruction will be duly recorded in an audit trail.*

<!-- p.66 -->

{req:3.3.4|O} A SIGAD must warn the authorised user when a document or dossier/case file that is being destroyed is linked to another; the systems must also suspend the process until one of the measures below is taken: \
confirmation by the authorised user to proceed with or cancel the process; \
production of a report specifying the documents or dossiers/case files involved and all the links to other documents or dossiers/case files.

{req:3.3.5|AD} It is highly desirable that a SIGAD allow documents or dossiers/case files to be destroyed irreversibly, so that they cannot be restored through normal use of the SIGAD, nor through operating system utility routines, nor through special data recovery applications.

{req:3.3.6|O} When a document has several references stored in the system, a SIGAD must ensure that all these references are checked before the digital file is destroyed. \
*This requirement should be taken into account when a SIGAD links a digital document to more than one dossier or case file without physically duplicating the digital file.* \
*For example, a list of students admitted in a doctoral admissions competition at a given university will be associated with the dossier “Concurso doutorado 2005” and with the dossiers of each admitted student.* \
*When a digital document is associated with more than one dossier, the SIGAD should create a record for each reference to that document. Each record will be linked to the same digital file.*

{req:3.3.7|O} A SIGAD must produce a report detailing any failure that occurs during a destruction. The report must identify the documents whose destruction was not successful.

{req:3.3.8|AD} When destroying hybrid documents or dossiers/case files, it is highly desirable that a SIGAD require the authorised user to confirm that the non-digital part of those documents or dossiers/case files is also destroyed before confirming the destruction of the digital part.

{req:3.3.9|O} A SIGAD must generate a report of the documents and dossiers/case files that will be destroyed. \
*This list should follow the format of the* Destruction list *as established in the regulations in force.*

{req:3.3.10|O} A SIGAD must keep metadata relating to destroyed documents and dossiers/case files. \
*The administrator should specify the subset of metadata to be kept.*

<!-- p.67 -->

#### 3.4 Appraisal and disposition of non-digital and hybrid records

Non-digital and hybrid records managed by the SIGAD should have their appraisal and disposition procedures controlled by the SIGAD, in the same way as digital documents.

{req:3.4.1|O} A SIGAD must apply the same retention and disposition schedule to non-digital, digital or hybrid documents.

{req:3.4.2|O} A SIGAD must track the retention periods of non-digital documents and should initiate the procedures for the destruction or transfer of those documents, taking their specific characteristics into account.

{req:3.4.3|O} A SIGAD must alert the administrator to the existence and location of a non-digital part associated with a hybrid document that is due to be exported, transferred or destroyed.

{req:3.4.4|AD} It is highly desirable that a SIGAD export metadata of non-digital documents and dossiers/case files.

[^35]: A filing unit is the document considered for the purposes of classification, arrangement, storage and notation. A filing unit may be a dossier or case file in which documents are brought together under the same classification code, such as, for example, the timesheets for a given year, activity reports for a specific period, or minutes of meetings.

[^36]: The *obligation* field uses the following classification: O – mandatory; AD – highly desirable; F – optional.

[^37]: Capture should follow the registry procedures laid down in the specific legislation within the field and sphere of action of the body or entity.

[^38]: The structure of documents refers to one or more files that make up the document, as illustrated in requirement 2.5.2.

[^39]: Law n. 8.159, of 8 January 1991, and CONARQ resolutions n. 5, 7 and 20, as well as the specific legislation of the municipal and state spheres and of the branches of the Union.
