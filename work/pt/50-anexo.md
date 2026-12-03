<!-- p.220 -->

## Anexo

### Modelo de Entidades e Relacionamentos do e-ARQ Brasil

O Modelo de Entidades e Relacionamentos (MER) tem por objetivo orientar a estruturação do banco de dados na implementação de um Sistema Informatizado de Gestão Arquivística de Documentos (SIGAD). O MER é um modelo conceitual e, como tal, é uma abstração da realidade de acordo com o e-ARQ Brasil. Como todo modelo conceitual, não trata de todos os aspectos da implementação, como o armazenamento dos componentes digitais, mas pode ser utilizado para apoiar a comunicação, o aprendizado e a análise de determinados aspectos relevantes da gestão arquivística de documentos.

O diagrama a seguir apresenta as entidades e relacionamentos mais significativos para a implementação de um SIGAD, sem esgotar todas as possibilidades.

<!-- p.221 -->

```mermaid
erDiagram
  "PlanoDeClassificação" {
    string EarqPlanoDeClassificacaoId PK
  }
  Classe {
    string EarqClasseId PK
    string EarqClasseNome
    string EarqTipoDeClasseId
    string EarqClassePrazoCorrente
    string EarqClasseDestinacao
    string EarqPlanoDeClassificacaoId FK
    string EarqClasseCodigo
    string EarqClasseIndicadorUso
    string EarqClasseSubordinante FK
    string EarqClasseIndicadorAtiva
    string EarqClassePrazoIntermediaria
  }
  ProcessoDossie {
    string EarqProcessoDossieId PK
    string EarqProcessoProtocolo
    string EarqProcessoMeio
    string DcTitle
    string DcDescription
    string DcSubject
    string EarqProcessoDossieAutor
    string EarqProcessoDossieDestinatario
    string DcRelation
    string EarqNivelDeAcessoId FK
    string EarqProcessoDossiePrevisaoDesclassificacao
    string DcDate
    string EarqClasseId FK
    string EarqProcessoDossieLocalizacao
  }
  NivelDeAcesso {
    string EarqNivelDeAcessoId PK
    string EarqNivelDeAcessoTipo
  }
  Volume {
    string EarqVolumeId PK
    string EarqVolumeNumero
    string EarqProcessoDossieId FK
  }
  DocumentoArquivistico {
    string EarqDocumentoId PK
    string EarqDocumentoNumero
    string EarqDocumentoProtocolo
    string EarqProcessoDossieId
    string EarqVolumeId FK
    string EarqDocumentoMeio
    string EarqDocumentoStatus
    string EarqDocumentoVersao
    string DcTitle
    string DcDescription
    string DcSubject
    string EarqDocumentoAutor
    string EarqDocumentoDestinatario
    string EarqDocumentoOriginador
    string EarqDocumentoRedator
    string EarqDocumentoInteressado
    string EarqDocumentoGenero
    string EarqDocumentoEspecie
    string EarqDocumentoTipo
    string EarqDocumentoIdioma
    string EarqDocumentoFolhaNum
    string EarqDocumentoSequencia
    string EarqDocumentoAnexo
    string DcRelation
    string EarqDocumentoPrevisaoDesclassificacao
    string DcDate
    string EarqClasseId FK
    string EarqDocumentoDestinacao
    string EarqDocumentoPrazoDeGuarda
    string EarqDocumentoLocalizacao
    string EarqNivelDeAcessoId FK
    string EarqDocumentoIndicacaoAnotacao
    string EarqDocumentoSetorExecucao
  }
  DocumentoRelationDocumento {
    string EarqDocumentoIdRelationSource PK, FK
    string EarqDocumentIdRelationTarget PK, FK
    string RelationQualifier PK
  }
  ComponenteComponente {
    string ComponenteEarqComponenteId FK
    string EarqComponenteIdRelacionado FK
    string EarqComponenteComponenteTipoRelacao
  }
  Componente {
    string EarqComponenteId PK
    string EarqComponenteNomeOriginal
    string EarqComponenteTamanho
    string EarqComponenteSoftwareCriacao
    string EarqComponenteNivelComposicao
    string EarqComponenteInibidor
    string EarqComponenteFormato
    string EarqComponenteLocalizacao
    string EarqComponenteSuporte
    string EarqComponenteSW
    string EarqComponenteHW
    string EarqComponenteOutrasDependencias
    string EarqComponenteFixidade
    string EarqComponenteAssinaturaDigital
    string DocumentoArquivisticoEarqDocumentoId FK
  }
  EarqEventoProc {
    string EarqEventoProcId PK
    string TipoDeEventoId FK
    string EarqProcessoDossieId FK
    string EarqDocumentoId FK
    string EarqVolumeId FK
    string EarqEventoProcDataHora
    string EarqAgenteId FK
  }
  EarqEventoPreservacao {
    string EarqEPresEventoId PK
    string TipoDeEventoId FK
    string EarqAgenteId FK
    string EarqComponenteId FK
    string EarqEPresDataHora
    string EarqEPresResultado
    string EarqEPresDetalhe
  }
  TipoDeEvento {
    string TipoDeEventoId PK
    string TipoDeEventoNome
  }
  EarqEventoCv {
    string EarqEventoCvId PK
    string TipoDeEventoId FK
    string EarqProcessoDossieId FK
    string EarqDocumentoId FK
    string EarqEventoCvLoteId
    string EarqEventoCvDataHora
    string EarqEventoCvDetalhe
    string EarqAgenteId FK
  }
  Agente {
    string EarqAgenteId PK
    string EarqAgenteNome
    string EarqAgenteStatus
  }
  EarqEventoClasse {
    string EarqEventoClasseId PK
    string TipoDeEventoTipoDeEventoId FK
    string AgenteEarqAgenteId FK
    string ClasseEarqClasseId FK
    string EarqEventoClasseDataHora
    string EarqEventoClasseDetalhe
  }
  "PlanoDeClassificação" ||..o{ Classe : ""
  Classe ||..o{ Classe : ""
  Classe ||..o{ ProcessoDossie : ""
  Classe ||..o{ DocumentoArquivistico : ""
  Classe ||..o{ EarqEventoClasse : ""
  NivelDeAcesso ||..o{ ProcessoDossie : ""
  NivelDeAcesso ||..o{ DocumentoArquivistico : ""
  ProcessoDossie ||..|{ Volume : ""
  ProcessoDossie ||..o{ EarqEventoProc : ""
  ProcessoDossie |o..o{ EarqEventoCv : ""
  Volume |o..|{ DocumentoArquivistico : ""
  Volume ||..o{ EarqEventoProc : ""
  DocumentoArquivistico ||--o{ DocumentoRelationDocumento : ""
  DocumentoArquivistico ||--o{ DocumentoRelationDocumento : ""
  DocumentoArquivistico ||..|{ Componente : ""
  DocumentoArquivistico ||..o{ EarqEventoProc : ""
  DocumentoArquivistico |o..o{ EarqEventoCv : ""
  Componente ||..o{ ComponenteComponente : ""
  Componente ||..o{ ComponenteComponente : ""
  Componente ||..o{ EarqEventoPreservacao : ""
  TipoDeEvento ||..o{ EarqEventoProc : ""
  TipoDeEvento ||..o{ EarqEventoCv : ""
  TipoDeEvento ||..o{ EarqEventoClasse : ""
  TipoDeEvento ||..o{ EarqEventoPreservacao : ""
  Agente ||..o{ EarqEventoProc : ""
  Agente ||..o{ EarqEventoCv : ""
  Agente ||..o{ EarqEventoClasse : ""
  Agente ||..o{ EarqEventoPreservacao : ""
```
