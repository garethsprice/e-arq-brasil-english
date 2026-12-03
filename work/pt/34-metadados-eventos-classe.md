<!-- p.173 -->

## 4 Eventos de gerenciamento da classe

Registra os eventos de gerenciamento do plano ou do código de classificação.

Cada evento deve ser registrado pelo seguinte conjunto de elementos de metadados:

1 Identificador do evento

2 Tipo de evento

3 Identificador da classe afetada

4 Data e hora do evento

5 Agente responsável pelo evento

6 Valor anterior do atributo

Os eventos de gerenciamento da classe previstos são:

| EPROC1 | Abertura de classe |
| EPROC2 | Desativação de classe |
| EPROC3 | Reativação de classe |
| EPROC4 | Mudança de nome de classe |
| EPROC5 | Deslocamento de classe |
| EPROC6 | Extinção de classe |
| EPROC7 | Alteração de prazo corrente |
| EPROC8 | Alteração de evento corrente |
| EPROC9 | Alteração de prazo intermediária |
| EPROC10 | Alteração de evento intermediária |
| EPROC11 | Alteração de destinação |
| EPROC12 | Alteração de sigilo associado à classe |

### 4.1 Identificador do evento

| Designação | Identificador do evento |
| Rótulo | `earq.eventoClasse.id` |
| Definição | Identificador do evento de gerenciamento de classe que está sendo registrado no SIGAD. |
| Obrigatoriedade | O |
| Repetibilidade | Não repetível |
| Regra de preenchimento | Deve ser registrado automaticamente pelo SIGAD. |
| Requisito | 1.1.4 / 1.1.5 / 1.1.6 / 1.1.7 / 1.1.8 / 1.2.6 / 1.2.7 / 1.2.8 |
| Equivalência | -- |

<!-- p.175 -->

### 4.2 Tipo de evento

| Designação | Tipo de evento |
| Rótulo | `earq.eventoClasse.tipo` |
| Definição | Identificação do tipo de evento de gerenciamento de classe. |
| Obrigatoriedade | O |
| Repetibilidade | Não repetível |
| Regra de preenchimento | Este elemento poderá assumir os seguintes valores:<br>• Abertura de classe<br>• Desativação de classe<br>• Reativação de classe<br>• Mudança de nome de classe<br>• Deslocamento de classe<br>• Extinção de classe<br>• Alteração de prazo corrente<br>• Alteração de evento corrente<br>• Alteração de prazo intermediária<br>• Alteração de evento intermediária<br>• Alteração de destinação<br>• Alteração de sigilo associado à classe |
| Requisito | 1.1.4 / 1.1.5 / 1.1.6 / 1.1.7 / 1.1.8 / 1.2.6 / 1.2.7 / 1.2.8 |
| Equivalência | -- |

### 4.3 Identificador da classe afetada

| Designação | Identificador da classe afetada |
| Rótulo | `earq.eventoClasse.classeId` |
| Definição | Identificador da classe afetada pelo evento de gerenciamento de classe que está sendo registrado. |
| Obrigatoriedade | O |
| Repetibilidade | Não repetível |
| Regra de preenchimento | O identificador deve ser obtido no elemento *3.1.1 earq.classe.id*. |
| Requisito | 1.1.4 / 1.1.5 / 1.1.6 / 1.1.7 / 1.1.8 / 1.2.6 / 1.2.7 / 1.2.8 |
| Equivalência | -- |

<!-- p.176 -->

### 4.4 Data e hora do evento

| Designação | Data e hora do evento |
| Rótulo | `earq.eventoClasse.dataHora` |
| Definição | Data e hora que o evento foi realizado. |
| Obrigatoriedade | O |
| Repetibilidade | Não repetível |
| Regra de preenchimento | É recomendável seguir o padrão da ISO 8601:2019 – *Data elements and interchange formats — Information interchange — Representation of dates and times.* |
| Requisito | 1.1.4 / 1.1.5 / 1.1.6 / 1.1.7 / 1.1.8 / 1.2.6 / 1.2.7 / 1.2.8 |
| Equivalência | -- |

### 4.5 Agente responsável pelo evento

| Designação | Agente responsável pelo evento |
| Rótulo | `earq.eventoClasse.agenteId` |
| Definição | Identificar o agente responsável pelo evento. |
| Obrigatoriedade | O |
| Repetibilidade | Não repetível |
| Regra de preenchimento | O identificador deve ser obtido no elemento *4.1 identificador do agente*. |
| Requisito | 1.1.4 / 1.1.5 / 1.1.6 / 1.1.7 / 1.1.8 / 1.2.6 / 1.2.7 / 1.2.8 |
| Equivalência | -- |

<!-- p.177 -->

### 4.6 Valor anterior do atributo

| Designação | Valor anterior do atributo |
| Rótulo | `earq.eventoClasse.valorAnterior` |
| Definição | O valor do elemento antes da realização do evento. |
| Objetivo | Possibilitar a recuperação histórica dos conteúdos alterados. |
| Obrigatoriedade | OA |
| Repetibilidade | Não repetível |
| Regra de preenchimento | Antes de realizar a alteração, copiar o valor do elemento específico de *Identificação da classe* que está sendo alterado (earq.classe.nome, earq.classe.codigo, earq.classe.subordinacao, earq.classe.indicadorUso, earq.classe.indicadorAtiva, earq.classe.prazoCorrente, earq.classe.eventoCorrente, earq.classe.prazoIntermediaria, earq.classe.eventoIntermediaria, earq.Classe.destinacao, earq.classe.sigilo, earq.classe.observacao).<br>Obrigatórios para os eventos EGC7, EGC8, EGC9, EGC10, EGC11 e EGC12. |
| Requisito | 1.1.4 / 1.1.5 / 1.1.6 / 1.1.7 / 1.1.8 / 1.2.6 / 1.2.7 / 1.2.8 |
| Equivalência | -- |
