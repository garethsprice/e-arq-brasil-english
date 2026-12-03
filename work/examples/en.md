### 1.1 Configuring and administering the classification scheme in the SIGAD

The requirements in this section concern the SIGAD functionality that supports configuring the classification scheme in the SIGAD, that is, how to create and maintain a classification scheme in a SIGAD.

{req:1.1.1|O} A SIGAD must include, and be compatible with, the classification scheme of the body or entity, with the following information:[^36]
- class identifier;
- class name;
- indication of whether the class is active/inactive.
The classification scheme of the members of SINAR should comply with the legislation and be approved by the archival institution in the specific sphere of competence.

{req:1.1.4|O} A SIGAD must record the opening date of a new <!-- p.52 -->class in the corresponding metadata element.

{req:4.3.9|AD} It is highly desirable that the SIGAD be able to display/play back the content...

{req:4.3.10|F} A SIGAD may allow the metadata to be printed to be defined.

<!-- p.123 -->

#### 1.2 Document number

| Designation | Document number |
| Label | `earq.documento.numero` |
| Definition | Number or alphanumeric code assigned to the document when it is created. |
| Purpose | To allow a document to be identified precisely. |
| Applies to | Case file/dossier: NA – see element 1.5 (Case file registry number)<br>Volume: NA – see element 1.7 (Volume number)<br>Document: OA |
| Repeatability | Case file/dossier: -<br>Volume: -<br>Document: Not repeatable |
| Application note | It is generally a serial number corresponding to a documentary species, such as memoranda, official letters, notices, ordinances, service orders and others.<br>It may be supplemented with the date of creation and the acronym of the creating body. |
| Examples | Mem.119/COAD/DIRHU;<br>Ofício n. 78/2008/GABIN-AN;<br>Aviso 123/2008-SCT-PR. |
| Filling rule | Should preferably be generated automatically by the SIGAD.<br>Institutions should follow the specific rules within their field of action or sphere of competence for generating this number. |
| Requirement | 2.1.9 |
| Equivalence | -- |

**Class** \
First hierarchical level of a classification scheme, normally followed by the subclass, group and subgroup levels. \
See also: Classification scheme.

```mermaid
flowchart TD
  P["CASE FILE/DOSSIER"] --> V1["Volume 1"]
  V1 --> D1["DOC. 1"]
  D1 --> C1["DIGITAL<br/>COMPONENT a"]
```

[^36]: The obligation field uses the following classification: O – mandatory; AD – highly desirable; F – optional.
