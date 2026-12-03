<!-- p.79 -->

## 7 Security

This chapter contains a set of requirements for security services: backups, access control (based both on user roles and on user groups), secrecy classes, system audit trails, encryption for secrecy, authentication of documents by digital signature or other means, digital timestamp, and digital watermarks.

The requirements for identification, user authentication and audit trails should form part of any SIGAD. Specific security policies may define the degree of rigour, greater or lesser, with which the other requirements are treated.

With regard to access control, this specification covers three types of requirements:
- for access control based on user roles;
- for access control by groups;
- for classification by secrecy classification level.

The three types of access control may be combined, and the access control administration requirements should be adapted to each of the types mentioned above or to a combination of them, in accordance with the legislation in force.

As for the use of encryption technology, both for secrecy and for authentication, the rigour of the requirements is subject to the legislation in force and to the specific security policy. Encryption is often used as a mechanism supporting access control, to reinforce the secrecy of information. The digital signature and digital certification requirements are necessary for those <!-- p.80 -->organisations in which documents are digitally signed or for electronic verification of authenticity.

These requirements do not exhaust the subject of information security, since comprehensive security is systemic and covers not only technology but also people, processes and legislation.

### 7.1 Backups

The purpose of backups is to prevent the loss of information and to ensure the availability of the system. *Backup* procedures should be carried out regularly, and at least one copy should be stored, preferably *off-site*.

Several types of information needed for a SIGAD to function can be distinguished. This information comprises the digital documents, metadata and control information associated with the *software* layers related to the SIGAD (operating system, database management system, application *software*). All this information should be included in the backup procedures.

The backup requirements are not necessarily SIGAD functionality. In most cases the procedures are carried out independently of the computerised system, by the IT infrastructure area. It should also be noted that requirements 7.1.2, 7.1.3, 7.1.4 and 7.1.9 are considered *non*-functional.

{req:7.1.1|O} A SIGAD must allow *backup* mechanisms, under the control of its administrator, to create copies of all the information it contains (records, metadata and system parameters).

{req:7.1.2|O} The SIGAD administrator must keep control of the backups, providing for restoration tests.

{req:7.1.3|AD} It is highly desirable that removable media have copies on equivalent media and *off-site* storage.

{req:7.1.4|AD} It is highly desirable that hard disks have *backups* stored in at least two different, physically distant locations.

{req:7.1.5|AD} It is highly desirable that a SIGAD be able to schedule *backups* automatically, at intervals set by the administrator. It should allow incremental or full copies.

{req:7.1.6|AD} It is highly desirable that a SIGAD have mechanisms that ensure the integrity of the backups, as well as the identification of the person responsible for the procedure.

{req:7.1.7|O} A SIGAD must include functions to restore the records and metadata to a known state, using a combination of restored copies and audit routines.

{req:7.1.8|AD} It is highly desirable that critical configuration and control data of the operating system and of the database management system be specially protected. Special *backup* mechanisms should be provided for critical data.

{req:7.1.9|AD} It is highly desirable that the audit trails be copied frequently, with provision for copies to be stored in at least one *off-site* location.

<!-- p.81 -->

### 7.2 Access control

This section deals with the requirements for identification and authentication of users, access control based on user groups and on user roles, as well as the requirements common to any type of access control.

Note that access control may be a SIGAD functionality, or an external access control application that interoperates with the SIGAD may be used. Thus this set of requirements as a whole is optional, and the adoption and obligation indicated in this section should be followed when, and only when, access control is carried out by the SIGAD.

#### Identification and authentication of users

The requirements below deal with mapping the identity of the legitimate user and the permissions granted to that user, immediately after authentication.

Users access data, metadata and functions through the program interface. The association between the user's identity and access authorisations is made during the user identification and authentication phase, through the program interface, on the basis of the authentication credentials.

{req:7.2.1|O} To implement access control, a SIGAD must keep at least the following user attributes, in accordance with the security policy:
- user identifier;
- access authorisations;
- authentication credentials.
*Password, badge, cryptographic key, USB* token, smartcard *and biometrics (fingerprint, retina etc.) are examples of authentication credentials.*

{req:7.2.2|O} A SIGAD must require the user to be duly identified and authenticated before starting any operation in the SIGAD.

{req:7.2.3|O} A SIGAD must ensure that the values of the security and access control attributes associated with the user lie within sets of valid values.

{req:7.2.4|AD} It is highly desirable that the authentication credentials be changed by the owning user, or by the administrator with the owner's consent and in accordance with the security policy.

<!-- p.82 -->

#### General aspects of access control

The requirements in this section apply to any organisation in carrying out its functions and activities, regardless of the access control model adopted, in accordance with the security policy.

{req:7.2.5|O} A SIGAD must allow access to system functions only to authorised users and under strict control of the system administration, in order to protect the authenticity of the digital records.

{req:7.2.6|AD} If the user requests access to, or searches for, a specific record, volume or dossier/case file (*processo*) to which they have no access right, it is highly desirable that a SIGAD give one of the following responses (established during configuration):
- show the title and metadata of the document;
- show the existence of the dossier/case file or document, but not its title or any other metadata;
- not show any information about the document, nor indicate its existence.
*These options are presented in increasing order of security. The requirement of the third option (that is, the strictest) implies that a SIGAD must exclude these documents from any list of search results. This procedure is normally appropriate for documents that require a high degree of security and secrecy.* \
*The SIGAD should be able to record and report improper access attempts.* \
*This requirement applies both to searches in metadata and to searches in the document itself (free text).*

{req:7.2.7|O} Only authorised administrators must be able to create, change, remove or revoke permissions associated with user roles, user groups or individual users.

{req:7.2.8|AD} It is highly desirable that a SIGAD apply changes to, or revocations of, the security attributes of users and of digital documents immediately.

{req:7.2.9|AD} It is highly desirable that a SIGAD offer productivity tools to the administrator, such as carrying out operations on batches or groups of users and batches of digital documents, task scheduling, trail analysis and alarm generation.

{req:7.2.10|AD} When a SIGAD controls access by user groups, user roles and individual users, it is highly desirable that it follow a hierarchy of permissions pre-established in the security policy.

<!-- p.83 -->

#### Access control by user groups

Groups are sets of users (possibly with different roles) brought together to carry out some common activity for a fixed period.

These requirements apply only to organisations in which there is access control by user groups.

{req:7.2.11|O} A SIGAD must apply the access control policy for documents by user groups, taking into account:
- the identity of the user and the user's membership of groups;
- the security attributes associated with the digital record, the classes and/or the dossiers/case files.

{req:7.2.12|O} Access to documents, to dossiers/case files or to classes must be granted if the permission required for the operation is associated with at least one of the groups to which the user belongs.

{req:7.2.13|O} A SIGAD must allow a user to belong to more than one group.

{req:7.2.14|F} A SIGAD may allow some users to stipulate that other users, roles or user groups may have access to the documents under their responsibility. This permission should be assigned by the administrator, in accordance with the security policy of the body or entity.

<!-- p.84 -->

#### Access control by user roles

Roles are functions or posts with well-defined responsibilities and authority. Operations correspond to tasks carried out on documents, dossiers/case files and classes. User assignments are the associations between users and roles. A user may be associated with one or more roles and vice versa. Permissions are approved authorisations to carry out operations on records.

These requirements apply only to bodies and entities in which there is access control by user roles.

{req:7.2.15|O} A SIGAD must use the following user attributes when implementing the policy of access control to digital documents by user roles:
- user identification;
- roles associated with the user.

{req:7.2.16|O} A SIGAD must use the following attributes of digital documents when implementing the access control policy by roles:
- identification of the digital document;
- operations permitted to the various user roles on the classes or filing units to which the document belongs.

{req:7.2.17|O} Access to documents, dossiers/case files or classes must be granted only if the permission required for the operation is present in at least one of the roles associated with the user.

{req:7.2.18|O} A SIGAD must prevent a user from taking on roles with conflicting rights.

{req:7.2.19|F} A SIGAD may allow the creation of role hierarchies and the concept of inheritance of permissions between them.

<!-- p.85 -->

### 7.3 Classification of information by secrecy classification level and access restriction on sensitive information

Documents created by public administration bodies are subject to the secrecy classification levels and other characterisations of access restriction defined in the legislation in force.

The requirements described in this section concern records with a secrecy classification or other legal access restrictions. Information with a legal access restriction may be related to sensitive personal data,[^45] to preparatory documents whose availability could compromise the progress of an activity, or else to commercial, banking, industrial or telephone secrecy, judicial secrecy etc., which are covered by specific legislation. The requirements are flexible, to serve both private organisations and public bodies.

{req:7.3.1|O} A SIGAD must implement the secrecy classification and other characterisations of access restriction of documents, dossiers/case files and classes of the classification scheme, and of all user operations on the documents.

{req:7.3.2|O} A SIGAD must implement the identification of legal access restrictions based on the following security attributes:
- type of legal access restriction;
- user's security clearance.
*The types of legal restriction may be preparatory documents, personal data, commercial, banking, industrial or telephone secrecy, judicial secrecy etc.*

{req:7.3.3|O} A SIGAD must handle the secrecy classification based on the following security attributes:
- secrecy classification level of the document;
- user's security clearance;
- identification of the classifying authority.
*The secrecy classification level must be associated with the security clearance.* \
*This also includes documents received with a secrecy classification.*

{req:7.3.4|AD} It is highly desirable that a SIGAD formalise the decision to classify information at any secrecy classification level, in accordance with the legislation in force. \
*By way of example, the federal Executive Branch uses the* Termo de Classificação de Informação *[Information Classification Statement] – TCI, as established in Decree n. 7.724, of 16 May 2012, which records the following information:*
- *document indexing code;*
- *secrecy classification level;*
- *category into which the information falls;*
- *type of document;*
- *date of creation of the document;*
- *indication of the legal provision on which the classification is based;*
- *reasons for the classification;*
- *indication of the secrecy period, counted in years, months or days, or of the event that defines its end;*
- *date of classification;*
- *identification of the authority that classified the information.*

<!-- p.86 -->

{req:7.3.5|O} A SIGAD must refuse users access to documents whose secrecy classification level is higher than their security clearance.

{req:7.3.6|O} A SIGAD must ensure that documents without an assigned secrecy classification level or identification of other access restrictions, coming from sources external to the SIGAD, are subject to the access control and secrecy policies.

{req:7.3.7|O} A SIGAD must be able to keep the original access restriction marking when importing documents from sources external to the SIGAD.

{req:7.3.8|AD} It is highly desirable that a SIGAD ensure that there is no ambiguity in the association between the secrecy classification level markings and other security attributes (permissions) of the imported document.

{req:7.3.9|O} A SIGAD must allow one of the items below to be selected during configuration:
- secrecy classification levels and access restrictions to be assigned to classes and dossiers/case files;
- classes and dossiers/case files without a secrecy classification level or other access restrictions.

{req:7.3.10|O} In the event of an error or reappraisal, the authorised administrator must be able to change the secrecy classification level or other access restriction of all the records of a dossier/case file or of a class in a single operation. \
*Information on declassification, reclassification, reduction of the secrecy period or change of access restriction should be recorded in accordance with the legislation in force.*

{req:7.3.11|O} A SIGAD must ensure that the secrecy classification level or other access restriction of an imported document is associated with an authorised user with the appropriate security clearance to receive the document.

{req:7.3.12|O} A SIGAD must allow only authorised administrators to be able to carry out the following actions:
- remove or revoke the security attributes of documents;
- create, change, remove or revoke the security clearances of users.

{req:7.3.13|O} A SIGAD must allow only the authorised user, upon confirmation, to declassify a document, reduce its secrecy classification level or change its access restriction. \
*Information on declassification, reclassification, reduction of the secrecy period or change of access restriction should be recorded in accordance with the legislation in force.*

{req:7.3.14|AD} It is highly desirable that a SIGAD allow classified documents to be stored on physical or logical media separate from those of unclassified documents.

{req:7.3.15|O} A SIGAD must prevent a document with a secrecy classification from being destroyed. \
*Documents with a secrecy classification must become unclassified* (ostensivos)[^tn: In Brazilian law, information that is not classified at any secrecy level is called *ostensiva*, that is, open to public access.] *before receiving their scheduled disposition.*

{req:7.3.16|O} A SIGAD must implement metadata at the levels of dossier, document or redacted copy of a document, in order to control access to information with access restrictions.

<!-- p.87 -->

### 7.4 Audit trails

The audit trail consists of a history of all interventions, or attempted interventions, made on the document and on the SIGAD itself. In this sense it is also metadata about the digital records, and provides information about their authenticity.

{req:7.4.1|O} A SIGAD must be able to record in the audit trail information about the following actions:
- date and time of capture of all documents;
- person responsible for the capture;
- reclassification, declassification or reduction of the secrecy classification level of a document or dossier/case file, with the initial and final classification;
- any change to the retention and disposition schedule;
- any action to reappraise documents;
- any change to the metadata associated with classes, dossiers/case files or documents;
- date and time of creation, addition and destruction of metadata;
- export and import actions involving the documents;
- user, date and time of access or attempted access to documents and to the SIGAD;
- denied attempts to access any document;
- actions to destroy any document and its metadata;
- attempts to export (including for *backup*) and import (including *restore*);
- changes made to access permissions affecting a dossier/case file, document or user;
- violations of access control mechanisms;
- all administrative actions on security attributes (roles, groups, permissions etc.);
- all administrative actions on user data (registration, activation, blocking, updating of data and permissions, password change etc.);
- all events of administration and maintenance of the audit trails (alarms, copies, parameter configuration etc.).

{req:7.4.2|O} A SIGAD must record, for each audited event, information on the identity of the user, provided that this identification complies with the organisation's privacy policy and the legislation in force.

{req:7.4.3|O} A SIGAD must allow the audit trails to be read only by authorised users.

{req:7.4.4|O} A SIGAD must ensure that the audit trail information is available for inspection, so that a specific occurrence can be identified and all the corresponding information is clear and understandable.

{req:7.4.5|AD} It is highly desirable that a SIGAD have mechanisms for searching the audit trail events. \
*To make the report easier to view, the results may be presented in sorted order, but this sorting must not alter the data included in the trail.*

{req:7.4.6|O} A SIGAD must be able to prevent any modification of the audit trail.

<!-- p.88 -->

{req:7.4.7|O} Only authorised administrators must be able to export the audit trails without affecting the stored trail, or to transfer the audit trails from one storage medium to another. \
*The audit trail must not be deleted before the date indicated in the retention schedule. However, transfer implies copying the trail to another storage space, with the subsequent release of the original space. Export is copying without releasing the space.*

{req:7.4.8|AD} It is highly desirable that a SIGAD be able to generate an alarm for the appropriate administrators if the size of the audit trail exceeds a pre-established limit. \
*This alarm should be used to indicate that the space reserved for the audit trail is close to being exhausted.*

{req:7.4.9|AD} When the audit trail storage space reaches the pre-established limit, it is highly desirable that a SIGAD allow only auditable operations originated by administrators. \
*All other operations will be blocked until released by the administrator.*

{req:7.4.10|AD} It is highly desirable that a SIGAD be able to apply a set of rules in monitoring audited events and, based on them, indicate a possible security violation.

{req:7.4.11|AD} It is highly desirable that a SIGAD ensure at least the following rules for monitoring audited events:
- accumulation of a predetermined number of consecutive failed *login* attempts (unsuccessful authentication), as specified by the security policy;
- occurrence of several simultaneous *logins* by the same user at different locations (computers);
- user *login* outside authorised hours, after *logoff* in the normal period.

{req:7.4.12|O} A SIGAD must provide reports on the actions affecting classes, filing units and documents, in chronological order and organised by:
- record, filing unit or class;
- user;
- type of action or operation.

{req:7.4.13|F} A SIGAD may provide reports on actions affecting documents and dossiers/case files organised by workstation (where technically appropriate), network address or other access interface. \
*Some systems may offer several interfaces for access to documents. For example, an external* web *interface, an intranet interface and a* desktop *interface. It may be useful to record the access interface used.*

{req:7.4.14|O} Only authorised administrators must be able to configure the set of auditable events and their attributes.

{req:7.4.15|O} A SIGAD must be able to file the audit trail periodically as a record.

<!-- p.89 -->

### 7.5 Digital signature

The digital document may be signed by means of a public-key-based digital signature or a registered signature by means of user identification and password.

A digital signature is commonly used as an element of authentication. Authentication is a declaration of authenticity through the addition of elements or statements. In the case of digital documents, these elements or statements may be, for example: a public-key-based digital signature, a digital time seal and a digital watermark.

A public-key-based digital signature is a sequence of *bits* that uses specific algorithms, cryptographic keys and digital certificates to authenticate the identity of the signer and confirm the integrity of a document. Digital certification is a technique, based on a public key infrastructure, for guaranteeing the validity of digital signatures.

The use of digital signatures and digital certification in the public administration was standardised and regulated with the creation of the Brazilian Public Key Infrastructure (ICP-Brasil).

The requirements apply only when there is a need to use digital signatures to ensure authentication, accountability and non-repudiation (or irrefutability). Thus this set of requirements as a whole is optional, and the obligation indicated in this section should be followed when, and only when, a SIGAD makes use of digital signatures.

{req:7.5.1|AD} It is highly desirable that a SIGAD be able to provide means of verifying the origin and integrity of digitally signed documents.

{req:7.5.2|O} Only authorised administrators must be able to add, remove or update the digital certificates of computers or of users in the SIGAD.

{req:7.5.3|O} A SIGAD must be able to verify the validity of the digital signature at the moment the document is captured.

{req:7.5.4|O} A SIGAD, in the process of verifying the digital signature, must be able to record the following as metadata:
- validity of the verified signature;
- record of the verification of the signature;
- date and time when the verification took place.

{req:7.5.5|AD} It is highly desirable that a SIGAD be able to store, together with the digital component and in accordance with the e-ARQ Brasil metadata, the following certification information:
- digital signature;
- digital certificate (certification chain) used in verifying the signature.

{req:7.5.6|AD} It is highly desirable that a SIGAD be able to receive technological updates to the cryptographic platform for digital signatures.

<!-- p.90 -->

### 7.6 Digital timestamp

A digital timestamp is a digital component linked to a digital document, issued by a Time Stamp Authority (ACT), which serves as evidence that a piece of digital information existed at a given date and time in the past. It is a diplomatic element of authentication. In the archival context, it may record the date and time at which an event occurred, such as the creation, receipt, reading, modification or destruction of a document.

The digital timestamp, calculated from the *hash* of the document, is the record of the date and time at which the digital timestamp request (*Time Stamp Request* – TSQ) with the document's *hash* reached the Time Stamp Authority, and does not necessarily refer to the date and time of creation of the document.

The use of digital timestamps in the public administration was standardised and regulated with the creation of the Brazilian Public Key Infrastructure (ICP-Brasil).[^46] The use of timestamps within ICP-Brasil is optional. Digitally signed documents are valid with or without a digital timestamp. However, its use is recommended when records are created.

The requirements apply when there is a need to use a digital timestamp to ensure authentication, accountability and non-repudiation (or irrefutability) in relation to a given point in time. Thus this set of requirements as a whole is optional, and the obligation indicated in this section should be followed when, and only when, a SIGAD makes use of digital timestamps.

{req:7.6.1|O} A SIGAD must have access to reliable clocks and timestamper for its own use.

{req:7.6.2|O} A SIGAD must be able to verify the validity of the digital timestamp at the moment the document is captured.

{req:7.6.3|O} A SIGAD, in the process of verifying the digital timestamp, must be able to record the following in the document's metadata:
- validity of the digital timestamp;
- record of the verification of the digital timestamp;
- date and time when the verification took place.

<!-- p.91 -->

### 7.7 Digital watermarks

Watermarks serve to mark a digital image with information about its provenance and characteristics, and are used to protect intellectual property. It is a diplomatic element of authentication. Watermarks overlay a complex pattern, visible or invisible, on the *bit* map of an image, which can only be removed by using an algorithm or a protected key. Similar technologies can be applied to digitised sound and moving images.

The SIGAD may maintain, retrieve and assimilate new watermark technologies.

These requirements apply only to organisations in which digital watermarks are used. Thus this set of requirements as a whole is optional, and the adoption and obligation indicated in this section should be followed when, and only when, a SIGAD supports the use of digital watermarks.

{req:7.7.1|O} A SIGAD must be able to retrieve information contained in digital watermarks.

{req:7.7.2|O} A SIGAD must be able to store digital records that contain digital watermarks.

{req:7.7.3|AD} It is highly desirable that a SIGAD have an architecture able to receive technological updates to the platform for generating and detecting digital watermarks.

### 7.8 Registered signature by means of user identification and password

The document may also be signed by recording the identification of the author in metadata. This recording should be carried out automatically by the SIGAD and requires validation of the user's password at the moment of signing. The author may be identified by recording in a metadata element their name, their id in the SIGAD or another form of identification recognised by the SIGAD.

These requirements apply only to organisations that allow documents to be authenticated by means of a registered signature through user identification and password. Thus this set of requirements as a whole is optional, and the adoption and obligation indicated in this section should be followed when, and only when, a SIGAD makes use of this form of authentication.

{req:7.8.1|O} A SIGAD must be able to guarantee the authorship of a document that has been authenticated by means of the identification of the author after password confirmation, for documents created and kept within the SIGAD.

{req:7.8.2|O} A SIGAD must record the identification of the author as an authentication metadata element of the document after verifying the user's password.

{req:7.8.3|AD} It is highly desirable that a SIGAD make use of a *checksum* to support verification of the integrity of the document that was authenticated after password confirmation.

<!-- p.92 -->

### 7.9 Encryption

Encryption is a method of encoding documents according to a secret code (key), so that they cannot be presented in legible or intelligible form by an application and only authorised users are able to restore their original form.

This section deals with security services based on encryption. These requirements apply only to organisations in which there is a high need to guarantee secrecy. Thus this set of requirements as a whole is optional, and the adoption and obligation indicated in this section should be followed when, and only when, a SIGAD makes use of encryption.

It is important to stress that, when encryption is used on documents with long retention periods, administrative measures should be taken to ensure that secrecy and access are maintained. These documents should not be stored in encrypted form. Some factors that put encryption at risk in the long term are compromise or obsolescence of the key, unavailability of the key holder, and technological developments.

It is important to recall once again that the International Council on Archives defines the long term for digital documents as a period of more than five years from the date of creation.[^47]

{req:7.9.1|O} A SIGAD must use encryption in the storage, transmission and presentation of digital records when implementing the secrecy policy.

{req:7.9.2|O} A SIGAD must restrict access to encrypted documents to those users who hold the decipherment key.

{req:7.9.3|O} A SIGAD must record the following metadata about an encrypted document:
- indication of whether or not it is encrypted;
- algorithms used in the encipherment;
- identification of the sender;
- identification of the addressee.

{req:7.9.4|AD} It is highly desirable that a SIGAD be able to ensure the capture of encrypted documents directly from a *software* application that has encipherment functionality.

{req:7.9.5|O} Only authorised users must be able to carry out the following operations:
- add, remove or change parameters of the cryptographic algorithms installed in the SIGAD;
- add, remove or replace cryptographic keys of SIGAD programs or users;
- encrypt documents and change their encryption;
- remove the encryption from a document.
*The encipherment may be removed when keeping it would make the document unavailable. For example, if the encipherment/decipherment key is embedded in tamper-proof* hardware *whose useful life is about to run out, or if the document is declassified.*

<!-- p.93 -->

{req:7.9.6|O} If the encipherment of a document is removed, the following additional metadata must be recorded in the audit trail:
- date and time of the removal of the encipherment;
- identification of the person who carried out the operation;
- reason for removing the encipherment.

{req:7.9.7|AD} It is highly desirable that a SIGAD have an architecture able to receive technological updates to the cryptographic platform.

### 7.10 Tracking of change of medium or location

During their life cycle, digital records and their metadata may be moved from one medium (or location) to another as their use decreases and/or changes. This change may be internal, involving, for example, moving from on-line storage to off-line storage, or external, involving moving to another institution. A tracking facility is needed in order to record the change of location, to facilitate access and to meet regulatory requirements.

{req:7.10.1|AD} It is highly desirable that a SIGAD be able to keep, for each document or dossier/case file, the history of the changes of media undergone by that document or dossier/case file.

{req:7.10.2|O} A SIGAD must provide a tracking facility to monitor and record information about the current location and the movement of digital and non-digital dossiers/case files.

{req:7.10.3|O} The function for tracking change of medium or location must record metadata that include:
- identifier of the document assigned by the SIGAD;
- current location and previous locations (defined by the user);
- date and time of sending/movement;
- date and time of receipt at the new location;
- addressee;
- user responsible for the change of medium or location (whenever appropriate);
- method of the change of medium or location.

<!-- p.94 -->

### 7.11 Self-protection

In a digital environment, self-protection consists of the capacity of the computerised system to verify the integrity of programs and control data as an initial protective measure. Self-protection techniques increase confidence in the correct functioning of computer programs.

This section deals with the requirements relating to the capacity of the SIGAD to protect itself against errors, failures or attacks on the system itself.

In addition to the self-protection requirements, the SIGAD should interact with other protection systems, such as antivirus, *anti-spyware* and *firewall*.

{req:7.11.1|AD} It is highly desirable that a SIGAD check for viruses or malware before capture is completed.

{req:7.11.2|AD} It is highly desirable that a SIGAD have devices and procedures that reduce the possibility of errors, failures and discontinuities in its operation capable of causing damage to or loss of digital records.

{req:7.11.3|O} After a failure or discontinuity of the SIGAD, when automatic recovery is not possible, a SIGAD must be able to enter maintenance mode, in which the possibility of restoring the SIGAD to a secure state is offered. \
*In restoring to the secure state, a SIGAD should be able to guarantee the recovery of losses that have occurred, including the documents of the most recent transactions.*

{req:7.11.4|AD} It is highly desirable that a SIGAD ensure that security data, when replicated, are consistent. \
*Access control permissions, cryptographic keys and cryptographic algorithm parameters are examples of security data.*

{req:7.11.5|O} A SIGAD must preserve a secure operating state, completely interrupting interaction with ordinary users, when one of the following errors occurs:
- communication failure between client and server;
- loss of integrity of the access control information;
- lack of space for recording in the audit trails.

{req:7.11.6|AD} When it is not possible to write to the audit trail, it is highly desirable that a SIGAD prevent any operation by any user and switch to maintenance mode.

{req:7.11.7|F} A SIGAD may assign to each digital component of the document, at the moment of capture, an integrity maintenance code based on strong cryptography.

<!-- p.95 -->

### 7.12 Altering, deleting and redacting digital records

Complete records must not, as a rule, be altered or destroyed, except at the end of their life cycle in a SIGAD. However, administrators may need to delete records to correct user errors (e.g. declaring records in the wrong dossier/case file) or to comply with legal requirements under data protection legislation. The action of destroying may have one of the following meanings:
- permanent destruction;
- retention, accompanied by an annotation in the metadata of the record stating that it is no longer under records management control.

The ability to delete documents must be strictly controlled to protect the integrity of the records. All information relating to this action must be recorded in the audit trail, and elements indicating the existence of the deleted records must remain in the dossiers affected.

Administrators sometimes need to publish or make available records that contain classified information (whether as a consequence of data protection legislation, or for reasons of security or trade secrecy etc.). For this reason, administrators must be given the possibility of removing the sensitive information without affecting the corresponding record. This process is called redaction, and the SIGAD stores the original document and the redacted copy (the product of the redaction).

{req:7.12.1|O} A SIGAD must allow an authorised administrator to undo the operation in the event of a user or system error. \
*Undoing an operation does not mean deleting a record captured by the SIGAD.* \
*Undoing the permanent destruction of documents is not possible, as it is irreversible.*

{req:7.12.2|AD} It is highly desirable that a SIGAD, to avoid unrecoverable errors, inhibit the destruction (permanent or logical) of groups or batches of documents outside the regular destruction process provided for in the retention and disposition schedule.

{req:7.12.3|O} In exceptional situations, the administrator must be authorised to delete or correct dossiers/case files, volumes and documents. In that case, a SIGAD must:
- record the deletion or correction action in full in the audit trail;
- produce an anomaly report for the administrator;
- destroy the entire content of a dossier/case file or volume when they are destroyed;
- ensure that no document is destroyed if such an action would result in the alteration of another record;
- inform the administrator of the existence of a link between a dossier/case file or document about to be deleted and any other dossier/case file or document, requesting confirmation before completing the operation;
- maintain the full integrity of the metadata at all times.

{req:7.12.4|O} In the event of an error in entering metadata, the administrator must correct it, and the SIGAD must record this action in the audit trail.

<!-- p.96 -->

{req:7.12.5|O} A SIGAD must allow an authorised user to make a redacted copy of a document, so as not to alter the original. \
*If the SIGAD does not provide these facilities directly, it must allow other* software *packages to provide them.*

{req:7.12.6|O} A SIGAD must make it possible to conceal classified information contained in the original document, allowing:
- removal of pages from a document;
- addition of opaque rectangles to conceal sensitive names or words;
- any other facilities needed for video or audio formats, if any.
*It is essential that, when the facilities for redacting documents are used, no removed or concealed information can be viewed in the redacted copy, on screen, or when printed or played back by audiovisual means, regardless of the use of any facilities such as rotation, zoom or any other manipulation.*

{req:7.12.7|O} When a redacted copy is produced, a SIGAD must record this action in the metadata of the document and of the redacted copy, including at least the date, time, reason and who produced it.

{req:7.12.8|AD} It is highly desirable that a SIGAD record a cross-reference to a redacted copy in the same dossiers/case files and documents in which the original document is found.

{req:7.12.9|O} A SIGAD must store in the audit trail any change made to satisfy the requirements of this section.

[^45]: Law n. 13.709, of 14 August 2018. Item II of art. 5, which defines “sensitive personal data: personal data concerning racial or ethnic origin, religious belief, political opinion, membership of a trade union or of an organisation of a religious, philosophical or political nature, data concerning health or sex life, genetic or biometric data, when linked to a natural person”. Available at: http://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/L13709.htm. Accessed: 24 Jan. 2020.

[^46]: See DOC_ICP-11, 12, 13 and 14. Available at: https://www.gov.br/iti/pt-br/assuntos/legislacao/documentos-principais.

[^47]: See CONSELHO INTERNACIONAL DE ARQUIVOS, 2005, p. 41.
