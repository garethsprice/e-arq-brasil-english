<!-- p.165 -->

## 3 Classe

Estas informações referem-se à configuração e à administração do plano ou código de classificação e da tabela de temporalidade e destinação de documentos.

Esses metadados registram as informações descritivas relativas a cada uma das classes do plano ou código de classificação, incluindo a temporalidade e a destinação previstas.

### 3.1 Identificador da classe

| Designação | Identificador da classe |
| Rótulo | `earq.classe.id` |
| Definição | Identificador único atribuído pelo SIGAD à classe no ato de sua criação no sistema. |
| Objetivo | Identificar de forma unívoca a classe para que o SIGAD possa gerenciá-la. |
| Obrigatoriedade | O |
| Repetibilidade | Não repetível |
| Nota de aplicação | Refere-se às classes, subclasses, grupos e subgrupos. |
| Exemplos | -- |
| Regra de preenchimento | Deve, preferencialmente, ser gerado de forma automática pelo SIGAD. |
| Requisito | -- |
| Equivalência | -- |

<!-- p.166 -->

### 3.2 Nome da classe

| Designação | Nome da classe |
| Rótulo | `earq.classe.nome` |
| Definição | Nome de uma divisão de um plano ou de um código de classificação. |
| Objetivo | Registrar a denominação das diversas classes[^62] do plano ou código de classificação adotado. |
| Obrigatoriedade | O |
| Repetibilidade | Não repetível |
| Nota de aplicação | Refere-se às classes, subclasses, grupos e subgrupos. |
| Exemplos | *“Pessoal”, “Recrutamento e seleção”, “Material permanente” e “Compra”.* |
| Regra de preenchimento | Registrar a denominação específica da classe, sem repetir a do nível hierárquico superior. |
| Requisito | 1.1.11 |
| Equivalência | -- |

<!-- p.167 -->

### 3.3 Código da classe

| Designação | Código da classe |
| Rótulo | `earq.classe.codigo` |
| Definição | Código relativo a uma divisão de um plano ou de um código de classificação. |
| Objetivo | Registrar o código atribuído à classe respectiva. |
| Obrigatoriedade | O |
| Repetibilidade | Não repetível |
| Nota de aplicação | Refere-se às classes, subclasses, grupos e subgrupos. |
| Exemplos | *020, 021, 033.1, 033.11* |
| Regra de preenchimento | -- |
| Requisito | 1.1.11 |
| Equivalência | -- |

### 3.4 Subordinação da classe

| Designação | Subordinação da classe |
| Rótulo | `earq.classe.subordinacao` |
| Definição | Subordinação da classe na hierarquia do plano de classificação ou do código de classificação. |
| Objetivo | Recuperar a relação hierárquica das diversas classes de um plano ou código de classificação. |
| Obrigatoriedade | O |
| Repetibilidade | Não repetível |
| Nota de aplicação | A obrigatoriedade não se aplica às classes de primeiro nível. |
| Exemplos | *033 (código hierárquico superior ao 033.1)* |
| Regra de preenchimento | Registrar o código da classe imediatamente superior. |
| Requisito | 1.1.13 |
| Equivalência | -- |

<!-- p.168 -->

### 3.5 Indicação de permissão de uso

| Designação | Indicação de permissão de uso |
| Rótulo | `earq.classe.indicadorUso` |
| Definição | Indicação se a classe pode ser utilizada para classificar documentos ou se é apenas parte da estrutura hierárquica do plano de classificação. |
| Objetivo | Apoiar o SIGAD para restringir o uso apenas das classes autorizadas para classificar documentos. |
| Obrigatoriedade | O |
| Repetibilidade | Não repetível |
| Nota de aplicação | Uma classe sem permissão de uso para classificar não pode ser subordinada a uma classe com permissão de uso. |
| Exemplos | -- |
| Regra de preenchimento | Valores previstos: sim ou não. |
| Requisito | 1.1.12 |
| Equivalência | -- |

### 3.6 Indicação de classe ativa/inativa

| Designação | Indicação de classe ativa/inativa |
| Rótulo | `earq.classe.indicadorAtiva` |
| Definição | Indicação se a classe está ativa ou inativa para uso. |
| Objetivo | Apoiar o SIGAD para restringir o uso apenas das classes ativas na classificação de novos documentos. |
| Obrigatoriedade | O |
| Repetibilidade | Não repetível |
| Nota de aplicação | As classes inativas são aquelas que não são mais utilizadas, mas que não podem ser eliminadas devido ao fato de existirem documentos nela classificados anteriormente. |
| Exemplos | -- |
| Regra de preenchimento | Valores previstos: ativa ou inativa. |
| Requisito | 1.1.4 / 1.1.7 / 1.1.8 |
| Equivalência | -- |

<!-- p.169 -->

### 3.7 Prazo na idade corrente

| Designação | Prazo na idade corrente |
| Rótulo | `earq.classe.prazoCorrente` |
| Definição | Prazo de guarda previsto para a idade corrente. |
| Objetivo | Apoiar o SIGAD na contagem do tempo de guarda do documento na idade corrente. |
| Obrigatoriedade | O |
| Repetibilidade | Não repetível |
| Nota de aplicação | Esse elemento é utilizado pelo SIGAD em conjunto com o elemento *Evento de contagem na idade corrente* para identificar os documentos que já atingiram o prazo previsto. |
| Exemplos | *6 meses, 2 anos, 7 anos.* |
| Regra de preenchimento | Preencher conforme o prazo previsto na tabela de temporalidade e destinação de documentos.<br>No caso do prazo previsto na tabela de temporalidade e destinação de documentos ser “enquanto vigora”, o valor do elemento *Prazo na idade corrente* será 0 (zero), associado ao evento “fim da vigência do documento”. |
| Requisito | 1.2.2 |
| Equivalência | -- |

<!-- p.170 -->

### 3.8 Evento de contagem na idade corrente

| Designação | Evento de contagem na idade corrente |
| Rótulo | `earq.classe.eventoCorrente` |
| Definição | Evento que dispara o início da contagem do prazo de guarda na idade corrente. |
| Objetivo | Apoiar o SIGAD na contagem do tempo de guarda do documento na idade corrente. |
| Obrigatoriedade | OA |
| Repetibilidade | Não repetível |
| Nota de aplicação | Esse elemento é utilizado pelo SIGAD em conjunto com o elemento *Prazo na idade corrente* para identificar os documentos que já atingiram o prazo previsto. |
| Exemplos | *Eventos: aprovação de contas, fim da vigência do documento, permanência do servidor público na instituição, conclusão do caso, trânsito em julgado.* |
| Regra de preenchimento | Preencher conforme previsto na tabela de temporalidade e destinação de documentos.<br>Quando o evento não for especificado, considera-se o arquivamento como evento de início da contagem do prazo de guarda. |
| Requisito | 1.2.2 |
| Equivalência | -- |

### 3.9 Prazo na idade intermediária

| Designação | Prazo na idade intermediária |
| Rótulo | `earq.classe.prazoIntermediaria` |
| Definição | Prazo de guarda previsto para a idade intermediária. |
| Objetivo | Apoiar o SIGAD na contagem do tempo de guarda do documento na idade intermediária. |
| Obrigatoriedade | OA |
| Repetibilidade | Não repetível |
| Nota de aplicação | Esse elemento é utilizado pelo SIGAD em conjunto com o elemento *Evento de contagem na idade intermediária* para identificar os documentos que já atingiram o prazo previsto. |
| Exemplos | *6 meses, 2 anos, 7 anos.* |
| Regra de preenchimento | Preencher conforme o prazo previsto na tabela de temporalidade e destinação de documentos. |
| Requisito | 1.2.2 |
| Equivalência | -- |

<!-- p.171 -->

### 3.10 Evento de contagem na idade intermediária

| Designação | Evento de contagem na idade intermediária |
| Rótulo | `earq.classe.eventoIntermediaria` |
| Definição | Evento que dispara o início da contagem do prazo de guarda na idade intermediária. |
| Objetivo | Apoiar o SIGAD na contagem do tempo de guarda do documento na idade intermediária. |
| Obrigatoriedade | OA |
| Repetibilidade | Não repetível |
| Nota de aplicação | Esse elemento é utilizado pelo SIGAD em conjunto com o elemento *Prazo na idade intermediária* para identificar os documentos que já atingiram o prazo previsto. |
| Exemplos | *Eventos: aprovação de contas, vigência do contrato, permanência do servidor público na instituição, conclusão do caso, trânsito em julgado.* |
| Regra de preenchimento | Preencher conforme previsto na tabela de temporalidade e destinação de documentos.<br>Quando o evento não for especificado, considera-se a transferência como evento de início da contagem do prazo de guarda. |
| Requisito | 1.2.2 |
| Equivalência | -- |

### 3.11 Destinação final

| Designação | Destinação final |
| Rótulo | `earq.classe.destinacao` |
| Definição | Destinação final prevista para o documento: preservação ou eliminação. |
| Objetivo | Apoiar o SIGAD na produção das listagens de eliminação e de recolhimento. |
| Obrigatoriedade | O |
| Repetibilidade | Não repetível |
| Nota de aplicação | -- |
| Exemplos | -- |
| Regra de preenchimento | Preencher conforme previsto na tabela de temporalidade e destinação de documentos.<br>Valores previstos: eliminação ou preservação. |
| Requisito | 1.2.2 |
| Equivalência | -- |

<!-- p.172 -->

### 3.12 Sigilo associado à classe

| Designação | Sigilo associado à classe |
| Rótulo | `earq.classe.sigilo` |
| Definição | Restrição de acesso aos documentos, aplicada de forma geral aos documentos de uma classe. |
| Objetivo | Automatizar a atribuição de restrição de acesso a documentos que possuam informação pessoal, sensível e outras previstas em legislação vigente. |
| Obrigatoriedade | OA |
| Repetibilidade | Não repetível |
| Nota de aplicação | Aplica-se a restrição de acesso aos documentos que possuam informação pessoal, sensível e outras previstas em legislação vigente.<br>O valor previsto nesse elemento da classe deve ser herdado automaticamente pelo documento (elemento de identificação do documento – *Níveis de acesso*) no momento da classificação.<br>Não confundir com a atribuição de grau de sigilo (confidencial, reservado, secreto e ultrassecreto) a documentos. |
| Exemplos | *Informação pessoal (no caso da classe Apuração de responsabilidade e ação disciplinar).* |
| Regra de preenchimento | Utilizar os valores previstos para o elemento de identificação do documento – *Níveis de acesso*, excetuando-se os relativos à atribuição de grau de sigilo (confidencial, reservado, secreto e ultrassecreto). |
| Requisito | 1.1.12 |
| Equivalência | -- |

<!-- p.173 -->

### 3.13 Observação

| Designação | Observação |
| Rótulo | `earq.classe.observacao` |
| Definição | Registra informações adicionais sobre a classe. |
| Objetivo | Registrar informações não previstas que podem ser relevantes para a gestão de documentos. |
| Obrigatoriedade | F |
| Repetibilidade | Não repetível |
| Nota de aplicação | -- |
| Exemplos | *Informações complementares tais como: previsão de conversão de suporte, legislação sobre os prazos de guarda.* |
| Regra de preenchimento | -- |
| Requisito | 1.2.2 |
| Equivalência | -- |

[^62]: Recorda-se que para fins deste documento a menção à classe refere-se a todos os níveis do plano ou código de classificação: classe, subclasse, grupo e subgrupo.
