# Atualização do Metabase no Dashboards SP

Guia interno para preparar novas versões do fork, reaplicar as customizações SP e encaminhar a homologação. A cada atualização, o trabalho parte de uma nova tag oficial do upstream. A branch SP nasce da base oficial validada e recebe as mudanças selecionadas em lotes.

## Comece aqui

| Documento | Quando consultar |
| --- | --- |
| [Runbook de atualização](runbook-atualizacao.md) | Fixar a tag e o SHA do upstream, validar a base oficial, montar o inventário e auditar a reaplicação. |
| [Instruções para o agente](INSTRUCOES-AGENTE.md) | Preparar a próxima atualização, automatizar verificações ou retomar uma leva em andamento. |
| [Checklist de smoke e homologação](checklist-smoke-test.md) | Selecionar cenários, preparar dados e perfis, registrar evidências e validar o pacote publicado. |
| [Reaplicação na v65](reaplicacao-saopaulov65.md) | Consultar as decisões, revisões de referência, resultados e pendências de cada lote. |
| [Roteiro de smoke da v65](../smoke-tests/saopaulov65-smoke.md) | Reproduzir os testes por cenário e conferir os aceites e adiamentos. |
| [Revisão de incorporação](reaplicacao-saopaulov65.md#revisão-de-incorporação--v64-para-v65) | Planejar a migração com uma cópia isolada do banco de aplicação. |
| [Fechamento técnico](reaplicacao-saopaulov65.md#fechamento-técnico-local) | Consultar comandos de build, validação do JAR e da imagem, digest e pendências de homologação. |

Para iniciar uma conversa nova, use este pedido como ponto de partida.

> Leia `docs/internal/atualizacao-metabase-sp/INSTRUCOES-AGENTE.md` e o `runbook-atualizacao.md` da mesma pasta. Confira a branch e o checkout e use o registro da versão SP anterior para recuperar o último estado validado. Parta da nova tag oficial do upstream e reaplique SP em lotes sobre a base validada. Registre a revisão de cada referência, as adaptações e a evidência por cenário.

## Referência histórica da v64

Os registros da [EDD-1361](issue-edd-1361.md) e da [EDD-1362](issue-edd-1362.md) preservam o escopo original das issues e documentam o que foi reaproveitado na v65.

A [EDD-1356](issue-edd-1356.md) registra o MVP da automação. O [complemento v2](edd-1356-v2.md) explica a origem das verificações de inventário e de build e como esses aprendizados se aplicam à reaplicação seletiva.

Os links para os demais documentos fixam a revisão `db90651975e`, usada como referência da `saopaulov64`. Os caminhos, comandos de merge e aceites dessa versão descrevem a rodada anterior.

- Processo e lições das primeiras atualizações. [README da v64](https://github.com/bradoctech/metabase/blob/db90651975e5f34589a5da95f3af15973b166ab5/docs/internal/atualizacao-metabase-sp/README.md) · [Instruções originais](https://github.com/bradoctech/metabase/blob/db90651975e5f34589a5da95f3af15973b166ab5/docs/internal/atualizacao-metabase-sp/INSTRUCOES-AGENTE.md)
- Inventário, revisões e comportamentos reaplicados. [Listas históricas](https://github.com/bradoctech/metabase/tree/db90651975e5f34589a5da95f3af15973b166ab5/docs/internal/atualizacao-metabase-sp/lists) · [Reaplicação da v64](https://github.com/bradoctech/metabase/blob/db90651975e5f34589a5da95f3af15973b166ab5/docs/internal/atualizacao-metabase-sp/reaplicacao-saopaulov64.md)
- Critérios de aceite, evidências de pacote e desenho da assinatura. [Smoke da v64](https://github.com/bradoctech/metabase/blob/db90651975e5f34589a5da95f3af15973b166ab5/docs/internal/atualizacao-metabase-sp/smoke-saopaulov64.md) · [Fechamento da v64](https://github.com/bradoctech/metabase/blob/db90651975e5f34589a5da95f3af15973b166ab5/docs/internal/atualizacao-metabase-sp/fechamento-tecnico-saopaulov64.md) · [Assinatura institucional](https://github.com/bradoctech/metabase/blob/db90651975e5f34589a5da95f3af15973b166ab5/docs/internal/atualizacao-metabase-sp/pendencia-assinatura-dashboards-sp.md)
- Auditoria de traduções, política comercial e navegação por perfil. [EDD-1523](https://github.com/bradoctech/metabase/blob/db90651975e5f34589a5da95f3af15973b166ab5/docs/internal/atualizacao-metabase-sp/EDD-1523-auditoria.md)
- Evidências de produto, PDFs, listas por lote e notas da EDD-1355. [Diretório completo da v64](https://github.com/bradoctech/metabase/tree/db90651975e5f34589a5da95f3af15973b166ab5/docs/internal/atualizacao-metabase-sp)

Com a revisão disponível localmente, os mesmos documentos podem ser lidos sem trocar de branch.

```sh
git show db90651975e5f34589a5da95f3af15973b166ab5:docs/internal/atualizacao-metabase-sp/INSTRUCOES-AGENTE.md
```
