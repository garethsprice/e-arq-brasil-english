<!-- p.165 -->

## 3 Class

This information concerns the configuration and administration of the classification scheme or code and of the retention and disposition schedule.

These metadata record the descriptive information relating to each of the classes of the classification scheme or code, including the planned retention and disposition.

### 3.1 Class identifier

| Designation | Class identifier |
| Label | `earq.classe.id` |
| Definition | Unique identifier assigned by the SIGAD to the class when it is created in the system. |
| Purpose | To identify the class unambiguously so that the SIGAD can manage it. |
| Obligation | O |
| Repeatability | Not repeatable |
| Application note | Refers to classes, subclasses, groups and subgroups. |
| Examples | -- |
| Filling rule | Should preferably be generated automatically by the SIGAD. |
| Requirement | -- |
| Equivalence | -- |

<!-- p.166 -->

### 3.2 Class name

| Designation | Class name |
| Label | `earq.classe.nome` |
| Definition | Name of a division of a classification scheme or of a classification code. |
| Purpose | To record the name of the various classes[^62] of the classification scheme or code adopted. |
| Obligation | O |
| Repeatability | Not repeatable |
| Application note | Refers to classes, subclasses, groups and subgroups. |
| Examples | *“Personnel”, “Recruitment and selection”, “Permanent assets” and “Purchasing”.* |
| Filling rule | Record the specific name of the class, without repeating that of the level above it in the hierarchy. |
| Requirement | 1.1.11 |
| Equivalence | -- |

<!-- p.167 -->

### 3.3 Class code

| Designation | Class code |
| Label | `earq.classe.codigo` |
| Definition | Code relating to a division of a classification scheme or of a classification code. |
| Purpose | To record the code assigned to the respective class. |
| Obligation | O |
| Repeatability | Not repeatable |
| Application note | Refers to classes, subclasses, groups and subgroups. |
| Examples | *020, 021, 033.1, 033.11* |
| Filling rule | -- |
| Requirement | 1.1.11 |
| Equivalence | -- |

### 3.4 Class subordination

| Designation | Class subordination |
| Label | `earq.classe.subordinacao` |
| Definition | Subordination of the class within the hierarchy of the classification scheme or of the classification code. |
| Purpose | To retrieve the hierarchical relationship of the various classes of a classification scheme or code. |
| Obligation | O |
| Repeatability | Not repeatable |
| Application note | The obligation does not apply to first-level classes. |
| Examples | *033 (hierarchically superior code to 033.1)* |
| Filling rule | Record the code of the class immediately above. |
| Requirement | 1.1.13 |
| Equivalence | -- |

<!-- p.168 -->

### 3.5 Indication of permission for use

| Designation | Indication of permission for use |
| Label | `earq.classe.indicadorUso` |
| Definition | Indication of whether the class may be used to classify documents or is only part of the hierarchical structure of the classification scheme. |
| Purpose | To support the SIGAD in restricting use to only those classes authorised for classifying documents. |
| Obligation | O |
| Repeatability | Not repeatable |
| Application note | A class without permission for use in classification must not be subordinate to a class with permission for use. |
| Examples | -- |
| Filling rule | Allowed values: yes or no. |
| Requirement | 1.1.12 |
| Equivalence | -- |

### 3.6 Indication of active/inactive class

| Designation | Indication of active/inactive class |
| Label | `earq.classe.indicadorAtiva` |
| Definition | Indication of whether the class is active or inactive for use. |
| Purpose | To support the SIGAD in restricting use to only active classes when classifying new documents. |
| Obligation | O |
| Repeatability | Not repeatable |
| Application note | Inactive classes are those that are no longer used but must not be deleted because there are documents previously classified in them. |
| Examples | -- |
| Filling rule | Allowed values: active or inactive. |
| Requirement | 1.1.4 / 1.1.7 / 1.1.8 |
| Equivalence | -- |

<!-- p.169 -->

### 3.7 Retention period in the current phase

| Designation | Retention period in the current phase |
| Label | `earq.classe.prazoCorrente` |
| Definition | Retention period set for the current phase. |
| Purpose | To support the SIGAD in counting the time the document is retained in the current phase. |
| Obligation | O |
| Repeatability | Not repeatable |
| Application note | This element is used by the SIGAD together with the element *Counting event in the current phase* to identify the documents that have already reached the set period. |
| Examples | *6 months, 2 years, 7 years.* |
| Filling rule | Fill in according to the period set in the retention and disposition schedule.<br>Where the period set in the retention and disposition schedule is “while in force”, the value of the element *Retention period in the current phase* will be 0 (zero), associated with the event “end of the document’s validity”. |
| Requirement | 1.2.2 |
| Equivalence | -- |

<!-- p.170 -->

### 3.8 Counting event in the current phase

| Designation | Counting event in the current phase |
| Label | `earq.classe.eventoCorrente` |
| Definition | Event that triggers the start of the counting of the retention period in the current phase. |
| Purpose | To support the SIGAD in counting the time the document is retained in the current phase. |
| Obligation | OA |
| Repeatability | Not repeatable |
| Application note | This element is used by the SIGAD together with the element *Retention period in the current phase* to identify the documents that have already reached the set period. |
| Examples | *Events: approval of accounts, end of the document’s validity, the civil servant’s period of service in the institution, conclusion of the case, final and unappealable judgment.* |
| Filling rule | Fill in as set in the retention and disposition schedule.<br>When the event is not specified, filing is taken as the event that starts the counting of the retention period. |
| Requirement | 1.2.2 |
| Equivalence | -- |

### 3.9 Retention period in the intermediate phase

| Designation | Retention period in the intermediate phase |
| Label | `earq.classe.prazoIntermediaria` |
| Definition | Retention period set for the intermediate phase. |
| Purpose | To support the SIGAD in counting the time the document is retained in the intermediate phase. |
| Obligation | OA |
| Repeatability | Not repeatable |
| Application note | This element is used by the SIGAD together with the element *Counting event in the intermediate phase* to identify the documents that have already reached the set period. |
| Examples | *6 months, 2 years, 7 years.* |
| Filling rule | Fill in according to the period set in the retention and disposition schedule. |
| Requirement | 1.2.2 |
| Equivalence | -- |

<!-- p.171 -->

### 3.10 Counting event in the intermediate phase

| Designation | Counting event in the intermediate phase |
| Label | `earq.classe.eventoIntermediaria` |
| Definition | Event that triggers the start of the counting of the retention period in the intermediate phase. |
| Purpose | To support the SIGAD in counting the time the document is retained in the intermediate phase. |
| Obligation | OA |
| Repeatability | Not repeatable |
| Application note | This element is used by the SIGAD together with the element *Retention period in the intermediate phase* to identify the documents that have already reached the set period. |
| Examples | *Events: approval of accounts, term of the contract, the civil servant’s period of service in the institution, conclusion of the case, final and unappealable judgment.* |
| Filling rule | Fill in as set in the retention and disposition schedule.<br>When the event is not specified, transfer is taken as the event that starts the counting of the retention period. |
| Requirement | 1.2.2 |
| Equivalence | -- |

### 3.11 Final disposition

| Designation | Final disposition |
| Label | `earq.classe.destinacao` |
| Definition | Final disposition set for the document: preservation or destruction. |
| Purpose | To support the SIGAD in producing destruction lists and lists for transfer to permanent custody. |
| Obligation | O |
| Repeatability | Not repeatable |
| Application note | -- |
| Examples | -- |
| Filling rule | Fill in as set in the retention and disposition schedule.<br>Allowed values: destruction or preservation. |
| Requirement | 1.2.2 |
| Equivalence | -- |

<!-- p.172 -->

### 3.12 Secrecy associated with the class

| Designation | Secrecy associated with the class |
| Label | `earq.classe.sigilo` |
| Definition | Access restriction on documents, applied generally to the documents of a class. |
| Purpose | To automate the assignment of access restrictions to documents that contain personal or sensitive information, or other information provided for in the legislation in force. |
| Obligation | OA |
| Repeatability | Not repeatable |
| Application note | The access restriction applies to documents that contain personal or sensitive information, or other information provided for in the legislation in force.<br>The value set in this class element should be inherited automatically by the document (document identification element – *Access levels*) at the time of classification.<br>Not to be confused with the assignment of a secrecy classification level (confidential, restricted, secret and top secret) to documents. |
| Examples | *Personal information (in the case of the class Investigation of liability and disciplinary action).* |
| Filling rule | Use the values provided for the document identification element – *Access levels*, except those relating to the assignment of a secrecy classification level (confidential, restricted, secret and top secret). |
| Requirement | 1.1.12 |
| Equivalence | -- |

<!-- p.173 -->

### 3.13 Remarks

| Designation | Remarks |
| Label | `earq.classe.observacao` |
| Definition | Records additional information about the class. |
| Purpose | To record information not otherwise provided for that may be relevant to records management. |
| Obligation | F |
| Repeatability | Not repeatable |
| Application note | -- |
| Examples | *Supplementary information such as: planned conversion of medium, legislation on retention periods.* |
| Filling rule | -- |
| Requirement | 1.2.2 |
| Equivalence | -- |

[^62]: It should be recalled that, for the purposes of this document, a mention of a class refers to all levels of the classification scheme or code: class, subclass, group and subgroup.
