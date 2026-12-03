<!-- p.193 -->

## 6 Preservation events

This information concerns preservation events that have occurred to the digital component. It should be noted that this list shows the most important events to be recorded. The possibilities have not been exhausted; bodies and entities may include other events they consider necessary.

Each event should be recorded by the following set of metadata elements:

1 Event identifier

2 Event type

3 Digital component identification

4 Event date and time

5 Agent responsible for the event

6 Event outcome

7 Event details

The preservation events provided for are:

### EPRES1 Compression

Record of the compression or decompression of digital components.

### EPRES2 Decipherment

Record of the decipherment of encrypted digital components.

### EPRES3 Digital signature validation

Record of the validation of the digital signature of a document, at the moment of capture, by checking it against the digital certificate.

### EPRES4 Hash calculation

Record of the hash calculation of the file, to be stored in the digital component metadata element *earq.componente.fixidade*, which serves to support fixity checking over time.

<!-- p.194 -->

### EPRES5 Fixity check[^72]

Record of the fixity check of the digital component.

### EPRES6 Migration

Record of a migration procedure for the digital component.

### EPRES7 Replication

Record of a replication procedure for the digital component.

### EPRES8 Virus check

Record of a virus check on the digital component.

### EPRES9 Validation

Record of the validation of the document.

### 6.1 Event identifier

| Designation | Event identifier |
| Label | `earq.ePres.id` |
| Definition | Identifier of the preservation event that is being recorded in the SIGAD. |
| Obligation | O |
| Repeatability | Not repeatable |
| Filling rule | Should be recorded automatically by the SIGAD. |
| Requirement | 2.1.4 / 7.5.4 / 7.5.5 / 7.9.3 / 7.9.6 / 7.7.2 / 7.11.1 / 7.11.9/ 7.12.7 / 8.2.6 / 8.3.1/ 8.3.6 / 9.3.1 / 9.3.2 / 9.3.3 / 9.3.4 / 9.3.5 |
| Equivalence | -- |

<!-- p.195 -->

### 6.2 Event type

| Designation | Event type |
| Label | `earq.ePres.tipo` |
| Definition | Categorises the type of preservation event. |
| Obligation | O |
| Repeatability | Not repeatable |
| Filling rule | This element may take, at a minimum, the following values:<br>• Compression<br>• Decipherment<br>• Digital signature validation<br>• Hash calculation<br>• Fixity check<br>• Migration<br>• Replication<br>• Virus check<br>• Validation |
| Requirement | 2.1.4 / 7.5.4 / 7.5.5 / 7.9.3 / 7.9.6 / 7.7.2 / 7.11.1 / 7.11.9/ 7.12.7 / 8.2.6 / 8.3.1/ 8.3.6 / 9.3.1 / 9.3.2 / 9.3.3 / 9.3.4 / 9.3.5 |
| Equivalence | Premis: eventType |

### 6.3 Digital component

| Designation | Digital component |
| Label | `earq.ePres.componenteId` |
| Definition | Identifier of the digital component affected by the preservation event that is being recorded. |
| Obligation | O |
| Repeatability | Repeatable |
| Filling rule | The code should be obtained from the metadata element *earq.componente.id*. |
| Requirement | 2.1.4 / 7.5.4 / 7.5.5 / 7.9.3 / 7.9.6 / 7.7.2 / 7.11.1 / 7.11.9/ 7.12.7 / 8.2.6 / 8.3.1/ 8.3.6 / 9.3.1 / 9.3.2 / 9.3.3 / 9.3.4 / 9.3.5 |
| Equivalence | Premis: linkingObjectIdentifierValue |

<!-- p.196 -->

### 6.4 Event date and time

| Designation | Event date and time |
| Label | `earq.ePres.dataHora` |
| Definition | Date and time at which the event was carried out, or at which it began. |
| Obligation | O |
| Repeatability | Not repeatable |
| Filling rule | It is advisable to follow the ISO 8601:2019 standard – *Data elements and interchange formats — Information interchange — Representation of dates and times.* |
| Requirement | 2.1.4 / 7.5.4 / 7.5.5 / 7.9.3 / 7.9.6 / 7.7.2 / 7.11.1 / 7.11.9/ 7.12.7 / 8.2.6 / 8.3.1/ 8.3.6 / 9.3.1 / 9.3.2 / 9.3.3 / 9.3.4 / 9.3.5 |
| Equivalence | Premis: eventDateTime |

### 6.5 Agent responsible for the event

| Designation | Agent responsible for the event |
| Label | `earq.ePres.agenteId` |
| Definition | Agent responsible for the event. |
| Obligation | O |
| Repeatability | Repeatable |
| Filling rule | The identifier should be obtained from the metadata element *earq.agente.id*. |
| Requirement | 2.1.4 / 7.5.4 / 7.5.5 / 7.9.3 / 7.9.6 / 7.7.2 / 7.11.1 / 7.11.9/ 7.12.7 / 8.2.6 / 8.3.1/ 8.3.6 / 9.3.1 / 9.3.2 / 9.3.3 / 9.3.4 / 9.3.5 |
| Equivalence | Premis: linkingAgentIdentifierValue |

<!-- p.197 -->

### 6.6 Event outcome

| Designation | Event outcome |
| Label | `earq.ePres.Resultado` |
| Definition | Outcome of the preservation event. |
| Obligation | OA |
| Repeatability | Repeatable |
| Example | *00 [code to record that the action was completed successfully].*<br>*CV-01 [code to record that the checksum was validated].* |
| Filling rule | A table of the possible outcomes is recommended, to standardise how the metadata element is filled in. |
| Requirement | 2.1.4 / 7.5.4 / 7.5.5 / 7.9.3 / 7.9.6 / 7.7.2 / 7.11.1 / 7.11.9/ 7.12.7 / 8.2.6 / 8.3.1/ 8.3.6 / 9.3.1 / 9.3.2 / 9.3.3 / 9.3.4 / 9.3.5 |
| Equivalence | Premis: eventOutcome |

### 6.7 Event details

| Designation | Event details |
| Label | `earq.ePres.detalhe` |
| Definition | Record of additional information about the preservation event. |
| Application note | The methodology and/or technology (software and hardware) used in the event may be recorded, as well as any consequences for the document. |
| Obligation | F |
| Repeatability | Repeatable |
| Filling rule | -- |
| Requirement | 2.1.4 / 7.5.4 / 7.5.5 / 7.9.3 / 7.9.6 / 7.7.2 / 7.11.1 / 7.11.9/ 7.12.7 / 8.2.6 / 8.3.1/ 8.3.6 / 9.3.1 / 9.3.2 / 9.3.3 / 9.3.4 / 9.3.5 |
| Equivalence | Premis:eventDetailInformation |

[^72]: Fixity checking is a preservation event that consists of verifying the integrity of the bitstream that makes up a digital component. It is carried out by comparing the result of the hash calculation with the value stored in the metadata element *earq.componente.fixidade*. Not to be confused with fixedness of documentary form, which concerns maintaining the form of a document, that is, the guarantee that its documentary appearance or presentation remains the same each time the document is manifested, or can be altered only according to fixed rules (i.e., it has bounded variability). It is important to note that loss of bit integrity does not necessarily imply loss of integrity of the conceptual document, which occurs only when its form and content are altered, lawfully or unlawfully.
