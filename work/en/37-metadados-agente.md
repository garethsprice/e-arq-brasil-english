<!-- p.198 -->

## 7 Agent

The metadata in this section identify the agents involved in the capture of and access to documents, as well as in all life-cycle management, case-file management, classification scheme management and preservation events.

In general these elements are controlled by the access control system used by the SIGAD. Only the basic agent identification elements, needed to represent the relationship with the other metadata, are presented below.

### 7.1 Agent identifier

| Designation | Agent identifier |
| Label | `earq.agente.id` |
| Definition | Code that uniquely identifies the agent in the SIGAD. |
| Purpose | To identify the agent uniquely in the SIGAD. |
| Obligation | O |
| Repeatability | Not repeatable |
| Application note | It is recommended to use the identifier code already used in the institution, such as the staff registration number, CPF[^tn: *Cadastro de Pessoas Físicas*, the Brazilian individual taxpayer registry number, formatted 999.999.999-99 as in the first example.] etc. |
| Examples | *999.999.999-99*<br>*65418932* |
| Filling rule | -- |
| Requirement | 7.2.1 / 7.2.3 |
| Equivalence | -- |

<!-- p.199 -->

### 7.2 Agent name

| Designation | Agent name |
| Label | `earq.agente.nome` |
| Definition | Name of the agent that interacts with the SIGAD. |
| Purpose | To identify the agent’s name. |
| Obligation | O |
| Repeatability | Not repeatable |
| Application note | An agent may be a natural person, a legal person or a computerised system. |
| Examples | *João da Silva*<br>*Ministério da Educação*<br>*SIAFI*[^tn: *Sistema Integrado de Administração Financeira do Governo Federal*, the Brazilian federal government’s integrated financial administration system; here an example of a computerised system acting as an agent.] |
| Filling rule | -- |
| Requirement | 7.2.1 |
| Equivalence | -- |

### 7.3 Agent status

| Designation | Agent status |
| Label | `earq.agente.status` |
| Definition | Indication of whether the agent is active or inactive. |
| Purpose | To support the SIGAD in allowing actions only by active agents. |
| Obligation | O |
| Repeatability | Not repeatable |
| Application note | This metadata element refers to the agent’s status in the SIGAD and not to its situation in other contexts of the organisation. |
| Examples | -- |
| Filling rule | Expected values: active or inactive. |
| Requirement | -- |
| Equivalence | -- |
