## Functional requirements (continued)

<!-- p.67 -->

### 4 Searching, retrieval and presentation of documents

A SIGAD needs to provide functionality for searching, retrieving and presenting records, in order to allow access to them.

All these functions must be subject to the access controls described in chapter 7 – Security.

#### 4.1 General aspects

{req:4.1.1|O} A SIGAD must provide facilities for searching, retrieving and presenting documents.

{req:4.1.2|AD} It is highly desirable that a SIGAD provide other, optional, forms of search, retrieval and presentation interface via a web environment.

{req:4.1.3|AD} It is highly desirable that a SIGAD provide for graphical navigation of the classification scheme, direct navigation from a class to the records created in that class, and the direct selection, retrieval and presentation of the records and their content by means of this mechanism.

<!-- p.68 -->

#### 4.2 Searching and retrieval

Searching is the process of identifying records by means of parameters defined by the user in order to confirm, locate and retrieve those records, together with their corresponding metadata.

{req:4.2.1|O} A SIGAD must provide a flexible range of functions that operate on the metadata related to the various levels of aggregation (document, filing unit and class) and on the content of the records, by means of parameters defined by the user, in order to locate and access the documents and/or metadata, whether individually or gathered in a group.

{req:4.2.2|O} A SIGAD must carry out searches in an integrated way, that is, present all the documents and dossiers/case files (*processos*), whether digital, hybrid or non-digital, that satisfy the search parameters.

{req:4.2.3|O} A SIGAD must allow all the management metadata[^40] of a document or dossier/case file to be searched.

{req:4.2.4|AD} It is highly desirable that a SIGAD allow the content of documents in text form to be searched.

{req:4.2.5|O} A SIGAD must allow a document or dossier/case file to be retrieved by means of an identifier number.

{req:4.2.6|O} A SIGAD must allow a document or dossier/case file to be retrieved by means of all the forms of identification implemented, including, at a minimum:
- identifier;
- title;
- subject;
- dates;
- interested party;
- author/writer/originator;
- classification according to the classification scheme or code.

{req:4.2.7|AD} It is highly desirable that a SIGAD provide an interface that enables a combined search of metadata and document content by means of the *Boolean* operators “and”, “or” and “not”.

{req:4.2.8|AD} It is highly desirable that a SIGAD allow the terms used in the search to be qualified, by specifying a metadata element or the document content as the source to be searched.

{req:4.2.9|F} A SIGAD may allow the use of typical search-request periods in date fields, such as, for example, “previous week”, “current month”.

{req:4.2.10|AD} It is highly desirable that a SIGAD allow the use of wildcard characters and right truncation for searching metadata. \
*For example, the search argument “Bra\*il“ may retrieve “Brasil“ and “Brazil“, and the search argument “Arq\*” may retrieve “Arquivo”, “Arquivística”.*

<!-- p.69 -->

{req:4.2.11|AD} It is highly desirable that a SIGAD allow the use of wildcard characters and right truncation for searching the content of the document.

{req:4.2.12|AD} It is highly desirable that a SIGAD provide proximity searching, that is, that one word appear in the content of the document within a maximum distance of another.

{req:4.2.13|AD} It is highly desirable that a SIGAD allow users to save searches for later reuse.

{req:4.2.14|AD} It is highly desirable that a SIGAD allow users to refine searches already carried out.

{req:4.2.15|AD} When the body or entity uses thesauri or a controlled vocabulary, it is highly desirable that a SIGAD be able to search documents and dossiers/case files by navigating these instruments.

{req:4.2.16|AD} It is highly desirable that a SIGAD allow searching for terms that are no longer in use, relating them to the updated terms, with the support of a thesaurus or controlled vocabulary, if these exist.

{req:4.2.17|AD} It is highly desirable that a SIGAD allow authorised users to configure and change the *default* search fields so as to define metadata elements as search fields.

{req:4.2.18|O} A SIGAD must allow a complete filing unit to be searched for and retrieved, and display the list of all the documents that make it up, as a unit and in a single retrieval process.

{req:4.2.19|O} A SIGAD must limit access to any information (metadata or content of a record) if access restrictions and security issues so require.

<!-- p.70 -->

#### 4.3 Presentation: viewing, printing, sound output

A SIGAD may contain records in the most diverse formats and structures, and should be able to present these documents to the user without altering them, whether by displaying them on the computer screen, printing them or outputting them as sound.

The SIGAD should be able to operate/run the additional programs (*software*) required and the appropriate configuration, such as, for example, a *plug-in* and browser configuration.

{req:4.3.1|O} A SIGAD must present the search result as a list of digital, non-digital or hybrid documents and dossiers/case files that meet the query parameters, and should notify the user if the result is empty.

{req:4.3.2|F} When the result of a search is empty, the SIGAD may suggest other, approximate parameters that could be satisfied. \
*For example:* \
*Initial search with the parameter “Arquivo Naiconal”.* \
*The SIGAD displays the following message: Did you mean “Arquivo Nacional”?*

{req:4.3.3|O} After presenting the search result, a SIGAD must offer the user the options to:
- view the documents and dossiers/case files resulting from the search;
- redefine the search parameters and run a new query.

{req:4.3.4|AD} It is highly desirable that a SIGAD allow the documents and dossiers/case files presented in a list of results to be selected and then opened with a click, a screen tap or a keystroke.

{req:4.3.5|AD} It is highly desirable that a SIGAD allow the format of the search results list to be configured by the user or administrator, including features and functions such as:
- selecting the order in which the search results are presented;
- setting the number of search results displayed on each screen;
- setting the maximum number of results for a search;
- saving the results of a search;
- defining the metadata to be displayed in the search results lists.

{req:4.3.6|AD} It is highly desirable that a SIGAD provide features that allow the user to “navigate” to the level of aggregation immediately above or below, such as, for example:
- from a document to the filing unit in which it is included;
- from a filing unit to the documents included in it;
- from a filing unit to the corresponding class;
- from a class to the filing units related to it.

{req:4.3.7|O} A SIGAD must be able to present the content of all the digital records defined by the records management programme, in such a way that it:
- preserves the visual display and format characteristics presented by the originating application;
- displays all the components of the digital document together, as a unit.
*Where documents need to be captured in file formats not provided for in the records management programme, the SIGAD must allow the* download *of the document so that it can be viewed in another environment.*

<!-- p.71 -->

{req:4.3.8|O} Where the SIGAD prints documents, it must maintain the documentary form presented by the originating applications. \
*Where documents need to be captured in file formats not provided for in the records management programme, the SIGAD must allow the* download *of the document so that it can be viewed in another environment.*

{req:4.3.9|AD} It is highly desirable that the SIGAD be able to display/play back the content of documents that include still images, moving images and sound.

{req:4.3.10|F} A SIGAD may allow the metadata to be printed to be defined.

{req:4.3.11|O} A SIGAD must be able to display on screen all the metadata associated with the documents and dossiers/case files resulting from a search.

{req:4.3.12|O} A SIGAD must allow a list of the documents and dossiers/case files resulting from a search to be printed.

{req:4.3.13|O} A SIGAD must allow a list of the documents that make up a dossier/case file to be printed.

{req:4.3.14|AD} It is highly desirable that a SIGAD allow the metadata displayed in the lists referred to in requirements 4.3.12 and 4.3.13 to be defined by the user.

{req:4.3.15|O} A SIGAD must allow all the documents in a dossier/case file to be printed in one or more operations.

{req:4.3.16|O} A SIGAD must have mechanisms for exporting, for reproduction purposes, documents that cannot be printed, such as sound documents, videos and multimedia.

{req:4.3.17|AD} It is highly desirable that a SIGAD be able to present records in formats other than the native one, such as:
- *.xml* format suitable for publication;
- *.html* format suitable for publication;
- a format approved by standards bodies in their sphere of competence.
*With regard to interoperability with other systems, see chapter 13 – Interoperability.*

{req:4.3.18|O} A SIGAD must be able to search for and display documents and dossiers/case files simultaneously for several users.

{req:4.3.19|AD} It is highly desirable that a SIGAD allow the administrator to determine that all paper copies of documents and dossiers/case files be printed together with preselected metadata.

<!-- p.72 -->

### 5 Creation of documents

The requirements in this chapter concern functionality that supports the creation of documents, that is, the drafting and configuration of these documents, as well as the formation of dossiers/ case files.

It is optional for a SIGAD to support the creation of documents. Accordingly, the adoption and obligation of the requirements set out in this chapter should be met when, and only when, a SIGAD supports the creation of documents.

#### 5.1 General procedures

{req:5.1.1|F} A SIGAD may automate the creation of documents by displaying forms and templates predefined by the records management programme.

{req:5.1.2|F} A SIGAD may link the following to the automated creation of documents:
- automatic numbering by documentary species;
- archival classification;
- marking of legal secrecy;
- formation (*autuação*)[^tn: The formal act by which a *processo* is constituted in Brazilian public administration: it is registered, given its registry number and assembled with a cover sheet and numbered pages.] of a case file;
- others.

#### 5.2 Management of dossiers/case files

These requirements concern the management of records with regard to controls on the opening and closure of dossiers/case files and their corresponding volumes, and on the inclusion of new documents in these dossiers/case files and their volumes.

{req:5.2.1|O} A SIGAD must record in the metadata the opening and closure dates of the dossier/case file. \
*This date may serve as a parameter for applying the retention periods and disposition of the dossier/case file.*

{req:5.2.2|O} A SIGAD must issue a warning if the user adds a document that has already been added to the same dossier/case file.

{req:5.2.3|O} A SIGAD must allow a dossier/case file to be closed by means of the regulatory procedures and only by authorised users.

{req:5.2.4|O} A SIGAD must allow authorised users to consult dossiers/case files that have already been closed.

{req:5.2.5|O} A SIGAD must prevent new documents from being added to dossiers/case files that have already been closed. \
*Closed dossiers/case files should be reopened in order to receive new documents*.

{req:5.2.6|O} A SIGAD must always guarantee the integrity of the hierarchical relationship between class, dossier/case file, volume and document, regardless of maintenance activities, user actions or failure of SIGAD components. \
*The SIGAD must under no circumstances allow a user action or a failure of the SIGAD* to give rise to an inconsistency in its database.

<!-- p.73 -->

#### 5.3 Additional requirements for the management of case files

The formation and maintenance of case files in the public sector follow specific rules, which distinguish them from dossiers and support the preservation of their authenticity. The details of these rules are laid down in specific regulations and legislation, which should be observed by the body or entity according to its sphere and field of action.

This section includes specific requirements for the management of case files, applicable if the SIGAD captures this type of document.

{req:5.3.1|O} A SIGAD must provide for the formation/*autuação* of case files,[^41] by an authorised user as established in specific legislation.

{req:5.3.2|AD} It is highly desirable that a SIGAD provide functionality to support the identification of case files relating to the same action or interested party, and issue a warning. \
*This functionality may be used on demand by the user, to identify the existence of specific case files, or to support system controls/restrictions when carrying out a specific activity, such as, for example, the joining of case files by annexation.*

{req:5.3.3|O} A SIGAD must ensure that the documents making up the digital case file receive sequential numbering without gaps, and must not allow different documents to receive the same number.

{req:5.3.4|O} A SIGAD must prevent the renumbering of the documents making up a digital case file. \
*The purpose of this requirement is to prevent the unauthorised deletion of documents from a case file. Special cases that authorise renumbering, such as the documents of the accessory case file in joining by annexation, should comply with the specific legislation in the relevant sphere and field of competence.*

{req:5.3.5|O} A SIGAD must provide procedures for the joining of case files in accordance with the specific legislation in the relevant sphere and field of competence. Joining may be by *annexation*[^42] or *attachment*.[^43] \
This procedure should be recorded in the metadata of the case file.

{req:5.3.6|O} A SIGAD must provide procedures for the detachment of case files in accordance with the specific legislation in the relevant sphere and field of competence. \
This procedure should be recorded in the metadata of the case file.

{req:5.3.7|O} A SIGAD must provide procedures for the removal of documents making up a case file, in accordance with the specific regulations in the relevant sphere and field of competence. \
This procedure should be recorded in the metadata of the case file.

<!-- p.74 -->

{req:5.3.8|O} A SIGAD must provide procedures for the splitting of documents making up a case file, in accordance with the specific regulations in the relevant sphere and field of competence. \
This procedure should be recorded in the metadata of the case file.

{req:5.3.9|O} A SIGAD must provide for the closure[^44] of case files, including their volumes and metadata.

{req:5.3.10|O} A SIGAD must provide for the unfiling of case files for reactivation, by an authorised user and in compliance with legal and administrative procedures. \
*To maintain the integrity of the case file, only the last volume will receive new documents or items.*

#### 5.4 Volumes: opening, closure and metadata

In some cases dossiers/case files are divided into volumes or parts, in accordance with established rules and instructions. This division is not based on the intellectual content of the dossiers/case files but on other criteria, such as size, number of documents, time periods, etc. The purpose of the practice is to make the physical management of dossiers/case files easier.

The requirements in this section concern the use of volumes to subdivide dossiers/case files.

{req:5.4.1|AD} It is highly desirable that a SIGAD be able to manage volumes to subdivide dossiers/case files, distinguishing between dossiers/case files and volumes.

{req:5.4.2|AD} It is highly desirable that a SIGAD allow metadata to be associated with volumes and restrict the entry and change of these metadata to authorised users only.

{req:5.4.3|O} A SIGAD must allow a volume to inherit automatically, from the dossier/case file to which it belongs, certain predefined metadata, such as, for example, classes and retention.

{req:5.4.4|O} A SIGAD must allow volumes to be opened for any dossier/case file that has not been closed.

{req:5.4.5|AD} It is highly desirable that a SIGAD allow the recording of metadata corresponding to the opening and closure dates of volumes.

{req:5.4.6|O} A SIGAD must ensure that a volume will contain only documents. A volume is not allowed to contain another volume or another dossier/case file. \
*In the case of joining by annexation of one case file to another, the system should close the last volume of the main case file and then include each of the volumes of the annexed case file.*

{req:5.4.7|O} A SIGAD must allow a volume to be closed by means of the regulatory procedures and only by authorised users.

<!-- p.75 -->

{req:5.4.8|O} A SIGAD must ensure that, when a new volume is opened, the preceding one is automatically closed. \
*Only the most recently created volume may be open; the other existing volumes in the dossier/case file must be closed.*

{req:5.4.9|O} A SIGAD must prevent a volume that has already been closed from being reopened to add documents.

#### 5.5 Management of non-digital and hybrid records and case files/dossiers

An organisation’s archive may contain digital and non-digital documents or dossiers/case files. It is highly desirable that a SIGAD register non-digital documents or dossiers/case files, which should be classified on the basis of the same classification scheme used for digital ones, and also allow the management of hybrid documents or dossiers/case files. Hybrid documents or dossiers/case files consist of a digital part and a non-digital part.

{req:5.5.1|O} A SIGAD must capture non-digital documents or dossiers/case files and manage them in the same way as digital ones. \
*For the concept of capture, see chapter 2.*

{req:5.5.2|O} A SIGAD must be able to manage the non-digital part and the digital part that make up hybrid dossiers/case files, associating them with the same identifier number assigned by the system and the same title, as well as indicating that it is a hybrid record.

{req:5.5.3|O} A SIGAD must allow a specific set of metadata to be configured for non-digital documents or dossiers/case files, and include information on the filing location.

{req:5.5.4|O} A SIGAD must have mechanisms for tracking the movement of the non-digital record, so that the current location of the document is evident to the user.

{req:5.5.5|O} A SIGAD must be able to offer the user functionality to request or reserve the consultation of a non-digital record, by sending a message to the current holder of the document or to the administrator.

{req:5.5.6|F} A SIGAD may include mechanisms for printing and recognising barcodes to automate data entry and track the movement of non-digital documents or dossiers/case files.

{req:5.5.7|O} A SIGAD must ensure that retrieving a hybrid document or dossier/case file also retrieves the metadata of both the digital and the non-digital part.

{req:5.5.8|O} Whenever hybrid documents or dossiers/case files are classified by secrecy classification level, a SIGAD must guarantee that the non-digital part and the corresponding digital part receive the same secrecy classification.

{req:5.5.9|O} A SIGAD must be able to record in the audit trail all the changes made to the metadata of non-digital and hybrid documents or dossiers/case files.

<!-- p.76 -->

### 6 Routing and workflow

The requirements in this chapter deal only with cases in which the SIGAD includes workflow automation features (*workflow*). Accordingly, this set of requirements as a whole is optional, and the adoption and obligation set out in this chapter should be followed when, and only when, a SIGAD supports workflow automation.

The requirements cover functions for workflow control and for assigning metadata to record the routing of documents, including the *status* of the document (draft, original or copy).

A SIGAD’s workflow control features may comprise:
- routing of the document before its registration/capture or
- routing after its registration/capture.

It should be stressed that workflow is not the same as the routing of documents controlled by the registry system, which carries out registration and case-file formation to constitute case files. Workflow has a broader scope: it may include the creation and routing of documents, but not registry control procedures.

Workflow technologies move digital documents between participants under the automated control of a program. They are generally used for:
- managing processes or tasks, such as the registration and disposition of documents and dossiers/case files;
- checking and approving documents or dossiers/case files before registration;
- forwarding documents or dossiers/case files, in a controlled way, from one user to another, identifying the actions to be carried out, such as “check document” and “approve new version”;
- informing users that a record is available;
- distributing documents or dossiers/case files;
- publishing documents or dossiers/case files on the web.

A workflow participant may be a specific individual, a work group or even a piece of *software*. A participant is responsible for carrying out a task established along a predefined workflow. If the participant is an individual, the task is directed to a user with a specific identification. If the participant is a work group, the task is directed to the group (made up of several users, each with their own identification in the SIGAD). The task must be distributed among the users of the group and, once it has been completed by a member of that group, the document follows the planned flow. When the participant is *software,* the task is directed to a program function, which carries it out automatically and sends the document back into the planned flow.

<!-- p.77 -->

#### 6.1 Workflow control

{req:6.1.1|O} A SIGAD workflow feature must provide the steps necessary to complete predetermined or ad hoc routings. In this case, each step means the movement of a document or dossier/case file from one participant to another, so that actions can be taken on it.

{req:6.1.2|O} A SIGAD must be able, without limitation, to establish the necessary number of routings in workflows.

{req:6.1.3|O} The workflow of a SIGAD must make available a function to *notify* a workflow participant that a document has been sent to them, specifying the action required.

{req:6.1.4|AD} It is highly desirable that the workflow of a SIGAD allow the use of email, so that a user can inform other users about documents that require their attention. \
*This requirement calls for integration with an existing email system.*

{req:6.1.5|O} The workflow feature of a SIGAD must allow preprogrammed workflows to be defined, changed and maintained exclusively by an authorised user.

{req:6.1.6|AD} It is highly desirable that the administrator be able to authorise individual users to reassign tasks or actions in a workflow to a user or group other than the one planned. \
*A user may need to send a document to another user because of its specific content or if the responsible user is on leave.*

{req:6.1.7|O} A SIGAD workflow feature must record in the audit trail all the changes made to this workflow.

{req:6.1.8|O} A SIGAD workflow feature must record the routing of a document so that users can know the situation of each document in the workflow.

{req:6.1.9|AD} It is highly desirable that a SIGAD workflow feature manage documents in queues that can be examined and controlled by an authorised user.

{req:6.1.10|AD} It is highly desirable that a SIGAD workflow feature be able to let users view the queue of work assigned to them and select the items to be worked on.

{req:6.1.11|AD} It is highly desirable that a SIGAD workflow feature provide conditional flows according to user input data or based on SIGAD data. \
*Flows that send the document to one of the participants depend on a condition determined by one of them. For example, a flow may take a document to one participant or another depending on the input data of the previous participant; or the definition of the flow may depend on a value calculated by the system.*

{req:6.1.12|O} A SIGAD workflow feature must provide a movement history of the documents. \
*The movement history corresponds to a set of metadata on dates of entry and exit, names of those responsible, document title, actions taken, etc.*

<!-- p.78 -->

{req:6.1.13|F} A SIGAD workflow feature may allow authorised users to interrupt or temporarily suspend a flow in order to carry out other work. \
*The flow will resume only with the user’s authorisation.*

{req:6.1.14|O} A SIGAD workflow feature must include conditional processing, that is, allow a workflow to be suspended to await the arrival of a document and to resume *automatically* when it is received.

{req:6.1.15|AD} It is highly desirable that a SIGAD workflow feature be able to associate time limits with individual routings and/or procedures in each flow and report the items that have expired according to those limits.

{req:6.1.16|O} A SIGAD workflow feature must recognise individuals and work groups as participants.

{req:6.1.17|AD} Whenever the participant is a work group, it is highly desirable that a SIGAD workflow feature provide for the way in which documents are distributed among the members of the group. This distribution may take two forms:
- following a predefined circular sequence, the SIGAD sends the next document regardless of whether the previous task has been completed; or
- as each member completes the task, the SIGAD sends them the next document in the group’s queue.

{req:6.1.18|AD} It is highly desirable that a SIGAD workflow feature allow the capture of documents to trigger workflows automatically.

{req:6.1.19|O} A SIGAD workflow feature must provide the means to produce comprehensive reports so that managers can monitor the routing of documents and the performance of participants.

{req:6.1.20|O} A SIGAD workflow feature must record the routing of a document in its metadata. The routing metadata should record the date and time of sending and receipt, and the identification of the user.

{req:6.1.21|AD} It is highly desirable that a SIGAD keep versions of changed workflows and establish links between the documents already processed, or being processed, in the changed workflows.

{req:6.1.22|O} The SIGAD must ensure that any modification to the attributes of the workflows takes into account the documents linked to them.

<!-- p.79 -->

#### 6.2 Control of versions and of document status

A SIGAD must be able, by means of its workflow feature, to establish the status of the document, that is, whether it is a draft, an original or a copy. In the case of digital documents, this status is established according to the document’s route in the SIGAD. Thus, for example:
- a document created in the individual or group space, but not transmitted, is a draft;
- a document transmitted from the individual or group space to the general space, where it can no longer be changed, and from there to outside the institution, will always be received as an original and stored in the space of origin (individual, group or management) as a final draft. This is because transmission adds metadata to the document (such as the date and time of transmission) that make it more complete;
- a document sent from the individual space to the group space to receive comments is a draft, whose number of versions should be properly controlled;
- when an authorised user retrieves a document from the general space and stores it in their own space, they create a copy. The same happens when the user forwards a document to another user.

{req:6.2.1|O} A SIGAD workflow feature must be able to record the transmission status of the document, that is, whether it is a draft, an original or a copy.

{req:6.2.2|O} A SIGAD must maintain the unique identifier of the document and control the various versions of this document.

[^40]: Management metadata are those that support the records management of the document, such as retention and intended disposition, classification code, among others.

[^41]: See Glossary.

[^42]: Joining by annexation is the permanent and irreversible union of one or more case files or documents with another case file considered the main one, provided that they belong to the same interested party and concern the same subject.

[^43]: Joining by attachment is the provisional union of one or more case files with an older case file, each keeping its own numbering, for the purpose of study and of uniform treatment of similar matters, whether or not they have the same interested party.

[^44]: In the federal public administration, the case file is filed; what is closed is the action.
