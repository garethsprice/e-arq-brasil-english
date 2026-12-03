<!-- p.198 -->

## 7 Agente

Os metadados dessa seção identificam os agentes envolvidos na captura e no acesso aos documentos, bem como em todos os eventos de gestão do ciclo de vida, gestão de processos, gerenciamento do plano de classificação e de preservação.

Em geral esses elementos são controlados pelo sistema de controle de acesso utilizado pelo SIGAD. Abaixo são apresentados apenas os elementos básicos de identificação do agente, necessários para representar a relação com os demais metadados.

### 7.1 Identificador do agente

| Designação | Identificador do agente |
| Rótulo | `earq.agente.id` |
| Definição | Código que identifica univocamente o agente no SIGAD. |
| Objetivo | Identificar univocamente o agente no SIGAD. |
| Obrigatoriedade | O |
| Repetibilidade | Não repetível |
| Nota de aplicação | Recomenda-se utilizar o código identificador já utilizado na instituição, tais como o número de matrícula, CPF etc. |
| Exemplos | *999.999.999-99*<br>*65418932* |
| Regra de preenchimento | -- |
| Requisito | 7.2.1 / 7.2.3 |
| Equivalência | -- |

<!-- p.199 -->

### 7.2 Nome do agente

| Designação | Nome do agente |
| Rótulo | `earq.agente.nome` |
| Definição | Nome do agente que interage com o SIGAD. |
| Objetivo | Identificar o nome do agente. |
| Obrigatoriedade | O |
| Repetibilidade | Não repetível |
| Nota de aplicação | Um agente pode ser uma pessoa física, jurídica ou um sistema informatizado. |
| Exemplos | *João da Silva*<br>*Ministério da Educação*<br>*SIAFI* |
| Regra de preenchimento | -- |
| Requisito | 7.2.1 |
| Equivalência | -- |

### 7.3 Status do agente

| Designação | Status do agente |
| Rótulo | `earq.agente.status` |
| Definição | Indicação se o agente está ativo ou inativo. |
| Objetivo | Apoiar o SIGAD para permitir ações somente de agentes ativos. |
| Obrigatoriedade | O |
| Repetibilidade | Não repetível |
| Nota de aplicação | Este metadado refere-se ao status do agente no SIGAD e não à sua situação em outros contextos da organização. |
| Exemplos | -- |
| Regra de preenchimento | Valores previstos: ativo ou inativo. |
| Requisito | -- |
| Equivalência | -- |
