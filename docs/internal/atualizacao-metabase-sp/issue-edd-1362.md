# EDD-1362 — Refatorar tema e marca SP na base atualizada

> Registro histórico trazido da `saopaulov64` na revisão `db90651975e`. [Documento de origem](https://github.com/bradoctech/metabase/blob/db90651975e5f34589a5da95f3af15973b166ab5/docs/internal/atualizacao-metabase-sp/issue-edd-1362.md)

**Status: concluída** (leva atual; cliente único SP). Resumo: [edd-1362.md](https://github.com/bradoctech/metabase/blob/db90651975e5f34589a5da95f3af15973b166ab5/docs/internal/atualizacao-metabase-sp/edd-1362.md) · métricas: [edd-1362-metricas.pdf](https://github.com/bradoctech/metabase/blob/db90651975e5f34589a5da95f3af15973b166ab5/docs/internal/atualizacao-metabase-sp/edd-1362-metricas.pdf).

Relacionados: [estratégia-sequencia.md](https://github.com/bradoctech/metabase/blob/db90651975e5f34589a5da95f3af15973b166ab5/docs/internal/atualizacao-metabase-sp/estrategia-sequencia.md) · [issue-edd-1361.md](./issue-edd-1361.md) · EDD-1355 · EDD-1356

**Adiado / multi-cliente:** renomeação semântica de `--mb-color-sp-*` no core.

**Backlog pós-issue:** 7 erros `tsc` + `tsc` no `build-check` → feitos na revisita `EDD-1356-v2`.

---

## Título

Refatorar tema e marca SP na base atualizada para reduzir conflitos em futuros updates

## Descrição

Após o upgrade, utilizar os conflitos reais encontrados para reduzir o acoplamento das customizações visuais SP ao código core do Metabase.

### Escopo

- Analisar os conflitos/adapters encontrados na EDD-1355.
- Centralizar design tokens SP, incluindo `sp-colors` e correlatos.
- Centralizar defaults de marca, como fonte e logo.
- Criar ou reforçar um ponto de injeção de tema por Mantine theme, CSS variables ou settings.
- Substituir cores/fontes SP hardcoded por tokens/settings nos pontos priorizados.
- Reduzir modificações diretas em arquivos upstream.
- Atualizar manifesto, `restore-ours` e `dual-changed` da EDD-1356.
- Validar login, home, dashboards, charts e datagrid.

### Fora de escopo

Não contempla novas features de produto nem uma reescrita completa do Design System.

### Critérios de aceite

- Quantidade de arquivos `dual-changed` relacionados a tema/marca reduzida em relação ao inventário anterior.
- Métrica antes/depois registrada no manifesto.
- Tokens e defaults SP concentrados em arquivos claramente SP-owned.
- Pontos priorizados deixam de possuir valores SP hardcoded no core.
- EDD-1356 atualizada para refletir a nova classificação.
- Sem regressões visuais críticas nos fluxos priorizados do Trilhas.

### Dependências

- Depende de: EDD-1355.
- Alimenta: futuras execuções da EDD-1356.

---

## Texto sugerido de vínculo nas issues existentes

**EDD-1356**

> Após a 1355, incorporar o relatório de conflitos e, se aplicável, os resultados da EDD-1362 (refatoração de tema pós-update).

## Reaproveitamento na v65

O primeiro lote da v65 reaproveitou a estrutura de isolamento do tema. `sp-colors.ts` e `sp-color-keys.ts` vieram da v64 com o mesmo conteúdo. `sp-theme.ts` foi adaptado à v65 e continua concentrando os valores SP consumidos pelos temas claro e escuro e pela paleta de gráficos. O aceite da v65 cobre login, brasão, Rawline e navegação nos dois temas. As métricas do relatório histórico pertencem à rodada original da EDD-1362. [Módulo de tema da v65](../../../frontend/src/metabase/ui/colors/constants/sp-theme.ts) · [Smoke da fundação](../smoke-tests/saopaulov65-smoke.md#sp65-01--login-sp)
