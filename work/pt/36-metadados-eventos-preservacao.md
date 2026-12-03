<!-- p.193 -->

## 6 Eventos de preservação

Estas informações referem-se a eventos de preservação ocorridos com o componente digital. É importante notar que esta listagem mostra os eventos mais importantes de serem registrados. Não se esgotaram as possibilidades; os órgãos e entidades podem incluir outros eventos que julgarem necessários.

Cada evento deve ser registrado pelo seguinte conjunto de elementos de metadados:

1 Identificador do evento

2 Tipo de evento

3 Identificação do componente digital

4 Data e hora do evento

5 Agente responsável pelo evento

6 Resultado do evento

7 Detalhes do evento

Os eventos de preservação previstos são:

### EPRES1 Compressão

Registro da compressão ou descompressão de componentes digitais.

### EPRES2 Decifração

Registro da decifração de componentes digitais criptografados.

### EPRES3 Validação de assinatura digital

Registro da validação da assinatura digital de um documento, no momento da captura, por meio da conferência com o certificado digital.

### EPRES4 Cálculo *hash*

Registro do cálculo *hash* do arquivo, a ser armazenado no elemento de metadado do componente digital *earq.componente.fixidade*, que serve para apoiar a verificação de fixidade ao longo do tempo.

<!-- p.194 -->

### EPRES5 Verificação de fixidade[^72]

Registro da verificação da fixidade do componente digital.

### EPRES6 Migração

Registro de procedimento de migração do componente digital.

### EPRES7 Replicação

Registro de procedimento de replicação do componente digital.

### EPRES8 Verificação de vírus

Registro de verificação de vírus no componente digital.

### EPRES9 Validação

Registro da validação do documento.

### 6.1 Identificador do evento

| Designação | Identificador do evento |
| Rótulo | `earq.ePres.id` |
| Definição | Identificador do evento de preservação que está sendo registrado no SIGAD. |
| Obrigatoriedade | O |
| Repetibilidade | Não repetível |
| Regra de preenchimento | Deve ser registrado automaticamente pelo SIGAD. |
| Requisito | 2.1.4 / 7.5.4 / 7.5.5 / 7.9.3 / 7.9.6 / 7.7.2 / 7.11.1 / 7.11.9/ 7.12.7 / 8.2.6 / 8.3.1/ 8.3.6 / 9.3.1 / 9.3.2 / 9.3.3 / 9.3.4 / 9.3.5 |
| Equivalência | -- |

<!-- p.195 -->

### 6.2 Tipo de evento

| Designação | Tipo de evento |
| Rótulo | `earq.ePres.tipo` |
| Definição | Categoriza o tipo de evento de preservação. |
| Obrigatoriedade | O |
| Repetibilidade | Não repetível |
| Regra de preenchimento | Este elemento poderá assumir, no mínimo, os seguintes valores:<br>• Compressão<br>• Decifração<br>• Validação de assinatura digital<br>• Cálculo *hash*<br>• Verificação de fixidade<br>• Migração<br>• Replicação<br>• Verificação de vírus<br>• Validação |
| Requisito | 2.1.4 / 7.5.4 / 7.5.5 / 7.9.3 / 7.9.6 / 7.7.2 / 7.11.1 / 7.11.9/ 7.12.7 / 8.2.6 / 8.3.1/ 8.3.6 / 9.3.1 / 9.3.2 / 9.3.3 / 9.3.4 / 9.3.5 |
| Equivalência | Premis: eventType |

### 6.3 Componente digital

| Designação | Componente digital |
| Rótulo | `earq.ePres.componenteId` |
| Definição | Identificador do componente digital afetado pelo evento de preservação que está sendo registrado. |
| Obrigatoriedade | O |
| Repetibilidade | Repetível |
| Regra de preenchimento | O código deve ser obtido no metadado *earq.componente.id*. |
| Requisito | 2.1.4 / 7.5.4 / 7.5.5 / 7.9.3 / 7.9.6 / 7.7.2 / 7.11.1 / 7.11.9/ 7.12.7 / 8.2.6 / 8.3.1/ 8.3.6 / 9.3.1 / 9.3.2 / 9.3.3 / 9.3.4 / 9.3.5 |
| Equivalência | Premis: linkingObjectIdentifierValue |

<!-- p.196 -->

### 6.4 Data e hora do evento

| Designação | Data e hora do evento |
| Rótulo | `earq.ePres.dataHora` |
| Definição | Data e hora que o evento foi realizado, ou de seu início. |
| Obrigatoriedade | O |
| Repetibilidade | Não repetível |
| Regra de preenchimento | É recomendável seguir o padrão da ISO 8601:2019 – *Data elements and interchange formats — Information interchange — Representation of dates and times.* |
| Requisito | 2.1.4 / 7.5.4 / 7.5.5 / 7.9.3 / 7.9.6 / 7.7.2 / 7.11.1 / 7.11.9/ 7.12.7 / 8.2.6 / 8.3.1/ 8.3.6 / 9.3.1 / 9.3.2 / 9.3.3 / 9.3.4 / 9.3.5 |
| Equivalência | Premis: eventDateTime |

### 6.5 Agente responsável pelo evento

| Designação | Agente responsável pelo evento |
| Rótulo | `earq.ePres.agenteId` |
| Definição | Agente responsável pelo evento. |
| Obrigatoriedade | O |
| Repetibilidade | Repetível |
| Regra de preenchimento | O identificador deve ser obtido no metadado *earq.agente.id*. |
| Requisito | 2.1.4 / 7.5.4 / 7.5.5 / 7.9.3 / 7.9.6 / 7.7.2 / 7.11.1 / 7.11.9/ 7.12.7 / 8.2.6 / 8.3.1/ 8.3.6 / 9.3.1 / 9.3.2 / 9.3.3 / 9.3.4 / 9.3.5 |
| Equivalência | Premis: linkingAgentIdentifierValue |

<!-- p.197 -->

### 6.6 Resultado do evento

| Designação | Resultado do evento |
| Rótulo | `earq.ePres.Resultado` |
| Definição | Resultado do evento de preservação. |
| Obrigatoriedade | OA |
| Repetibilidade | Repetível |
| Exemplo | *00 [código para registrar que a ação foi completada com sucesso].*<br>*CV-01 [código para registrar que o* checksum *foi validado].* |
| Regra de preenchimento | Recomenda-se o uso de tabela com os resultados possíveis para padronização do preenchimento do elemento de metadado. |
| Requisito | 2.1.4 / 7.5.4 / 7.5.5 / 7.9.3 / 7.9.6 / 7.7.2 / 7.11.1 / 7.11.9/ 7.12.7 / 8.2.6 / 8.3.1/ 8.3.6 / 9.3.1 / 9.3.2 / 9.3.3 / 9.3.4 / 9.3.5 |
| Equivalência | Premis: eventOutcome |

### 6.7 Detalhes do evento

| Designação | Detalhes do evento |
| Rótulo | `earq.ePres.detalhe` |
| Definição | Registro de informações adicionais a respeito do evento de preservação. |
| Nota de aplicação | Pode se registrar a metodologia e/ou tecnologia (*software* e *hardware*) utilizada no evento, bem como eventuais consequências no documento. |
| Obrigatoriedade | F |
| Repetibilidade | Repetível |
| Regra de preenchimento | -- |
| Requisito | 2.1.4 / 7.5.4 / 7.5.5 / 7.9.3 / 7.9.6 / 7.7.2 / 7.11.1 / 7.11.9/ 7.12.7 / 8.2.6 / 8.3.1/ 8.3.6 / 9.3.1 / 9.3.2 / 9.3.3 / 9.3.4 / 9.3.5 |
| Equivalência | Premis:eventDetailInformation |

[^72]: A verificação da fixidade é um evento de preservação que consiste em verificar a integridade da cadeia de bits que constitui um componente digital. É realizada por meio da comparação do resultado do cálculo *hash* com o valor armazenado no metadado *earq.componente.fixidade*. Não confundir com fixidez da forma documental, que diz respeito à manutenção da forma de um documento, ou seja, a garantia de que sua aparência ou apresentação documental permanece a mesma cada vez que o documento é manifestado, ou pode ser alterada segundo regras fixas (i.e., é dotado de variabilidade limitada). É importante notar que a perda da integridade dos bits não implica necessariamente a perda da integridade do documento conceitual, que só se dá quando há alteração na sua forma e conteúdo, de maneira lícita ou ilícita.
