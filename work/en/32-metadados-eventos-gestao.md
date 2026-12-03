<!-- p.156 -->

## 2 Management events

This information refers to the information related to the control of the life cycle and to the registry procedures for controlling documents, whether stand-alone documents or case files (*processos*).

### 2.1 Life-cycle management events

Records the events of capture, movement and control of the life cycle of the document and case file/dossier. Each event should be recorded by the following set of metadata elements:

1. Event identifier

2. Event type

3. Case file/dossier identifier

4. Document identifier

5. Batch identifier

6. Event date and time

7. Agent responsible for the event

8. Event detail

The life-cycle management events provided for are:

#### ECV1. Capture

Describes the capture of the document.

#### ECV2. Transfer – Sending

Record of the sending of a transfer of documents.

Record in the *Event detail* element additional information, such as: method used for sending, location, medium, number of the transfer certificate.

One record should be made for each batch transferred.

#### ECV3. Transfer – Receipt

Record of the receipt of the transfer of documents.

Record in the *Event detail* element additional information, such as: location, medium, identifier of the corresponding ECV2.

One record should be made for each batch transferred.

#### ECV4. Transfer to permanent custody – Sending

Record of the sending of documents for transfer to permanent custody.

Record in the *Event detail* element additional information, such as: method used for sending, location, medium, number of the certificate of transfer to permanent custody.

#### ECV5. Destruction

Record of the destruction procedure.

Record in the *Event detail* element additional information, such as: type of procedure (shredding, degaussing, donation etc.), number of the destruction certificate, number of the public notice.

Note: destruction is preceded by an appraisal, carried out outside the system, which supports the destruction decision.

<!-- p.157 -->

#### ECV6. Access restriction

Record of the procedure of secrecy classification and of marking other grounds for secrecy and access restriction.

As regards secrecy classification, record in the *Event detail* element additional information, such as: secrecy classification level, legal basis, expected date of declassification.

As regards the other grounds for secrecy, record in the *Event detail* element additional information, such as: type of access restriction (personal, banking or tax information, industrial property), expected period for the restriction to end (where applicable), justification.

#### ECV7. Change of access restriction

Record of the procedure of changing the access restriction, which may be the removal of the restriction or reclassification (in the case of secrecy classification).

As regards declassification or reclassification of secrecy, record in the *Event detail* element additional information, such as: secrecy classification level, new expected date of declassification, reason.

As regards the withdrawal of the other grounds for secrecy, record in the *Event detail* element additional information, such as: type of access restriction (personal, banking or tax information, industrial property), justification.

#### 2.1.1 Event identifier

| Designation | Event identifier |
| Label | `earq.eventoCv.id` |
| Definition | Identifier of the life-cycle event being recorded in the SIGAD. |
| Obligation | O |
| Repeatability | Not repeatable |
| Filling rule | Should be recorded automatically by the SIGAD. |
| Requirement | 2.1.4 / 7.5.4 / 7.5.5 / 7.9.3 / 7.9.6 / 7.7.2 / 7.11.1 / 7.11.9/ 7.12.7 / 8.2.6 / 8.3.1/ 8.3.6 / 9.3.1 / 9.3.2 / 9.3.3 / 9.3.4 / 9.3.5 |
| Equivalence | -- |

<!-- p.158 -->

#### 2.1.2 Event type

| Designation | Event type |
| Label | `earq.eventoCv.tipo` |
| Definition | Identification of the type of life-cycle management event. |
| Obligation | O |
| Repeatability | Not repeatable |
| Filling rule | This element may take the following values:<br>• Capture<br>• Transfer – Sending<br>• Transfer – Receipt<br>• Transfer to permanent custody – Sending<br>• Destruction<br>• Assignment of access restriction<br>• Secrecy Declassification<br>• Secrecy Reclassification |
| Requirement | 2.1.4 / 7.5.4 / 7.5.5 / 7.9.3 / 7.9.6 / 7.7.2 / 7.11.1 / 7.11.9/ 7.12.7 / 8.2.6 / 8.3.1/ 8.3.6 / 9.3.1 / 9.3.2 / 9.3.3 / 9.3.4 / 9.3.5 |
| Equivalence | -- |

#### 2.1.3 Case file/dossier identifier

| Designation | Case file/dossier identifier |
| Label | `earq.eventoCv.processoId` |
| Definition | Identifier of the case file/dossier affected by the event. |
| Obligation | OA |
| Repeatability | Repeatable |
| Filling rule | The code should be obtained from metadata element *1.4 case file/dossier identifier*. |
| Requirement | 2.1.4 / 7.5.4 / 7.5.5 / 7.9.3 / 7.9.6 / 7.7.2 / 7.11.1 / 7.11.9/ 7.12.7 / 8.2.6 / 8.3.1/ 8.3.6 / 9.3.1 / 9.3.2 / 9.3.3 / 9.3.4 / 9.3.5 |
| Equivalence | -- |

<!-- p.159 -->

#### 2.1.4 Document identifier

| Designation | Document identifier |
| Label | `earq.eventoCv.documentoId` |
| Definition | Identifier of the document. |
| Obligation | O |
| Repeatability | Repeatable |
| Filling rule | The code should be obtained from metadata element *1.1 document identifier*.<br>Mandatory for transfer events (ECV4 and ECV5), to identify the documents transferred. |
| Requirement | 2.1.4 / 7.5.4 / 7.5.5 / 7.9.3 / 7.9.6 / 7.7.2 / 7.11.1 / 7.11.9/ 7.12.7 / 8.2.6 / 8.3.1/ 8.3.6 / 9.3.1 / 9.3.2 / 9.3.3 / 9.3.4 / 9.3.5 |
| Equivalence | -- |

#### 2.1.5 Batch identifier

| Designation | Batch identifier |
| Label | `earq.eventoCv.loteId` |
| Definition | Identifier of the batch affected by the event. |
| Obligation | O |
| Repeatability | Not repeatable |
| Filling rule | The code may be generated automatically in the Transfer-sending, Transfer-receipt, Transfer to permanent custody and Destruction events. |
| Requirement | 2.1.4 / 7.5.4 / 7.5.5 / 7.9.3 / 7.9.6 / 7.7.2 / 7.11.1 / 7.11.9/ 7.12.7 / 8.2.6 / 8.3.1/ 8.3.6 / 9.3.1 / 9.3.2 / 9.3.3 / 9.3.4 / 9.3.5 |
| Equivalence | -- |

<!-- p.160 -->

#### 2.1.6 Event date and time

| Designation | Event date and time |
| Label | `earq.eventoCv.dataHora` |
| Definition | Date and time at which the event took place. |
| Obligation | O |
| Repeatability | Not repeatable |
| Filling rule | It is recommended to follow the ISO 8601:2019 standard – *Data elements and interchange formats — Information interchange — Representation of dates and times.* |
| Requirement | 2.1.4 / 7.5.4 / 7.5.5 / 7.9.3 / 7.9.6 / 7.7.2 / 7.11.1 / 7.11.9/ 7.12.7 / 8.2.6 / 8.3.1/ 8.3.6 / 9.3.1 / 9.3.2 / 9.3.3 / 9.3.4 / 9.3.5 |
| Equivalence | -- |

#### 2.1.7 Agent responsible for the event

| Designation | Agent responsible for the event |
| Label | `earq.eventoCv.agenteId` |
| Definition | Agent responsible for carrying out the event.<br>Capture: person responsible for the capture<br>Transfer – sending: person responsible for sending the documents for intermediate retention<br>Transfer – receipt: person responsible for receiving the documents for intermediate retention<br>Transfer to permanent custody – sending: person responsible for sending the documents for permanent retention<br>Destruction: person responsible for the destruction of the documents<br>Access restriction: person responsible for the access restriction<br>Change of access restriction: person responsible for the access restriction |
| Obligation | O |
| Repeatability | Not repeatable |
| Filling rule | The code should be obtained from metadata element *4.2 agent identifier*. |
| Requirement | 2.1.4 / 7.5.4 / 7.5.5 / 7.9.3 / 7.9.6 / 7.7.2 / 7.11.1 / 7.11.9/ 7.12.7 / 8.2.6 / 8.3.1/ 8.3.6 / 9.3.1 / 9.3.2 / 9.3.3 / 9.3.4 / 9.3.5 |
| Equivalence | -- |

<!-- p.161 -->

#### 2.1.8 Event details

| Designation | Event details |
| Label | `earq.eventoCv.detalhe` |
| Definition | Record of additional information about the life-cycle management event. |
| Obligation | OA |
| Repeatability | Not repeatable |
| Filling rule | Information may be recorded such as identifier of the transfer method; transfer certificate; identifier of the certificate of transfer to permanent custody; identifier of the public notice; legal basis for the classification; reason for the declassification; justifications; medium; location. |
| Requirement | 2.1.4 / 7.5.4 / 7.5.5 / 7.9.3 / 7.9.6 / 7.7.2 / 7.11.1 / 7.11.9/ 7.12.7 / 8.2.6 / 8.3.1/ 8.3.6 / 9.3.1 / 9.3.2 / 9.3.3 / 9.3.4 / 9.3.5 |
| Equivalence | -- |

### 2.2 Case file/dossier management events

Records the events related to the registry procedures carried out on case files. It also includes the opening, closure and reopening of dossiers. Each event should be recorded by the following set of metadata elements:

1 Event identifier

2 Event type

3 Case file/dossier identifier

4 Volume identifier

5 Event date and time

6 Agent responsible for the event

7 Document identifier

The case-file management events provided for are:

| EPROC1 | Opening of volume/case file/dossier |
| EPROC2 | Closure of volume/case file/dossier |
| EPROC3 | Reopening case file/dossier |
| EPROC4 | Joining by annexation |
| EPROC5 | Joining by attachment |
| EPROC6 | Detachment |
| EPROC7 | Removal |
| EPROC8 | Splitting |
| EPROC9 | Routing – Sending |
| EPROC10 | Routing – Receipt |

<!-- p.162 -->

#### 2.2.1 Event identifier

| Designation | Event identifier |
| Label | `earq.eventoCv.id` |
| Definition | Identifier of the case-file management event being recorded in the SIGAD. |
| Obligation | O |
| Repeatability | Not repeatable |
| Filling rule | Should be recorded automatically by the SIGAD. |
| Requirement | 2.1.4 / 7.5.4 / 7.5.5 / 7.9.3 / 7.9.6 / 7.7.2 / 7.11.1 / 7.11.9/ 7.12.7 / 8.2.6 / 8.3.1/ 8.3.6 / 9.3.1 / 9.3.2 / 9.3.3 / 9.3.4 / 9.3.5 |
| Equivalence | -- |

#### 2.2.2 Event type

| Designation | Event type |
| Label | `earq.eventoProc.tipo` |
| Definition | Identification of the case-file management event. |
| Obligation | O |
| Repeatability | Not repeatable |
| Filling rule | This element may take the following values:<br>EPROC1. Opening of volume/case file/dossier<br>EPROC2. Closure of volume/case file/dossier<br>EPROC3. Reopening case file/dossier<br>EPROC4. Joining by annexation<br>EPROC5. Joining by attachment<br>EPROC6. Detachment<br>EPROC7. Removal<br>EPROC8. Splitting<br>EPROC9. Routing – Sending<br>EPROC10. Routing – Receipt |
| Requirement | 2.1.4 / 7.5.4 / 7.5.5 / 7.9.3 / 7.9.6 / 7.7.2 / 7.11.1 / 7.11.9/ 7.12.7 / 8.2.6 / 8.3.1/ 8.3.6 / 9.3.1 / 9.3.2 / 9.3.3 / 9.3.4 / 9.3.5 |
| Equivalence | -- |

<!-- p.163 -->

#### 2.2.3 Case file/dossier identifier

| Designation | Case file/dossier identifier |
| Label | `earq.eventoProc.processoId` |
| Definition | Identifier of the case file. |
| Repeatability | Not repeatable |
| Obligation | O |
| Filling rule | The code should be obtained from metadata element *1.4 case file/dossier identifier*. |
| Requirement | 2.1.4 / 7.5.4 / 7.5.5 / 7.9.3 / 7.9.6 / 7.7.2 / 7.11.1 / 7.11.9/ 7.12.7 / 8.2.6 / 8.3.1/ 8.3.6 / 9.3.1 / 9.3.2 / 9.3.3 / 9.3.4 / 9.3.5 |
| Equivalence | -- |

#### 2.2.4 Volume identifier

| Designation | Volume identifier |
| Label | `earq.eventoProc.volumeId` |
| Definition | Identifier of the volume. |
| Repeatability | Not repeatable |
| Obligation | OA |
| Filling rule | The code should be obtained from metadata element *1.7 volume number*.<br>This metadata element should only be recorded in the volume opening and closure events. |
| Requirement | 2.1.4 / 7.5.4 / 7.5.5 / 7.9.3 / 7.9.6 / 7.7.2 / 7.11.1 / 7.11.9/ 7.12.7 / 8.2.6 / 8.3.1/ 8.3.6 / 9.3.1 / 9.3.2 / 9.3.3 / 9.3.4 / 9.3.5 |
| Equivalence | -- |

<!-- p.164 -->

#### 2.2.5 Event date and time

| Designation | Event date and time |
| Label | `earq.eventoProc.dataHora` |
| Definition | Date and time at which the event took place. |
| Obligation | O |
| Repeatability | Not repeatable |
| Filling rule | It is recommended to follow the ISO 8601:2019 standard – *Data elements and interchange formats — Information interchange — Representation of dates and times.* |
| Requirement | 2.1.4 / 7.5.4 / 7.5.5 / 7.9.3 / 7.9.6 / 7.7.2 / 7.11.1 / 7.11.9/ 7.12.7 / 8.2.6 / 8.3.1/ 8.3.6 / 9.3.1 / 9.3.2 / 9.3.3 / 9.3.4 / 9.3.5 |
| Equivalence | -- |

#### 2.2.6 Agent responsible for the event

| Designation | Agent responsible for the event |
| Label | `earq.eventoProc.agenteId` |
| Definition | Agent responsible for carrying out the event. |
| Obligation | OA |
| Repeatability | Not repeatable |
| Filling rule | The code should be obtained from metadata element *4.2 agent identifier*. |
| Requirement | 2.1.4 / 7.5.4 / 7.5.5 / 7.9.3 / 7.9.6 / 7.7.2 / 7.11.1 / 7.11.9/ 7.12.7 / 8.2.6 / 8.3.1/ 8.3.6 / 9.3.1 / 9.3.2 / 9.3.3 / 9.3.4 / 9.3.5 |
| Equivalence | -- |

<!-- p.165 -->

#### 2.2.7 Document identifier

| Designation | Document identifier |
| Label | `earq.eventoProc.DocId` |
| Definition | Identifier of the document. |
| Obligation | OA |
| Repeatability | Repeatable |
| Filling rule | Mandatory for event EPROC7, to record the documents that were removed. |
| Requirement | 2.1.4 / 7.5.4 / 7.5.5 / 7.9.3 / 7.9.6 / 7.7.2 / 7.11.1 / 7.11.9/ 7.12.7 / 8.2.6 / 8.3.1/ 8.3.6 / 9.3.1 / 9.3.2 / 9.3.3 / 9.3.4 / 9.3.5 |
| Equivalence | -- |
