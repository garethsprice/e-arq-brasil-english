<!-- p.96 -->

## Requirements (continued)

### 8 Preservation

Exactly as in the case of non-digital documents, the preservation of digital records is not an end in itself. The reason for preserving a given document may be its evidential and/or informational value.

Digital records managed by a SIGAD should be preserved throughout the whole period set for their retention, as determined in the retention and disposition schedule. It should be stressed that the characteristics of these documents call for specific attention, above all with regard to those that will be kept for more than five years, which, in the technological context, is already considered long-term preservation.

*Media degradation* and *technological obsolescence* are the main factors that compromise the preservation of digital documents, since they threaten their authenticity, integrity and access.

Media degradation is caused by factors such as lack of control of temperature, humidity, light, aggressive chemical and biological agents, as well as by inappropriate handling or low/poor quality of the medium used. Besides respecting the environmental conditions specified by the manufacturer, the media must be replaced before the end of their service life, a technique known as media refreshing (*refreshing*).

Technological obsolescence concerns *hardware* as well as *software* and formats. It results from the changes caused by the development of new technologies and their rise in the market.

Obsolete *hardware* may be, for example, a particular type of medium (such as optical disc, magnetic tape), hard disk drives, magnetic tape drives or even the processors <!-- p.97 -->and components used to run programs (*software*). In some cases manufacturers try to maintain compatibility with old *hardware*, ensuring that old *software* and formats can still be used. However, this situation does not last indefinitely, since compatibility is generally maintained only with recently replaced *hardware*.

Changes in *software* – including operating systems, database management systems and applications such as word processors, spreadsheets, image editors, among others – tend to be frequent. *Software* may simply be discontinued, replaced by other equivalent, supposedly better products, or have their version updated to fix *bugs* or add new functionality. It is important to note that *software* suppliers stop providing support for older versions of their products.

Formats also undergo changes, often owing to changes in the programs (*software*) with which they are associated. New programs (*software*) may be compatible with old formats, but may produce errors when reading and writing data in those formats.

These are some of the techniques commonly used to avoid the risks arising from technological obsolescence:
- technology preservation: the maintenance of a set of equipment and programs to replicate an older configuration. It allows access to the original documents in the environment in which they were created; however, maintenance and integration with other systems may become problematic over time. Preserving *hardware*, in particular, is an expensive alternative, even where it is shared by more than one user. Moreover, this alternative is not feasible in the long term, since the *hardware* may be irreversibly damaged and become completely unavailable;
- emulation: a process that allows, by means of *software*, the imitation of *software and hardware* in another computing environment. It enables a modern computer, possibly cheaper and easy to maintain, to run old programs (*software*) originally developed for another platform. To avoid possible loss of information and functionality, it should be carried out very rigorously. The probability of loss of information and functionality increases as several layers of emulation are used, as a result of applying this technique repeatedly;
- migration: the periodic transfer of documents from one computing environment to another. In the preservation of digital documents, migration is currently carried out by means of media refreshing and/or format conversion;
- media refreshing: consists of copying documents from one medium to another, without changing their encoding, to avoid losses resulting from the deterioration of the medium. It is widely used and causes no loss or alteration in the document, since the bit stream copied to the other medium is strictly identical to the original;
- format conversion: the conversion from one format to another, motivated mainly by the need to get round technological obsolescence. Documents in obsolete formats are converted to new formats, supported by more current *hardware* and *software*. This process is not free of problems and may result in loss of information and functionality. Conversion may also be used to reduce the number of formats used and, consequently, of systems to be maintained and managed, so as to make preservation actions easier. In this case it is called format normalisation.

Although the problems of media degradation and technological obsolescence can be overcome with technical knowledge and the use of preservation methods, solving them can be very costly. For this reason, concern with preservation should exist from the design <!-- p.98 -->of the SIGAD and the choice of its technological base. In general, it is recommended to use high-quality media with an expected service life suited to preservation purposes, to monitor technological advances and media degradation continuously, to adopt open formats and to seek solutions that are independent of *hardware*, *software* and supplier.

Preservation strategies and procedures should be well defined, documented and periodically reviewed. It is important to stress that preservation actions are continuous and should be implemented from the creation of the documents until their final disposition.

The SIGAD may interoperate with a trustworthy digital archival repository (RDC-Arq) to store documents with long retention periods and those intended for permanent retention.

This chapter does not aim to present pre-established preservation procedures or to argue in favour of a specific technique. The requirements have been organised into physical, logical and general aspects. Taking these aspects into account, each organisation should develop and implement its own strategy for preserving digital records, in the way best suited to its circumstances and in accordance with its digital preservation policy, which should comply with the guidelines provided by the archival institution in its sphere of competence.

Note that there are functional and non-functional preservation requirements. The following are considered non-functional requirements: 8.1.1, 8.2.1, 8.2.7, 8.3.2, 8.3.3, 8.3.4 and 8.3.5.

#### 8.1 Physical aspects

{req:8.1.1|O} The storage media of a SIGAD must be housed, handled and used in environmental conditions compatible with their expected and/or intended service life, in accordance with the technical specifications of the manufacturer and of independent bodies, and on the basis of usage statistics. \
*The intended service life of a medium may be shorter than its expected service life, which allows more flexible environmental conditions.*

{req:8.1.2|AD} It is highly desirable that a SIGAD allow the administrator to specify the expected/intended service life of the media.

{req:8.1.3|O} A SIGAD must allow control of the service life of the media, to support the implementation of the media refreshing strategy.

{req:8.1.4|AD} It is highly desirable that a SIGAD report automatically which media are nearing the end of their service life.

<!-- p.99 -->

#### 8.2 Logical aspects

{req:8.2.1|O} A SIGAD must keep backups. \
*Backups should be stored in secure environments, in locations other than where the original information is held.*

{req:8.2.2|O} A SIGAD must have functionality for periodic checking of the stored data and documents, with a view to detecting possible errors. \
*In this case, the use of a robust* checksum *is recommended, that is, one that allows the integrity of the data to be verified and is secure against fraud.*

{req:8.2.3|O} A SIGAD must allow stored data and documents that show errors to be replaced.

{req:8.2.4|F} A SIGAD may allow errors detected in the stored data and documents to be corrected. \
*In this context, error correction refers to the restoration of corrupted data.*

{req:8.2.5|AD} It is highly desirable that a SIGAD report the results of the periodic checking of the stored data, including the errors detected, as well as the replacements and corrections of data carried out.

{req:8.2.6|AD} It is highly desirable that a SIGAD keep a history of the results of the periodic checking of the stored data and documents.

{req:8.2.7|O} Preservation actions must be carried out whenever the obsolescence of the technology used by the SIGAD becomes evident or foreseeable.

{req:8.2.8|O} A SIGAD must support the bulk transfer of documents (including the other information associated with each document) to other media and/or systems, in accordance with the standards applicable to the formats used.

<!-- p.100 -->

#### 8.3 General aspects

{req:8.3.1|O} A SIGAD must record in audit trails the preservation operations carried out.

{req:8.3.2|AD} It is highly desirable that a SIGAD use storage media and *hardware* and *software* resources that are mature, stable in the market and widely available.

{req:8.3.3|O} Modifications to a SIGAD and to its technological base must be verified in an environment dedicated to that purpose, so as to ensure that, after the changes are deployed, the data can still be accessed without alteration of content.

{req:8.3.4|AD} It is highly desirable that a SIGAD use widely accepted standards, described in open and publicly available specifications, with regard to structures for encoding, storage and databases.

{req:8.3.5|AD} It is highly desirable that a SIGAD avoid the use of proprietary structures for encoding, storage or databases. If it does use them, they should be fully documented, and that documentation available to the administrator.

{req:8.3.6|O} A SIGAD must manage metadata relating to the preservation of documents and their respective components.

### Non-functional requirements

### 9 Storage

The storage structure in a SIGAD should be part of a technological architecture that allows the long-term preservation and retrieval of records. For this reason, this structure should hold the documents, their metadata, the system metadata (information on security, access rights and users, among others), audit trails and backups. From the physical point of view, this information resides on electronic, magnetic and optical storage devices.

The technological architecture for managing digital documents should be planned and sized according to the mission and competences of the organisation. In addition, the equipment should be suited to the on-line or off-line nature of the operations. On-line operations are those that can only be carried out through the SIGAD, whereas off-line operations can be executed on other computer systems, since they are independent of the operation of the SIGAD.

A SIGAD should use storage devices and techniques that ensure the integrity of digital records.

The following items list storage requirements organised according to the criteria of durability, capacity and storage effectiveness.

<!-- p.101 -->

#### 9.1 Durability

The storage devices of a SIGAD and the documents stored on them should be subject to preservation actions that ensure their longevity.

{req:9.1.1|AD} It is highly desirable that a SIGAD use, preferably, storage devices and standards that are mature, stable in the market and widely available. \
*A SIGAD should preferably use open storage standards.* \
*The choice of storage devices should take into account stable market standards and established suppliers.*

{req:9.1.2|O} The choice of devices must be reviewed whenever technological developments indicate significant changes.

{req:9.1.3|O} Migration activities must be carried out preventively whenever the obsolescence of the current standard becomes evident or foreseeable.

{req:9.1.4|O} For secondary storage, a SIGAD must keep a record of MTBF (*mean time between failure*),[^48] as well as the dates of acquisition.

{req:9.1.5|O} For secondary and tertiary storage, a SIGAD must manage the media by recording expected durability, date of acquisition and usage history. \
*The technical information on the predictability of media lifespan referred to in requirement 9.1.3 should preferably be obtained from independent bodies. Where this is not possible, suppliers’ information may be used.* \
*In both cases the source of the information should be recorded.*

{req:9.1.6|AD} For secondary and tertiary storage, it is highly desirable that a SIGAD keep statistics on the durability actually observed.

{req:9.1.7|AD} Access to information stored in tertiary storage should preferably be via a data network. \
*The aim is to minimise physical access to the media, so as to reduce wear. Direct handling of the media should be restricted to the SIGAD administrators, and not to ordinary users.*

{req:9.1.8|O} When documents are destroyed, the storage media must be duly “sanitised”, that is, have their information effectively made unavailable. \
*This requirement applies mainly to secondary and tertiary storage, because of their non-volatile nature. The information should be destroyed irreversibly, including, in the case of tertiary storage, the possibility of physical destruction of the media.*

<!-- p.102 -->

#### 9.2 Capacity

A SIGAD should ensure storage scalability, allowing unlimited expansion of the storage devices.

{req:9.2.1|O} A SIGAD must have enough storage capacity to accommodate all the documents and their backups. \
*For large volumes of data, it is advisable to use devices with greater storage capacity per unit, in order to reduce the operational overhead.*

{req:9.2.2|O} In a SIGAD, provision must be made for the possibility of expanding the storage structure. \
*The amount of primary memory should be overestimated at the time of acquisition, in order to minimise the unavailability of the SIGAD when this type of memory is expanded.* \
*When acquiring* disk arrays, *the expansion possibilities of the controller equipment should be considered.* \
*For* backups *on magnetic tape, in systems with a large volume of information, automatic tape selection, changing and control systems* (robots) *should be used.*

{req:9.2.3|AD} It is highly desirable that a SIGAD allow the administrator to configure the storage capacity limits of the various devices.

{req:9.2.4|AD} It is highly desirable that a SIGAD offer the administrator facilities for monitoring storage capacity. \
*This control indicates, for example, capacity used, capacity available and occupancy rate. Such information is useful to support timely expansion actions.*

{req:9.2.5|AD} It is highly desirable that a SIGAD automatically inform the administrator when on-line storage devices reach critical levels of occupancy.

{req:9.2.6|AD} It is highly desirable that a SIGAD keep statistics on the growth rate of use of secondary and tertiary storage, in order to give the administrator forecasts of resource exhaustion. \
*This type of estimate enables the administrator to take expansion actions before use reaches critical levels.*

<!-- p.103 -->

#### 9.3 Storage effectiveness

{req:9.3.1|AD} It is highly desirable that the storage devices of a SIGAD support error detection methods for reading and writing data.

{req:9.3.2|O} A SIGAD must use data restoration techniques in the event of failures.

{req:9.3.3|O} A SIGAD must use write-protection mechanisms that prevent improper alterations and maintain the integrity of the stored data.

{req:9.3.4|AD} It is highly desirable that the infrastructure of a SIGAD provide for the use of techniques to ensure greater reliability and performance. \
The recommended techniques include:
- mirroring (*mirroring*) on secondary storage for greater reliability;
- data striping (*data stripping*) on secondary storage for greater performance.

{req:9.3.5|O} The integrity of the storage devices must be checked periodically.

### 10 Administrative functions

{req:10.1.1|O} A SIGAD must allow administrators, in a controlled way and without excessive effort, to retrieve, view and reconfigure the system parameters and the user attributes.

{req:10.1.2|O} A SIGAD must provide flexible reports so that the administrator can manage the documents and their use. These reports should present, at least:
- the number of dossiers/case files, volumes and items based on defined parameters or attributes (time, class, administrative unit etc.);
- statistics of transactions relating to dossiers/case files, volumes and items;
- activities by user.

{req:10.1.3|O} A SIGAD must have documentation on aspects of system administration. The documentation should include all the information needed for the correct management of the system.

<!-- p.104 -->

### 11 Compliance with legislation and regulations

A SIGAD must comply with the legislation and regulations in force. Different sectors of activity have different legislative and regulatory requirements. Thus, all the requirements in this section are generic and must be adapted to the circumstances of each body that creates records.[^49]

{req:11.1|O} A SIGAD must comply with the relevant legislation and standards, with a view to the legal admissibility and evidential value of records.

{req:11.2|O} A SIGAD must comply with the specific legislation and standards for the management of and access to records.

{req:11.3|O} A SIGAD must comply with specific regulatory requirements and codes of good practice needed to carry out certain activities. \
*This requirement may be customised for each context, such as, for example, health, justice, education, social security.*

<!-- p.105 -->

### 12 Usability

A *software* system with good usability should support carrying out simple, direct and objective tasks that ensure the user’s productivity and work quality goals. If the users of a SIGAD encounter numerous operating difficulties, its effective deployment may fail, resulting in wasted resources.

To achieve a higher degree of usability, one should think of the user and their usage needs, which means creating a system that is easy to understand and to operate, and that follows already known and well-established standards of good technical practice. Usability depends directly on the specific tasks that users carry out by means of the system, as well as on the level of knowledge of that system among the users involved.

Recommendations for good usability are associated with the operational context of the system, the different types of users, tasks, and physical and organisational environments. When preparing the description of the characteristics of a SIGAD, one should consider the ease of use of the interface, types of users, ease of carrying out tasks, use of suitable equipment, ergonomics, environment and context of use.

{req:12.1.1|AD} It is highly desirable that a SIGAD have complete, clear, intelligible and organised documentation for installing and using the *software*.

{req:12.1.2|AD} It is highly desirable that a SIGAD have an on-line help system.

{req:12.1.3|AD} It is highly desirable that the on-line help system provided by the SIGAD be linked to the function or task being carried out, throughout the system. \
*Example: if the user is performing an editing operation, once help is invoked, it should point to the help topic on editing.*

{req:12.1.4|AD} It is highly desirable that a SIGAD allow the content of the on-line help to be customised by adding text or editing the existing text. \
*Example: the person responsible for administering the help content may add clarifications or change the content of the descriptions, so as to make the functions easier to understand.*

{req:12.1.5|AD} It is highly desirable that every error message produced by the SIGAD be clear and meaningful, so as to allow the user to recover from the error or cancel the operation.

{req:12.1.6|AD} It is highly desirable that the interface of a SIGAD follow pre-established standards consolidated as good practice in graphic design. \
*Interface standards or rules may concern the use of a visual identity standard (linked to the institution’s “brand” or to some specific legislation of the state, municipality or federal body), as well as style guides for implementing and checking the standardisation of the interface.* \
*Example: in 2000, the National Archives Council (CONARQ) prepared the document “Diretrizes gerais para a construção de websites de instituições arquivísticas” [General guidelines for building websites of archival institutions], which seeks to provide a basic reference for entities interested in creating or redesigning their websites.*

<!-- p.106 -->

{req:12.1.7|AD} It is highly desirable that a SIGAD employ a simple and consistent set of interface rules, favouring ease of learning of the operations by its users. \
*Using a set of rules consistent with the operating environment in which the SIGAD will run allows it to present menus, commands and other facilities consistently throughout the application.* \
*These interface rules, when compatible with other main applications already installed, lead to standardisation of the terminology used for functions, labels and actions in the system.*

{req:12.1.8|AD} It is highly desirable that the interface for viewing records provide a drag-and-drop feature, if appropriate in the operating environment of the SIGAD.

{req:12.1.9|AD} It is highly desirable that the SIGAD allow its structure of classes and dossiers/case files to be viewed in different forms of presentation.

{req:12.1.10|AD} It is highly desirable that the user be able to customise the graphical interface of a SIGAD. Customisation should include at least the following possibilities:
- menu content;
- screen formats;
- use of function keys;
- change of colour, font and font size in screens and windows;
- sound alerts.

{req:12.1.11|AD} It is highly desirable that a SIGAD, whenever it uses *pop-up* windows and toolbars, offer the user the possibility of configuring and enabling/disabling this type of feature. \
*However, the recommendation to use a simple and consistent set of interface rules must not be infringed.*

{req:12.1.12|AD} It is highly desirable that, whenever a SIGAD allows the use of windows, it admit their movement, resizing and the saving of changes to their appearance, allowing customisation by user profile.

{req:12.1.13|AD} It is highly desirable that a SIGAD allow the selection of sound alerts and the customisation of tone and volume, as well as the saving of these choices in the user profile.

{req:12.1.14|AD} It is highly desirable that a SIGAD allow *default* options to be saved for entering configuration data, such as:
- values of user-defined variables;
- values equal to those of a previous item;
- values that can be selected from a configurable list;
- values derived from the context, such as date, dossier/case file reference, user identifier;
- values predefined by an administrator (for metadata fields such as, for example, the name of the organisation using the system).

<!-- p.107 -->

{req:12.1.15|AD} It is highly desirable that the user interface of the SIGAD lend itself to adaptations and customisations that allow its use by users with disabilities or reduced mobility, in accordance with the organisation’s inclusion policies. These options should be compatible with specialised *software* that may be attached (for example, screen readers for the blind), and should follow specific interface accessibility guidelines. \
*For web-based environments and sites, it is important to follow specific accessibility guidelines.*[^50] \
*It is desirable that the standard adopted can be verified by applying manual or automatic validation, preferably with a view to obtaining accessibility certification.*

{req:12.1.16|AD} It is highly desirable that a SIGAD allow the most frequently performed transactions or tasks to be carried out with a small number of interactions (for example, *mouse* clicks) and without excessive changes of context.

{req:12.1.17|AD} It is highly desirable that a SIGAD be closely integrated with the organisation’s email system, so as to allow messages to be generated with the possibility of handling digital documents, without the need to leave the SIGAD. \
*This requirement should comply with the security rules.*

{req:12.1.18|AD} Where the SIGAD is integrated with the email system, it is highly desirable that it be possible to make references to records without the need to send additional copies.

{req:12.1.19|AD} It is highly desirable that a SIGAD be integrated with the standard document editing system, so that it can make use of its saving facility.

{req:12.1.20|F} A SIGAD may provide features that enable optical character recognition (such as, for example, OCR – *optical character recognition* and ICR – *intelligent character recognition*), when metadata need to be entered from images of printed documents or document identification labels.

{req:12.1.21|AD} It is highly desirable that a SIGAD allow the definition and use of cross-references between related digital records, as well as easy navigation between them, including through the use of *hyperlinks*. \
*The use of* hyperlinks *should be limited to documents within the same case file/dossier.* Hyperlinks *to documents outside the environment, or even in other case files/dossiers, may become obsolete over time, compromising the completeness of the case file/dossier.*

{req:12.1.22|AD} It is highly desirable that a SIGAD provide at least two distinct access roles, one for the end user and another for the system administrator.

<!-- p.108 -->

{req:12.1.23|AD} It is highly desirable that a SIGAD provide end users and administrators with intuitive, easy-to-use functions that require few actions to complete a standard task. \
Above all during its normal operation, a SIGAD should be able to:
- capture and declare a record with at most three *mouse* clicks or keystrokes;
- present all the mandatory metadata elements for capturing the document with minimal demand on the user;
- present the content of a record, from a search list, with at most three *mouse* clicks or keystrokes;
- present the metadata of a record with at most three *mouse* clicks or keystrokes.

{req:12.1.24|O} A SIGAD must restrict access to administrative functionality and prevent it from being viewed by the end user. \
*Examples: unavailable operations appear in a dimmed font in the menus and have no effect when selected.* \
*Access to unavailable operations is restricted by the configuration of the menus, which do not present these operations to users without permission to execute them.*

{req:12.1.25|AD} It is highly desirable that a SIGAD take into account operating conditions, such as noise, lighting, the need for speed in completing the task, specific demands for mobile devices, *desktop/web* environment and the need for automatic installation, in configuring the forms of interaction with the user. \
*Example: audible menus should not be used in environments with a high level of noise near the user terminals.*

<!-- p.109 -->

### 13 Interoperability

The adoption of already consolidated communication rules and standards allows queries between heterogeneous systems without the user being aware of the operations involved, converging towards a synergistic relationship between the parties.

This chapter sets out minimum requirements for a SIGAD to be able to interoperate with other information systems, including legacy systems, respecting security rules in accordance with open interoperability standards.

Interoperability is understood as the coherent exchange of information and services between systems. Interoperability should make it possible to replace any component or product used at the interconnection points with another of similar specification, without compromising the functionality of the SIGAD. This is done through the use of communication rules and standards.

The Brazilian government has defined the ePING architecture – Electronic Government Interoperability Standards, with a view to interoperability across the various spheres of public authority.[^51] In the bodies and entities of the federal public administration, the SIGAD must adopt the ePING architecture in order to increase technical feasibility in the exchange of information between systems.

{req:13.1.1|AD} It is highly desirable that a SIGAD be able to interoperate with other computerised systems, allowing at least query, retrieval, import and export of documents and their metadata. \
*Interoperability operations should respect the legislation in force and the security policy.*

{req:13.1.2|AD} It is highly desirable that a SIGAD be able to interoperate with other systems by means of open interoperability standards. \
For example, open standards such as those established by e-PING, XML and Dublin Core.

{req:13.1.3|O} A SIGAD must apply the security requirements described in this document when executing interoperability operations. \
*This is essential so that operations carried out in an interoperable environment do not affect the integrity of the documents and prevent unauthorised access.*

<!-- p.110 -->

### 14 Availability

Availability requirements describe the minimum demands on the service readiness of a system.

Availability requirements should be specified by the SIGAD administrator according to the level of service to be provided. For example, the scheduled service periods (“8x5” indicates eight hours per working day, “24x7” indicates continuous service), as well as the maximum tolerable time for scheduled interruptions. The degree of availability to be established should take into account factors such as the organisation’s business rules, the need to carry out *backup*, planned maintenance, among others.

{req:14.1.1|O} A SIGAD must conform to the degree of availability established by the organisation.

### 15 Performance and scalability

Performance requirements focus on efficiency in serving users, in line with their expectations regarding response time. Response times are influenced by factors external to the SIGAD, such as, for example, network infrastructure, volume of data traffic and the sizing of servers and workstations.

In a SIGAD, scalability is understood as the capacity of a system to respond to an increase in the number of users and in the volume of records while maintaining the performance of its responses. To that end, each increase in *hardware* needs to correspond to an increase in performance.

These additions of *hardware* may take the form of more *hosts* (horizontal scalability) or more RAM, or more processing power in the existing *hosts* (vertical scalability).

{req:15.1.1|AD} It is highly desirable that a SIGAD keep statistics of service times, broken down by type of operation.

{req:15.1.2|AD} It is highly desirable that a SIGAD be expandable up to a pre-established maximum number of simultaneous users, providing effective continuity of services.

{req:15.1.3|O} A SIGAD must include a maintenance routine for:
- user and group data;
- access profiles;
- classification scheme;
- databases;
- retention schedules.
*These tasks should accommodate the planned changes in the organisation without causing a large administrative overhead.*

{req:15.1.4|AD} It is highly desirable that a SIGAD be scalable, so as to allow adaptation to organisations of different sizes and complexities.

<!-- p.111 -->

{req:15.1.5|AD} It is highly desirable that a SIGAD provide evidence of its degree of scalability over time. \
Quantitative assessments should include:
- the maximum repository size that can be supported with adequate performance;
- the maximum number of simultaneous users who can be served with adequate performance;
- the expected administrative overhead over a five-year period, allowing for growth in the number of users and the quantity of records;
- the number of reconfigurations and periods of unavailability expected over a five-year period, allowing for growth in the number of users and the quantity of records;
- the number of reconfigurations and periods of unavailability expected over a five-year period, allowing for substantial changes in the structure of the organisation, the classification schemes and user administration.

[^48]: MTBF (*mean time between failure*), or mean time between failures, is a value relating to the average period between failures of a system or device, which allows its reliability or service life to be assessed.

[^49]: For information on Brazilian archival legislation, see the Archival Legislation section (Legislação Arquivística) on the CONARQ website, available at: https://www.gov.br/conarq/pt-br/legislacao-arquivistica.

[^50]: Examples: “eMAG – Modelo de Acessibilidade em Governo Eletrônico” [eMAG – Electronic Government Accessibility Model], available at: https://www.gov.br/governodigital/pt-br/acessibilidade-digital/modelo-de-acessibilidade; Decree n. 5.296, of 2 December 2004, which “establishes general rules and basic criteria for promoting accessibility for persons with disabilities or reduced mobility”; “Guia de acessibilidade – PRODAM” [Accessibility guide – PRODAM], available at: http://prodam.sp.gov.br/acessibilidade; “W3C – Markup Validation Service”, available at: https://validator.w3.org/; Law n. 13.146, of 6 July 2012, which “establishes the Brazilian law on the inclusion of persons with disabilities”.

[^51]: The e-PING architecture of the Brazilian government is available at: http://eping.governoeletronico.gov.br/. Accessed: 24 Jan. 2020.
