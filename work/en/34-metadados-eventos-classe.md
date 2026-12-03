<!-- p.173 -->

## 4 Class management events

Records the management events of the classification scheme or code.

Each event should be recorded by the following set of metadata elements:

1 Event identifier

2 Event type

3 Affected class identifier

4 Event date and time

5 Agent responsible for the event

6 Previous attribute value

The class management events provided for are:

| EPROC1 | Class opening |
| EPROC2 | Class deactivation |
| EPROC3 | Class reactivation |
| EPROC4 | Class name change |
| EPROC5 | Class relocation |
| EPROC6 | Class abolition |
| EPROC7 | Change of current-phase period |
| EPROC8 | Change of current-phase event |
| EPROC9 | Change of intermediate-phase period |
| EPROC10 | Change of intermediate-phase event |
| EPROC11 | Change of disposition |
| EPROC12 | Change of secrecy associated with the class |

### 4.1 Event identifier

| Designation | Event identifier |
| Label | `earq.eventoClasse.id` |
| Definition | Identifier of the class management event being recorded in the SIGAD. |
| Obligation | O |
| Repeatability | Not repeatable |
| Filling rule | Should be recorded automatically by the SIGAD. |
| Requirement | 1.1.4 / 1.1.5 / 1.1.6 / 1.1.7 / 1.1.8 / 1.2.6 / 1.2.7 / 1.2.8 |
| Equivalence | -- |

<!-- p.175 -->

### 4.2 Event type

| Designation | Event type |
| Label | `earq.eventoClasse.tipo` |
| Definition | Identification of the type of class management event. |
| Obligation | O |
| Repeatability | Not repeatable |
| Filling rule | This element may take the following values:<br>• Class opening<br>• Class deactivation<br>• Class reactivation<br>• Class name change<br>• Class relocation<br>• Class abolition<br>• Change of current-phase period<br>• Change of current-phase event<br>• Change of intermediate-phase period<br>• Change of intermediate-phase event<br>• Change of disposition<br>• Change of secrecy associated with the class |
| Requirement | 1.1.4 / 1.1.5 / 1.1.6 / 1.1.7 / 1.1.8 / 1.2.6 / 1.2.7 / 1.2.8 |
| Equivalence | -- |

### 4.3 Affected class identifier

| Designation | Affected class identifier |
| Label | `earq.eventoClasse.classeId` |
| Definition | Identifier of the class affected by the class management event being recorded. |
| Obligation | O |
| Repeatability | Not repeatable |
| Filling rule | The identifier should be obtained from element *3.1.1 earq.classe.id*. |
| Requirement | 1.1.4 / 1.1.5 / 1.1.6 / 1.1.7 / 1.1.8 / 1.2.6 / 1.2.7 / 1.2.8 |
| Equivalence | -- |

<!-- p.176 -->

### 4.4 Event date and time

| Designation | Event date and time |
| Label | `earq.eventoClasse.dataHora` |
| Definition | Date and time at which the event took place. |
| Obligation | O |
| Repeatability | Not repeatable |
| Filling rule | It is recommended to follow the ISO 8601:2019 standard – *Data elements and interchange formats — Information interchange — Representation of dates and times.* |
| Requirement | 1.1.4 / 1.1.5 / 1.1.6 / 1.1.7 / 1.1.8 / 1.2.6 / 1.2.7 / 1.2.8 |
| Equivalence | -- |

### 4.5 Agent responsible for the event

| Designation | Agent responsible for the event |
| Label | `earq.eventoClasse.agenteId` |
| Definition | To identify the agent responsible for the event. |
| Obligation | O |
| Repeatability | Not repeatable |
| Filling rule | The identifier should be obtained from element *4.1 agent identifier*. |
| Requirement | 1.1.4 / 1.1.5 / 1.1.6 / 1.1.7 / 1.1.8 / 1.2.6 / 1.2.7 / 1.2.8 |
| Equivalence | -- |

<!-- p.177 -->

### 4.6 Previous attribute value

| Designation | Previous attribute value |
| Label | `earq.eventoClasse.valorAnterior` |
| Definition | The value of the element before the event took place. |
| Purpose | To allow the historical retrieval of altered content. |
| Obligation | OA |
| Repeatability | Not repeatable |
| Filling rule | Before making the change, copy the value of the specific *Class identification* element that is being changed (earq.classe.nome, earq.classe.codigo, earq.classe.subordinacao, earq.classe.indicadorUso, earq.classe.indicadorAtiva, earq.classe.prazoCorrente, earq.classe.eventoCorrente, earq.classe.prazoIntermediaria, earq.classe.eventoIntermediaria, earq.Classe.destinacao, earq.classe.sigilo, earq.classe.observacao).<br>Mandatory for events EGC7, EGC8, EGC9, EGC10, EGC11 and EGC12. |
| Requirement | 1.1.4 / 1.1.5 / 1.1.6 / 1.1.7 / 1.1.8 / 1.2.6 / 1.2.7 / 1.2.8 |
| Equivalence | -- |
