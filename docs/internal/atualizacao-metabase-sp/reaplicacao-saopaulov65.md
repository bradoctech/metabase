# Reaplicação SP na base oficial 65

A `saopaulov65` parte da tag oficial `v0.65.7.4` (`615478ea918`). A primeira leva reaplicou tema, marca, login e navegação e recebeu aceite manual nos cinco cenários. [Smoke da saopaulov65](../smoke-tests/saopaulov65-smoke.md)

## Hook de commit no VS Code

Em 01/12/2026, um commit pelo Source Control do VS Code falhou com `.husky/pre-commit: 1: bun: not found`. O Git aberto pela interface pode receber um `PATH` sem a ativação do Mise, mesmo quando `bun` funciona no terminal integrado.

O [hook de pre-commit](../../../.husky/pre-commit) recupera a solução da `saopaulov64` (`1d144c04c54`). Ele procura o Mise no `PATH` e depois em `$HOME/.local/bin/mise`. Quando o encontra, executa `mise exec -- bun run precommit`, usando a versão de Bun do projeto. Se o Mise estiver ausente, usa o Bun no `PATH`. O `lint-staged` e a verificação de marcadores de bloqueio continuam sendo executados.

Para conferir o caso em que o Mise está instalado em `$HOME/.local/bin/mise`, rode na raiz do checkout.

```sh
sh -n .husky/pre-commit
env PATH=/usr/bin:/bin "$HOME/.local/bin/mise" exec -- bun --version
```

O teste local encontrou o Bun 1.3.14 com esse `PATH`. Em uma cópia temporária dos arquivos em stage, `env PATH=/usr/bin:/bin sh -e .husky/pre-commit` concluiu com código 0 para os 84 arquivos da leva, incluindo o hook. O índice original foi conferido por comparação do diff em stage.

Na próxima atualização, compare `.husky/pre-commit` com o da base oficial e reaplique o trecho de resolução do Mise se o upstream ainda chamar o Bun diretamente. O arquivo já consta em `lists/sp-extra.txt` na referência `saopaulov64`.

## Lote 2 — Home

A home reaplica a saudação com o primeiro nome em destaque, o fundo SP, os cartões de 215 × 315 px e os identificadores de origem em Recentes, Populares e X-ray. A correção EDD-1660 mantém títulos longos em até quatro linhas e mostra o conteúdo completo em tooltip por mouse e teclado. A política SP oculta o card de dicas nessas seções.

A adaptação usa o componente de texto responsivo da v65 e mantém o componente de avatar usado pelo guia de incorporação. O título acessível, a personalização da home, a ilustração personalizada e as condições oficiais que escolhem as seções foram preservados. A ilustração padrão de farol fica oculta na home SP. As regras de redirecionamento e o fluxo de configuração de incorporação continuam cobertos pelos testes oficiais.

No Jest, 21 suítes e 115 testes da home passaram usando os caminhos exatos dos testes no checkout principal. A execução por trecho de caminho também encontrava as suítes da cópia antiga em `.merge-sp/`. Oxlint, Stylelint, formatação e `git diff --check` passaram.

O Rspack compilou a aplicação e o Chromium confirmou os X-rays reais do Sample Database, com Recentes e Populares simulados na sessão de navegador. Em 01/12/2026, o usuário aprovou os cinco cenários manuais, incluindo o reteste de Recentes, Populares e títulos longos com conteúdo elegível no H2 local. [Smoke da home](../smoke-tests/saopaulov65-smoke.md#lote-2--home)
