### 1.1 Configuração e administração do plano de classificação no SIGAD

Os requisitos desta seção referem-se às funcionalidades do SIGAD para apoiar a configuração do plano de classificação no SIGAD, ou seja, como criar e manter um plano de classificação em um SIGAD.

{req:1.1.1|O} Um SIGAD tem que incluir e ser compatível com o plano de classificação do órgão ou entidade, com as seguintes informações:[^36]
- identificador da classe;
- nome da classe;
- indicação de classe ativa/inativa.
O plano de classificação dos integrantes do SINAR deve estar de acordo com a legislação e ser aprovado pela instituição arquivística na esfera de competência específica.

{req:1.1.4|O} Um SIGAD tem que registrar a data de abertura de uma nova <!-- p.52 -->classe no respectivo metadado.

{req:4.3.9|AD} É altamente desejável que o SIGAD seja capaz de exibir/reproduzir o conteúdo...

{req:4.3.10|F} Um SIGAD pode possibilitar a definição dos metadados a serem impressos.

<!-- p.123 -->

#### 1.2 Número do documento

| Designação | Número do documento |
| Rótulo | `earq.documento.numero` |
| Definição | Número ou código alfanumérico atribuído ao documento no ato da sua produção. |
| Objetivo | Permitir a identificação precisa de um documento. |
| Aplica-se a | Processo/dossiê: NA – ver elemento 1.5 (Número de protocolo do processo)<br>Volume: NA – ver elemento 1.7 (Número do volume)<br>Documento: OA |
| Repetibilidade | Processo/dossiê: -<br>Volume: -<br>Documento: Não repetível |
| Nota de aplicação | Em geral é uma numeração seriada correspondente a uma espécie documental, tal como memorandos, ofícios, avisos, portarias, ordens de serviço e outros.<br>Pode ser acrescido da data de produção e da sigla do órgão produtor. |
| Exemplos | Mem.119/COAD/DIRHU;<br>Ofício n. 78/2008/GABIN-AN;<br>Aviso 123/2008-SCT-PR. |
| Regra de preenchimento | Deve, preferencialmente, ser gerado de forma automática pelo SIGAD.<br>As instituições devem seguir normas específicas em seu âmbito de atuação ou esfera de competência para geração desse número. |
| Requisito | 2.1.9 |
| Equivalência | -- |

**Classe** \
Primeiro nível hierárquico de um plano de classificação, normalmente seguido dos níveis subclasse, grupo e subgrupo. \
Ver também: Plano de classificação.

```mermaid
flowchart TD
  P["PROCESSO/DOSSIÊ"] --> V1["Volume 1"]
  V1 --> D1["DOC. 1"]
  D1 --> C1["COMPONENTE<br/>DIGITAL a"]
```

[^36]: O campo obrigatoriedade apresenta a seguinte classificação: O – obrigatório; AD – altamente desejável; F – facultativo.
