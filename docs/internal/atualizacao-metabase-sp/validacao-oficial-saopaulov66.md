# EDD-1946 — Validação da base oficial v66

Esta rodada segue a validação do pacote oficial usada na EDD-1717. O JAR OSS publicado executa o backend e serve os assets do frontend. A worktree oficial está em `.merge-sp/metabase-66-oficial/checkout`. Os artefatos de teste ficam no diretório pai, ignorado pelo Git.

## Referências

| Referência | Revisão |
| --- | --- |
| `v0.66.4.4` e `metabase-66-oficial` | `3214d2b8376aa3231db045a3cb2a6ac15990606f` |
| `saopaulov65` e `origin/saopaulov65` | `0e478db0f3f2dc5ec9ae9d4c34638dabb45e4ecb` |
| `v0.65.7.4` e `metabase-65-oficial` | `615478ea918fa1488412a846f0380609d7f3d54b` |

O filtro de versões numéricas descartou aliases `.x` e pré-releases. A tag estável mais recente foi `v0.66.4.4`. A diferença em relação à `v0.66.4.3` inclui filtros de esquema no Athena, consultas de notebook no Metabot, mudanças de documentação e retirada de credenciais Slack das propriedades de sessão. A série 66.4 inclui a correção para migrações longas em MySQL. [Notas da v66](https://www.metabase.com/releases/metabase-66) · [Changelog da série 66](https://www.metabase.com/changelog/66#metabase-664) · [Comparação dos patches](https://github.com/metabase/metabase/compare/v0.66.4.3...v0.66.4.4)

A atualização do fork por SSH retornou `Permission denied (publickey)`. A atualização via HTTPS público confirmou o SHA da revisão local. A URL de `origin` segue usando SSH.

## Comandos

```bash
git status -sb
git worktree list
git remote -v
git ls-remote --tags --refs upstream 'refs/tags/v0.66.*' |
  awk '$2 ~ /^refs\/tags\/v0\.66\.[0-9]+(\.[0-9]+)?$/' | sort -k2,2V | tail -1
GIT_CONFIG_NOSYSTEM=1 GIT_CONFIG_GLOBAL=/dev/null GIT_TERMINAL_PROMPT=0 \
  git fetch --no-tags https://github.com/bradoctech/metabase.git \
  refs/heads/saopaulov65:refs/remotes/origin/saopaulov65
git fetch --no-tags upstream refs/tags/v0.66.4.4:refs/tags/v0.66.4.4
git worktree add -b metabase-66-oficial \
  .merge-sp/metabase-66-oficial/checkout refs/tags/v0.66.4.4
git rev-parse 'refs/tags/v0.66.4.4^{commit}' metabase-66-oficial origin/saopaulov65

cd .merge-sp/metabase-66-oficial
curl -fSLsS --retry 2 --max-time 300 \
  https://downloads.metabase.com/v0.66.4.4/metabase.jar -o metabase.jar.part
mv metabase.jar.part metabase.jar
unzip -p metabase.jar version.properties
sha256sum metabase.jar > jar.sha256

mkdir -p -m 700 appdb plugins
env -i PATH=/usr/bin:/bin LANG=C.UTF-8 \
  MB_DB_TYPE=h2 MB_DB_FILE="$PWD/appdb/trial-02" \
  MB_JETTY_HOST=127.0.0.1 MB_JETTY_PORT=3664 MB_PLUGINS_DIR="$PWD/plugins" \
  MB_ANON_TRACKING_ENABLED=false MB_CHECK_FOR_UPDATES=false \
  MB_LOAD_SAMPLE_CONTENT=true \
  "$HOME/.local/share/mise/installs/java/temurin-25/bin/java" \
  -Xmx2048m -XX:ActiveProcessorCount=2 -jar "$PWD/metabase.jar" > backend.log 2>&1

# Em outro terminal, na mesma pasta, após a inicialização.
curl --noproxy '*' -fsS http://127.0.0.1:3664/api/health > health.json
set -o pipefail
MB66_CHROMIUM="$HOME/.cache/ms-playwright/chromium_headless_shell-1234/chrome-headless-shell-linux64/chrome-headless-shell" \
  node smoke.cjs 2>&1 | tee smoke.log
```

O script usa o Playwright da validação local anterior e gera a senha de teste em memória. O JAR retornou `tag=v0.66.4.4`, `hash=3214d2b` e `date=2026-12-31`. SHA-256 `34b6c101112b607ffd8745477eb6dd7901abc40558c625f6544a7eeadbba9042`.

## Smoke oficial

Na primeira tentativa, o backend confirmou HTTP 200 em `POST /api/setup`. A automação esperou a requisição na etapa final do assistente, como na v65, e expirou. Na v66 o primeiro **Next** envia a requisição ao concluir o cadastro do administrador. O script passou a verificar a resposta nesse passo e a repetição usa um H2 novo. Evidências da primeira tentativa em `smoke-tentativa-01.log` e `backend-tentativa-01.log`.

A repetição validou os cinco cenários no Chromium com o JAR oficial.

| ID | Cenário | Resultado |
| --- | --- | --- |
| V66-01 | Inicialização | OK. O Liquibase executou 2.412 changesets no H2 novo. O log registrou `Metabase Initialization COMPLETE` e `GET /api/health` retornou HTTP 200 com `{"status":"ok"}`. |
| V66-02 | Assistente e login | OK. O assistente foi concluído com o Sample Database. O login foi feito após limpar os cookies. `POST /api/setup` e `POST /api/session` retornaram HTTP 200. |
| V66-03 | Home e sidebar | OK. A Home renderizou e a sidebar exibiu Home, Our analytics e Trash. Captura `home.png`. |
| V66-04 | Lixeira | OK. O link Trash abriu `/trash`, com a lista renderizada. `GET /api/collection/trash` e `GET /api/collection/1/items` retornaram HTTP 200. Captura `trash.png`. |
| V66-05 | Pergunta de exemplo | OK. **New → Question → Sample Database → Orders → Visualize** renderizou a coluna Subtotal. `POST /api/dataset` retornou HTTP 202 com status `completed` e 2.000 linhas. Captura `question.png`. |

O script concluiu as verificações de página sem exceções JavaScript e sem respostas HTTP 5xx da API durante a sessão do navegador. Antes da prontidão, a sondagem retornou HTTP 503. O backend registrou uma falha do job de sugestões do Metabot por ausência de provedor LLM e um `Broken pipe` durante a navegação entre o assistente e o login. O login subsequente retornou HTTP 200.

A sessão de shell reportou código 1 após imprimir o resultado dos cinco cenários. O motivo do código de saída ficou sem confirmação. Uma checagem independente confirmou os cinco resultados em `smoke.log`, as respostas no log do backend, a presença das três capturas e o encerramento normal do Metabase após SIGTERM. As duas worktrees ficaram limpas.

Aceite da base oficial registrado na EDD-1946 após a apresentação do smoke automatizado. O aceite autorizou a criação da branch `saopaulov66` a partir de `metabase-66-oficial`. Os cinco cenários foram exercitados pela automação. A execução automatizada cobre o JAR publicado com H2 novo. Build a partir do checkout, migração de um banco v65 e homologação do pacote SP ficam para as etapas seguintes.

