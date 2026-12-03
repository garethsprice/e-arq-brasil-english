<!-- p.156 -->

## 2 Eventos de gestão

Estas informações referem-se às informações relacionadas ao controle do ciclo de vida e aos procedimentos de protocolo para controle dos documentos, avulsos e processos.

### 2.1 Eventos de gestão do ciclo de vida

Registra os eventos de captura, movimentação e controle do ciclo de vida do documento e processo/dossiê. Cada evento deve ser registrado pelo seguinte conjunto de elementos de metadados:

1. Identificador do evento

2. Tipo de evento

3. Identificador do processo/dossiê

4. Identificador do documento

5. Identificador do lote

6. Data e hora do evento

7. Agente responsável pelo evento

8. Detalhe do evento

Os eventos de gestão do ciclo de vida previstos são:

#### ECV1. Captura

Descreve a captura do documento.

#### ECV2. Transferência – Envio

Registro do envio de transferência de documentos.

Registrar no elemento *Detalhe do evento* informações complementares, tais como: método utilizado para o envio, localização, suporte, número do termo de transferência.

Deve ser feito um registro para cada lote transferido.

#### ECV3. Transferência – Recebimento

Registro do recebimento da transferência de documentos.

Registrar no elemento *Detalhe do evento* informações complementares, tais como: localização, suporte, identificador do ECV2 correspondente.

Deve ser feito um registro para cada lote transferido.

#### ECV4. Recolhimento – Envio

Registro do envio de recolhimento de documentos.

Registrar no elemento *Detalhe do evento* informações complementares, tais como: método utilizado para o envio, localização, suporte, número do termo de recolhimento.

#### ECV5. Eliminação

Registro do procedimento de eliminação.

Registrar no elemento *Detalhe do evento* informações complementares, tais como: tipo de procedimento (fragmentação, desmagnetização, doação etc.), número do termo de eliminação, número do edital.

Nota: a eliminação é precedida por uma avaliação, feita fora do sistema e que subsidia a decisão de eliminação.

<!-- p.157 -->

#### ECV6. Restrição de acesso

Registro do procedimento de classificação de sigilo e de marcação de outras hipóteses de sigilo e restrição de acesso.

Quanto à classificação de sigilo, registrar no elemento *Detalhe do evento* informações complementares, tais como: grau de sigilo, fundamentação legal, data prevista para desclassificação.

Quanto às demais hipóteses de sigilo, registrar no elemento *Detalhe do evento* informações complementares, tais como: tipo de restrição de acesso (informação pessoal, bancária, fiscal, propriedade industrial), previsão de prazo para cessação da restrição (quando for o caso), justificativa.

#### ECV7. Alteração da restrição de acesso

Registro do procedimento de alteração da restrição de acesso, que pode ser a remoção da restrição ou a reclassificação (no caso da classificação de sigilo).

Quanto à desclassificação ou reclassificação de sigilo, registrar no elemento *Detalhe do evento* informações complementares, tais como: grau de sigilo, nova data prevista para desclassificação, motivação.

Quanto à retirada das demais hipóteses de sigilo, registrar no elemento *Detalhe do evento* informações complementares, tais como: tipo de restrição de acesso (informação pessoal, bancária, fiscal, propriedade industrial), justificativa.

#### 2.1.1 Identificador do evento

| Designação | Identificador do evento |
| Rótulo | `earq.eventoCv.id` |
| Definição | Identificador do evento de ciclo de vida que está sendo registrado no SIGAD. |
| Obrigatoriedade | O |
| Repetibilidade | Não repetível |
| Regra de preenchimento | Deve ser registrado automaticamente pelo SIGAD. |
| Requisito | 2.1.4 / 7.5.4 / 7.5.5 / 7.9.3 / 7.9.6 / 7.7.2 / 7.11.1 / 7.11.9/ 7.12.7 / 8.2.6 / 8.3.1/ 8.3.6 / 9.3.1 / 9.3.2 / 9.3.3 / 9.3.4 / 9.3.5 |
| Equivalência | -- |

<!-- p.158 -->

#### 2.1.2 Tipo de evento

| Designação | Tipo de evento |
| Rótulo | `earq.eventoCv.tipo` |
| Definição | Identificação do tipo de evento de gestão do ciclo de vida. |
| Obrigatoriedade | O |
| Repetibilidade | Não repetível |
| Regra de preenchimento | Este elemento poderá assumir os seguintes valores:<br>• Captura<br>• Transferência – Envio<br>• Transferência – Recebimento<br>• Recolhimento – Envio<br>• Eliminação<br>• Atribuição de restrição de acesso<br>• Desclassificação de Sigilo<br>• Reclassificação de Sigilo |
| Requisito | 2.1.4 / 7.5.4 / 7.5.5 / 7.9.3 / 7.9.6 / 7.7.2 / 7.11.1 / 7.11.9/ 7.12.7 / 8.2.6 / 8.3.1/ 8.3.6 / 9.3.1 / 9.3.2 / 9.3.3 / 9.3.4 / 9.3.5 |
| Equivalência | -- |

#### 2.1.3 Identificador do processo/dossiê

| Designação | Identificador do processo/dossiê |
| Rótulo | `earq.eventoCv.processoId` |
| Definição | Identificador do processo/dossiê que está sendo afetado pelo evento. |
| Obrigatoriedade | OA |
| Repetibilidade | Repetível |
| Regra de preenchimento | O código deve ser obtido no metadado *1.4 identificador do processo/dossiê*. |
| Requisito | 2.1.4 / 7.5.4 / 7.5.5 / 7.9.3 / 7.9.6 / 7.7.2 / 7.11.1 / 7.11.9/ 7.12.7 / 8.2.6 / 8.3.1/ 8.3.6 / 9.3.1 / 9.3.2 / 9.3.3 / 9.3.4 / 9.3.5 |
| Equivalência | -- |

<!-- p.159 -->

#### 2.1.4 Identificador do documento

| Designação | Identificador do documento |
| Rótulo | `earq.eventoCv.documentoId` |
| Definição | Identificador do documento. |
| Obrigatoriedade | O |
| Repetibilidade | Repetível |
| Regra de preenchimento | O código deve ser obtido no metadado *1.1 identificador do documento*.<br>Obrigatório para eventos de transferência (ECV4 e ECV5), para identificar os documentos transferidos. |
| Requisito | 2.1.4 / 7.5.4 / 7.5.5 / 7.9.3 / 7.9.6 / 7.7.2 / 7.11.1 / 7.11.9/ 7.12.7 / 8.2.6 / 8.3.1/ 8.3.6 / 9.3.1 / 9.3.2 / 9.3.3 / 9.3.4 / 9.3.5 |
| Equivalência | -- |

#### 2.1.5 Identificador do lote

| Designação | Identificador do lote |
| Rótulo | `earq.eventoCv.loteId` |
| Definição | Identificador do lote que está sendo afetado pelo evento. |
| Obrigatoriedade | O |
| Repetibilidade | Não repetível |
| Regra de preenchimento | O código pode ser gerado automaticamente no evento Transferência-envio, Transferência-recebimento, Recolhimento e Eliminação. |
| Requisito | 2.1.4 / 7.5.4 / 7.5.5 / 7.9.3 / 7.9.6 / 7.7.2 / 7.11.1 / 7.11.9/ 7.12.7 / 8.2.6 / 8.3.1/ 8.3.6 / 9.3.1 / 9.3.2 / 9.3.3 / 9.3.4 / 9.3.5 |
| Equivalência | -- |

<!-- p.160 -->

#### 2.1.6 Data e hora do evento

| Designação | Data e hora do evento |
| Rótulo | `earq.eventoCv.dataHora` |
| Definição | Data e hora que o evento foi realizado. |
| Obrigatoriedade | O |
| Repetibilidade | Não repetível |
| Regra de preenchimento | É recomendável seguir o padrão da ISO 8601:2019 – *Data elements and interchange formats — Information interchange — Representation of dates and times.* |
| Requisito | 2.1.4 / 7.5.4 / 7.5.5 / 7.9.3 / 7.9.6 / 7.7.2 / 7.11.1 / 7.11.9/ 7.12.7 / 8.2.6 / 8.3.1/ 8.3.6 / 9.3.1 / 9.3.2 / 9.3.3 / 9.3.4 / 9.3.5 |
| Equivalência | -- |

#### 2.1.7 Agente responsável pelo evento

| Designação | Agente responsável pelo evento |
| Rótulo | `earq.eventoCv.agenteId` |
| Definição | Agente responsável pela realização do evento.<br>Captura: responsável pela captura<br>Transferência – envio: responsável pelo envio dos documentos para guarda intermediária<br>Transferência – recebimento: responsável pelo recebimento dos documentos para guarda intermediária<br>Recolhimento – envio: responsável pelo envio dos documentos para guarda permanente<br>Eliminação: responsável pela eliminação dos documentos<br>Restrição de acesso: responsável pela restrição de acesso<br>Alteração da restrição de acesso: responsável pela restrição de acesso |
| Obrigatoriedade | O |
| Repetibilidade | Não repetível |
| Regra de preenchimento | O código deve ser obtido no metadado *4.2 identificador do agente*. |
| Requisito | 2.1.4 / 7.5.4 / 7.5.5 / 7.9.3 / 7.9.6 / 7.7.2 / 7.11.1 / 7.11.9/ 7.12.7 / 8.2.6 / 8.3.1/ 8.3.6 / 9.3.1 / 9.3.2 / 9.3.3 / 9.3.4 / 9.3.5 |
| Equivalência | -- |

<!-- p.161 -->

#### 2.1.8 Detalhes do evento

| Designação | Detalhes do evento |
| Rótulo | `earq.eventoCv.detalhe` |
| Definição | Registro de informações adicionais a respeito do evento de gestão do ciclo de vida. |
| Obrigatoriedade | OA |
| Repetibilidade | Não repetível |
| Regra de preenchimento | Podem ser registradas informações tais como identificador do método de transferência; termo de transferência; identificador do termo de recolhimento; identificador do edital; fundamentação legal da classificação; motivação da desclassificação; justificativas; suporte; localização. |
| Requisito | 2.1.4 / 7.5.4 / 7.5.5 / 7.9.3 / 7.9.6 / 7.7.2 / 7.11.1 / 7.11.9/ 7.12.7 / 8.2.6 / 8.3.1/ 8.3.6 / 9.3.1 / 9.3.2 / 9.3.3 / 9.3.4 / 9.3.5 |
| Equivalência | -- |

### 2.2 Eventos de gestão do processo/dossiê

Registra os eventos relacionados aos procedimentos de protocolo realizados com os processos. Inclui também abertura, encerramento e reabertura de dossiês. Cada evento deve ser registrado pelo seguinte conjunto de elementos de metadados:

1 Identificador do evento

2 Tipo de evento

3 Identificador do processo/dossiê

4 Identificador do volume

5 Data e hora do evento

6 Agente responsável pelo evento

7 Identificador do documento

Os eventos de gestão de processo previstos são:

| EPROC1 | Abertura de volume/processo/dossiê |
| EPROC2 | Encerramento de volume/processo/dossiê |
| EPROC3 | Reabertura processo/dossiê |
| EPROC4 | Juntada anexação |
| EPROC5 | Juntada apensação |
| EPROC6 | Desapensação |
| EPROC7 | Desentranhamento |
| EPROC8 | Desmembramento |
| EPROC9 | Tramitação – Envio |
| EPROC10 | Tramitação – Recebimento |

<!-- p.162 -->

#### 2.2.1 Identificador do evento

| Designação | Identificador do evento |
| Rótulo | `earq.eventoCv.id` |
| Definição | Identificador do evento de gestão de processo que está sendo registrado no SIGAD. |
| Obrigatoriedade | O |
| Repetibilidade | Não repetível |
| Regra de preenchimento | Deve ser registrado automaticamente pelo SIGAD. |
| Requisito | 2.1.4 / 7.5.4 / 7.5.5 / 7.9.3 / 7.9.6 / 7.7.2 / 7.11.1 / 7.11.9/ 7.12.7 / 8.2.6 / 8.3.1/ 8.3.6 / 9.3.1 / 9.3.2 / 9.3.3 / 9.3.4 / 9.3.5 |
| Equivalência | -- |

#### 2.2.2 Tipo de evento

| Designação | Tipo de evento |
| Rótulo | `earq.eventoProc.tipo` |
| Definição | Identificação do evento de gestão do processo. |
| Obrigatoriedade | O |
| Repetibilidade | Não repetível |
| Regra de preenchimento | Este elemento poderá assumir os seguintes valores:<br>EPROC1. Abertura de volume/processo/dossiê<br>EPROC2. Encerramento de volume/processo/dossiê<br>EPROC3. Reabertura processo/dossiê<br>EPROC4. Juntada anexação<br>EPROC5. Juntada apensação<br>EPROC6. Desapensação<br>EPROC7. Desentranhamento<br>EPROC8. Desmembramento<br>EPROC9. Tramitação – Envio<br>EPROC10. Tramitação – Recebimento |
| Requisito | 2.1.4 / 7.5.4 / 7.5.5 / 7.9.3 / 7.9.6 / 7.7.2 / 7.11.1 / 7.11.9/ 7.12.7 / 8.2.6 / 8.3.1/ 8.3.6 / 9.3.1 / 9.3.2 / 9.3.3 / 9.3.4 / 9.3.5 |
| Equivalência | -- |

<!-- p.163 -->

#### 2.2.3 Identificador do processo/dossiê

| Designação | Identificador do processo/dossiê |
| Rótulo | `earq.eventoProc.processoId` |
| Definição | Identificador do processo. |
| Repetibilidade | Não repetível |
| Obrigatoriedade | O |
| Regra de preenchimento | O código deve ser obtido no metadado *1.4 identificador do processo/dossiê*. |
| Requisito | 2.1.4 / 7.5.4 / 7.5.5 / 7.9.3 / 7.9.6 / 7.7.2 / 7.11.1 / 7.11.9/ 7.12.7 / 8.2.6 / 8.3.1/ 8.3.6 / 9.3.1 / 9.3.2 / 9.3.3 / 9.3.4 / 9.3.5 |
| Equivalência | -- |

#### 2.2.4 Identificador do volume

| Designação | Identificador do volume |
| Rótulo | `earq.eventoProc.volumeId` |
| Definição | Identificador do volume. |
| Repetibilidade | Não repetível |
| Obrigatoriedade | OA |
| Regra de preenchimento | O código deve ser obtido no metadado *1.7 número do volume*.<br>Esse metadado só deve ser registrado nos eventos de abertura e encerramento de volume. |
| Requisito | 2.1.4 / 7.5.4 / 7.5.5 / 7.9.3 / 7.9.6 / 7.7.2 / 7.11.1 / 7.11.9/ 7.12.7 / 8.2.6 / 8.3.1/ 8.3.6 / 9.3.1 / 9.3.2 / 9.3.3 / 9.3.4 / 9.3.5 |
| Equivalência | -- |

<!-- p.164 -->

#### 2.2.5 Data e hora do evento

| Designação | Data e hora do evento |
| Rótulo | `earq.eventoProc.dataHora` |
| Definição | Data e hora que o evento foi realizado. |
| Obrigatoriedade | O |
| Repetibilidade | Não repetível |
| Regra de preenchimento | É recomendável seguir o padrão da ISO 8601:2019 – *Data elements and interchange formats — Information interchange — Representation of dates and times.* |
| Requisito | 2.1.4 / 7.5.4 / 7.5.5 / 7.9.3 / 7.9.6 / 7.7.2 / 7.11.1 / 7.11.9/ 7.12.7 / 8.2.6 / 8.3.1/ 8.3.6 / 9.3.1 / 9.3.2 / 9.3.3 / 9.3.4 / 9.3.5 |
| Equivalência | -- |

#### 2.2.6 Agente responsável pelo evento

| Designação | Agente responsável pelo evento |
| Rótulo | `earq.eventoProc.agenteId` |
| Definição | Agente responsável pela realização do evento. |
| Obrigatoriedade | OA |
| Repetibilidade | Não repetível |
| Regra de preenchimento | O código deve ser obtido no metadado *4.2 identificador do agente*. |
| Requisito | 2.1.4 / 7.5.4 / 7.5.5 / 7.9.3 / 7.9.6 / 7.7.2 / 7.11.1 / 7.11.9/ 7.12.7 / 8.2.6 / 8.3.1/ 8.3.6 / 9.3.1 / 9.3.2 / 9.3.3 / 9.3.4 / 9.3.5 |
| Equivalência | -- |

<!-- p.165 -->

#### 2.2.7 Identificador do documento

| Designação | Identificador do documento |
| Rótulo | `earq.eventoProc.DocId` |
| Definição | Identificador do documento. |
| Obrigatoriedade | OA |
| Repetibilidade | Repetível |
| Regra de preenchimento | Obrigatório para o evento EPROC7 para registrar os documentos que foram desentranhados. |
| Requisito | 2.1.4 / 7.5.4 / 7.5.5 / 7.9.3 / 7.9.6 / 7.7.2 / 7.11.1 / 7.11.9/ 7.12.7 / 8.2.6 / 8.3.1/ 8.3.6 / 9.3.1 / 9.3.2 / 9.3.3 / 9.3.4 / 9.3.5 |
| Equivalência | -- |
