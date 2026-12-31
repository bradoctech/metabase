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

## Lote 3 — Dashboards

Os cards com fundo recebem a sombra SP, raio de 8 px e borda zero. Texto e cabeçalho com fundo oculto ficam sem sombra nos estados cobertos pela v64. A legenda do título usa peso 600 e o espaçamento do contêiner de gráfico com legenda passa a 8 px dentro do dashboard. Na pergunta, o contêiner conserva os 14 px oficiais.

Os cabeçalhos salvo e automático recuperam a referência ao logo do Governo de São Paulo por URL relativa à instância, com o logo ocultado pelo estilo SP. Os menus, controles de foco, indicador de histórico, abas com borda de ponta a ponta e fluxo de edição da v65 continuam disponíveis.

No Jest, passaram 27 suítes e 271 testes de cards, cabeçalhos, menus, edição, X-ray e geometria da legenda. Oxlint, Stylelint, formatação e `git diff --check` passaram.

O dashboard **Smoke Dashboard V65** contém uma pizza, um escalar com descrição e um texto sem fundo no H2 isolado. Os cinco cenários (DS65-01 a DS65-05) receberam aceite manual local em 01/12/2026. [Smoke dos dashboards](../smoke-tests/saopaulov65-smoke.md#lote-3--dashboards)

## Lote 4 — Tabelas

O DataGrid recupera o congelamento de colunas por sessão, o destaque sincronizado de linha ao passar o mouse e a marcação por clique. O cálculo oficial de largura mantém o limite de 90% para colunas fixadas e inclui as colunas auxiliares. O rodapé volta a 50 px. As duas ações de congelamento são traduzidas em pt-BR. Na v65, o cabeçalho recebe seu nome acessível a partir do conteúdo da coluna e o botão de congelamento expõe seu próprio nome e estado. Isso preserva a identificação do cabeçalho nos testes de ordenação da tabela em dashboard.

No Jest, passaram 10 suítes e 93 testes de DataGrid, visualização de tabela e exploração de registros. Oxlint, Stylelint, formatação e `git diff --check` passaram. O script `mise exec -- ./bin/i18n/build-translation-resources` regenerou os catálogos locais, incluindo as duas traduções.

Foram criadas duas perguntas de Orders e o dashboard **Smoke Tabelas V65** no H2 isolado. Os cinco cenários (DG65-01 a DG65-05) receberam aceite manual local em 01/12/2026, incluindo a exploração de registros e a tabela no dashboard. [Smoke de tabelas](../smoke-tests/saopaulov65-smoke.md#lote-4--tabelas)

## Lote 5 — Filtros em cascata no editor de perguntas

O seletor reaplica a cascata entre filtros irmãos do mesmo estágio para operadores suportados de texto, número e booleano com valores. Ao editar um filtro ou trocar sua coluna, o editor retira esse filtro do contexto e conserva os demais. As sugestões exibidas correspondem às restrições e ao texto da busca atuais.

Com filtros irmãos elegíveis, o frontend usa `POST /api/field/:id/filtered-values`. A rota verifica a permissão de consulta do campo alvo e usa a implementação de filtros vinculados da v65 para listar ou pesquisar valores. Uma busca composta só por espaços usa a listagem. Os GETs existentes continuam atendendo o seletor quando não há restrições. A cascata desta leva atua no editor de perguntas e nos seletores de coluna que o reutilizam. Os filtros vinculados de dashboard conservam a configuração própria.

A conversão cobre filtros com valores e deixa de fora datas, coordenadas, condições de nulo e expressões compostas. Relações entre tabelas dependem das FKs presentes nos metadados. [Smoke de filtros em cascata](../smoke-tests/saopaulov65-smoke.md#lote-5--filtros-em-cascata-no-editor-de-perguntas)

Passaram 22 suítes e 426 testes Jest, incluindo os pickers e a extração das restrições. O reteste focado passou em 3 suítes e 97 testes. O runner Clojure executou os três testes HTTP em H2 em memória e porta efêmera, com 16 asserções e sem falhas. Oxlint, Oxfmt, cljfmt e `git diff --check` passaram.

A checagem global de tipos foi interrompida por pressão de memória antes de produzir um resultado. As portas do frontend e do backend ficaram livres para o smoke manual.

O usuário confirmou o aceite manual local em 02/12/2026 para FC65-01 a FC65-05, incluindo troca da coluna durante a edição e limpeza da busca. Os cenários adicionais de homologação continuam registrados no roteiro.

## Lote 6 — Valores nulos em tabelas e indicadores

A Tabela mostra zero quando a linha existe e a coluna é numérica. Uma célula textual nula ou com tipo desconhecido permanece vazia. A cópia formatada usa o valor original. A visualização Número também mostra zero para uma linha nula de tipo desconhecido, como nos dois exemplos de SUM aceitos na v64, e exibe **Sem resultados** quando a consulta volta sem linhas. O clique no Número mantém o valor original.

A Tendência usa zero para pontos nulos da métrica numérica em sua série de cálculo e preserva a ausência de pontos. Reconstruir a série de cálculo sem alterar a série recebida mantém os nulos nas respostas da API. A seletividade por tipo e por visualização preserva a regra das colunas textuais e booleanas.

No SQLite, metadados de expressões nulas reportadas pelo JDBC como `NUMERIC` genérico sem tabela de origem podem ser inferidos pelas linhas seguintes. A anotação de consultas nativas preenche somente colunas cujo tipo está ausente ou é desconhecido e conserva os metadados das colunas já tipadas. A adaptação também preserva o dimensionamento de texto introduzido pela v65 no Número.

O usuário confirmou o aceite manual local em 02/12/2026 para NU65-01 a NU65-05, incluindo a exportação CSV. Dashboard com filtros, recarga com usuário comum, KPIs e drivers do banco real seguem sem validação específica. [Smoke de nulos](../smoke-tests/saopaulov65-smoke.md#lote-6--valores-nulos-em-tabelas-e-indicadores)

Passaram 27 suítes e 570 testes Jest. O reteste do Número passou com 30 testes, incluindo preservação do valor nulo no evento de clique. O runner Clojure passou em seis testes do driver e da anotação, com 29 asserções. Oxlint, Oxfmt, cljfmt e `git diff --check` passaram.

## Lote 7 — Eixos e tooltips dos gráficos

Categorias textuais recebem Title Case com conectores em português e são abreviadas após dez caracteres. Datas e números preservam a capitalização do formato configurado. Nos eixos de dimensão cartesianos e no BoxPlot, o tooltip nativo do ECharts usa o valor ou o índice do rótulo dentro do eixo, exibindo o texto completo mesmo quando há prefixos iguais. Os eixos métricos mantêm sua formatação.

No gráfico horizontal, a aplicação usa tooltip flutuante com os tokens de contraste do tema. O componente compartilhado usa o mesmo texto para medir e desenhar os rótulos, preserva o limite de largura e fornece o título SVG completo na renderização estática. A abreviação fica restrita ao rótulo do eixo, e os handlers e a série de dados usam os valores originais.

Passaram 98 suítes e 1.004 testes Jest, com um ignorado pela suíte. Uma execução ampliada encontrou três divergências em `viz-core/lib/settings/series.unit.spec.ts`: a suíte espera cores da paleta oficial, enquanto o código já usa os tokens SP da fundação. A repetição de eixos, tooltips, Visualizer e renderização estática foi executada sem essa suíte. Oxlint, Oxfmt e `git diff --check` passaram. A checagem global de tipos e o build de produção permanecem pendentes. [Smoke de eixos e tooltips](../smoke-tests/saopaulov65-smoke.md#lote-7--eixos-e-tooltips-dos-gráficos)

O usuário confirmou o aceite manual local em 02/12/2026 para AX65-01 a AX65-05. A exportação recebeu aceite no escopo exercitado, com formatos testados não discriminados.

## Lote 8 — Paleta SP nos gráficos e no Visualizer

Os seletores de séries, fatias, faixas do Número, formatação condicional sólida, bases dos mapas e série cartesiana **Outros** usam as 30 posições da paleta SP. A ordem e os tons repetidos seguem a v64. Os campos do Visualizer reutilizam o seletor de cores dos gráficos. Os gradientes semânticos da Tabela e os algoritmos de escala dos mapas mantêm seu comportamento.

Uma escolha SP é armazenada como cor fixa. Configurações existentes com referências `accent` continuam resolvendo pelo tema. A composição das configurações do dashboard descarta a referência herdada quando o card sobrescreve explicitamente a cor com um hexadecimal sem nome. Se o card alterar apenas o título ou outro atributo, a referência herdada é preservada. O estado próprio de uma visualização salva pelo Visualizer permanece associado ao card.

Os três testes de cores de séries sinalizados na leva de eixos e um teste de memoização de Pizza ainda usavam valores oficiais. As expectativas agora usam as cores da fundação SP, com as mesmas verificações de resolução de cor e memoização. A checagem global de tipos e o build de produção permanecem pendentes. [Smoke da paleta SP](../smoke-tests/saopaulov65-smoke.md#lote-8--paleta-sp-nos-gráficos-e-no-visualizer)

Em 03/12/2026, passaram 62 suítes Jest e 585 testes, com um ignorado pela suíte. A regressão incluiu os seletores, a serialização de uma cor fixa no card, as referências herdadas, o Visualizer e a renderização estática. Oxlint, Oxfmt e `git diff --check` passaram.

O usuário aprovou PA65-01 a PA65-09 em 03/12/2026 no escopo exercitado. A pergunta foi editada pelo menu do card e a cor local pelo Visualizer em modo de edição do dashboard, conforme o fluxo da v65 para Barra. O usuário confirmou exportações PNG e PDF. A série cartesiana **Outros** ficou sem confirmação específica. A revisão de incorporação é a frente seguinte.

## Revisão de incorporação — v64 para v65

A revisão usa a tag oficial `v0.65.7.4` e o checkout `saopaulov65` após o lote de paletas. Os caminhos de configuração e validação no backend de incorporação conferidos seguem a base oficial. A revisão da implantação depende das flags efetivas e das incorporações usadas no ambiente de destino. Os manifestos SP de implantação com esses valores não estavam disponíveis no checkout.

Em 03/12/2026, o usuário confirmou Saturno como ambiente interno de testes da v64, no prefixo `/dashboards/`. A tela **Sobre** mostra `v0.64.1-SAOPAULO`, data de build `2026-11-28` e hash `db90651`. O hash corresponde ao commit `db90651975e5f34589a5da95f3af15973b166ab5` da `saopaulov64`. [Ambiente Saturno](https://dev.saturno.aisolutions.tec.br/dashboards/)

No Saturno, a captura mostra incorporações de convidado desabilitadas. O usuário relatou compartilhamento público habilitado com listas vazias. O inventário não identificou um embed ativo para comparar nesse ambiente. A tela da v64 oculta a lista de embeds publicados quando a opção de convidado está desligada, portanto o cadastro histórico de embeds segue sem confirmação. O estado das flags de deploy e o tipo do banco de aplicação também seguem sem confirmação. A busca local encontrou somente os bancos de teste da v65, e o usuário informou que ainda não foi preparada uma cópia da v64.

O ambiente do cliente é acessível à equipe via VDI. O levantamento do Saturno cobre apenas o ambiente interno. As configurações e integrações efetivamente usadas pelo cliente precisam ser verificadas em sua homologação. A revisão de código e o inventário interno permitem seguir com as outras customizações enquanto a validação de migração aguarda uma cópia isolada.

| Configuração observada | Comportamento na v65 | Conferência antes da homologação |
| --- | --- | --- |
| `MB_ENABLE_EMBEDDING_SIMPLE` ou `MB_ENABLE_EMBEDDING_STATIC`, sem configuração explícita de modular | A v65 usa o valor efetivo das duas opções antigas como fallback. Uma delas habilitada mantém o modo modular habilitado. | Conferir o efeito na cópia da v64 com a mesma configuração inicial. |
| `MB_ENABLE_EMBEDDING_MODULAR` junto de `MB_ENABLE_EMBEDDING`, `MB_ENABLE_EMBEDDING_SIMPLE` ou `MB_ENABLE_EMBEDDING_STATIC` | O backend recusa a inicialização, inclusive se uma variável conflitante estiver definida como `false`. | Ao adotar a nova flag, retirar as variáveis que ela substitui da configuração de teste. |
| `MB_ENABLE_EMBEDDING` atualmente em uso | A flag antiga pode propagar o valor para SDK, full-app e estática na inicialização. | Ao desmembrá-la, conferir a necessidade de modular, SDK React e full-app separadamente, de acordo com as integrações ativas. |
| `MB_ENABLE_EMBEDDING_SDK` e `MB_ENABLE_EMBEDDING_INTERACTIVE` | São opções independentes e podem coexistir com `MB_ENABLE_EMBEDDING_MODULAR`. | Conferir permissões, SSO e origens dos modos em uso. Para origens, a variável antiga `MB_EMBEDDING_APP_ORIGIN` conflita com as opções específicas `MB_EMBEDDING_APP_ORIGINS_SDK` e `MB_EMBEDDING_APP_ORIGINS_INTERACTIVE`. |
| Configuração explícita de modular em ambiente ou na aplicação | O valor explícito prevalece sobre o fallback legado, respeitando a precedência normal das configurações. | Comparar o valor efetivo no ambiente de teste e o resultado de abrir as incorporações. |
| Links públicos | Os endpoints de inventário público usam a opção de compartilhamento público. | Inventariar e testar separadamente quando houver link público em uso. |

A lista de perguntas e dashboards publicados permanece acessível ao administrador mesmo com incorporação modular desligada. A abertura para o visitante é uma verificação distinta. A validação em cópia isolada deve preservar as referências dos recursos, as configurações de parâmetros e a chave usada para assinar os embeds durante a comparação. A cópia deve usar a configuração de rede, autenticação e integrações prevista para o ambiente isolado.

**Dados para fechar a revisão:** fonte de configuração da implantação e estados das flags de incorporação, modos efetivamente usados, quantidade de perguntas e dashboards publicados por modo e disponibilidade de uma cópia do banco de aplicação v64 com o mesmo engine. O inventário pode usar IDs ou títulos internos, sem registrar chaves, cookies, JWTs ou URLs assinadas.

O [roteiro de validação](../smoke-tests/saopaulov65-smoke.md#revisão-de-incorporação) separa inventário, inicialização com configuração legada, troca para a flag modular e abertura a partir das aplicações hospedeiras. A execução depende da cópia isolada e fica pendente até ela estar disponível.

Em 03/12/2026, a regressão do frontend passou com 157 testes em 26 suítes, incluindo o Hub de incorporação, seus controles de Segurança e os componentes de perguntas e dashboards públicos ou incorporados. O backend passou com 22 testes e 139 asserções em H2 em memória e porta efêmera. A cobertura inclui o fallback legado, o conflito de flags, a listagem de publicações, os tipos de embed legado e guest e a execução autorizada ou bloqueada de uma consulta de dashboard incorporado.

## Lote 9 — Traduções pt-BR e política SP

Os catálogos foram mesclados por `msgctxt` e `msgid` a partir da revisão `175c377fbad` da v64. O catálogo pt-BR recebeu 129 entradas, sete correções de tradução e referências frontend em 50 entradas já existentes. A tradução de **Compartilhar** usa o contexto introduzido pela v65. O aviso da Lixeira traduz a frase inteira para **Esta coleção está no lixo.** As opções dos drivers localizam o texto apresentado e preservam os campos, identificadores e valores técnicos submetidos pelo formulário.

A ajuda integrada do PostgreSQL usa o documento pt-BR para esse locale. A adaptação inclui as mudanças da documentação da v65 sobre conexão de escrita e ações de dados. Foram confirmadas as 174 mensagens de conexão no JSON pt-BR gerado por `mise exec -- ./bin/i18n/build-translation-resources`. O relatório global de i18n manteve 195 ocorrências. A ocorrência de pt-BR em uma mensagem de cláusulas com índice de placeholder é preexistente.

A política SP volta a controlar a apresentação de ofertas, menu Licença e ajuda externa, com os gates oficiais de acesso e licença preservados. A adaptação usa o Hub de incorporação da v65. Abas que só exibem ofertas ficam ocultas e o acesso direto a elas leva à Segurança. As opções efetivamente habilitadas, a configuração de convidado e os passos do assistente continuam disponíveis.

Validação local em 03/12/2026. A regressão direcionada acumulou 133 suítes Jest aprovadas após os retestes. Oxlint, Oxfmt e `git diff --check` passaram. Os dois grupos do smoke tiveram aceite para os fluxos exercitados. O segundo confirmou os redirecionamentos para Geral e as telas de Uploads, Ajuda, incorporação e introdução. A cobertura de SMTP, drivers ausentes, cadastro de GeoJSON, rótulo Compartilhar e coleção arquivada está discriminada no roteiro.

O retorno de TS65-08 identificou textos em inglês da interface nova de incorporação. Foram adicionadas 11 entradas ao catálogo, incluindo o nome **Central de incorporação**, os textos de **Primeiros passos** e os rótulos de **Segurança**. O build de traduções passou e as 11 entradas foram conferidas no JSON gerado de pt-BR. O usuário aprovou o reteste manual em 03/12/2026. A checagem global de tipos e o build de produção seguem pendentes.

A marca e as rotas do Data Studio, Monitor e transformações compõem a próxima leva. A migração da incorporação com cópia isolada do banco e validação do ambiente do cliente permanece registrada na revisão de incorporação. [Roteiro do lote 9](../smoke-tests/saopaulov65-smoke.md#lote-9--traduções-pt-br-e-política-sp)

## Lote 10 — Estúdio de dados, Monitor e transformações

Referências SP da v64 `175c377fbad` e `86f0b39624f`. O Estúdio de dados e o Monitor usam o brasão e o destaque da navegação SP. O Monitor conserva o ícone da área no cabeçalho expandido. Os grupos laterais sem atalhos disponíveis são omitidos. No seletor de áreas, as ações locais de ajuda e diagnóstico continuam disponíveis sob a política SP de links externos.

No Estúdio de dados, páginas exclusivamente comerciais retornam ao Guia. No Monitor, o seletor de áreas e a rota inicial consultam a mesma decisão de acesso. Quando o diagnóstico de dependências está habilitado e autorizado, ele é a entrada. Sem esse diagnóstico, o usuário com acesso às ferramentas vai para Tarefas. Um analista com acesso somente ao diagnóstico de conteúdo pode entrar por ele, introduzido na v65. As rotas comerciais de diagnósticos, sessões, chaves de API, perguntas com erro e estatísticas de uso de IA voltam à entrada disponível quando alcançadas por um perfil autorizado. Os guards de cada área continuam aplicando as permissões.

Transformações de instalação local mantêm as telas de ativação, de conexão necessária e de trabalho. A entrada de contratação em hospedagem retorna ao Guia sob a política SP. Criação por SQL continua disponível. Python, biblioteca e inspeção exigem a funcionalidade correspondente para aparecer. Nas rotas EE de oferta, atalhos diretos indisponíveis retornam à lista ou à definição da transformação. Recursos com licença ativa continuam seguindo o plugin e as permissões oficiais.

Validação automatizada em 03/12/2026. Passaram 30 suítes e 380 testes na regressão direcionada, contando os resultados finais após os retestes. Oxlint, Oxfmt e `git diff --check` passaram. A checagem global de tipos e o build de produção seguem pendentes.

Em 04/12/2026, o usuário aprovou EM65-01 a EM65-05 no escopo local, incluindo o reteste de **Ações de dados**. O Monitor abriu o detalhe da tarefa `classify-tables` do Sample Database com status **Sucesso**, JSON e registros. A tela de transformações mostrou a opção de ativação e o aviso de banco incompatível. O usuário adiou EM65-06 e EM65-07 para homologação. EM65-08 ficou sem validação completa dos recursos licenciados. O [roteiro do lote 10](../smoke-tests/saopaulov65-smoke.md#lote-10--estúdio-de-dados-monitor-e-transformações) registra a cobertura e os pré-requisitos de homologação.

## Lote 11 — Assinatura institucional

A referência da v64 é `a6408e29293` para os renderizadores e `d04e23af775` para o ajuste do painel de prévia. A reaplicação usa o brasão já distribuído pelo Dashboards SP e conserva as condições de visibilidade da v65 para incorporação e exportação.

- A prévia, o rodapé público e o rodapé incorporado usam **Desenvolvido por**, brasão e nome em texto. O painel de configuração pode reduzir o iframe para acomodar a assinatura. O iframe da aplicação hospedeira conserva seu mínimo original.
- PNG, cópia de gráfico e PDF no navegador usam **Feito com** e o brasão. Exportações com menos de 200 px de largura mantêm brasão e nome. O PDF do navegador remove a anotação externa na área de assinatura.
- O PDF do servidor desenha o brasão em vetor e o nome em texto selecionável. O mesmo renderer atende anexos de assinaturas. Os corpos HTML de assinatura e alerta usam a imagem incorporada via CID. O Slack usa o arquivo do brasão nos blocos de assinatura e mantém o texto quando o upload da imagem falha.
- A marca de cada fluxo respeita os controles existentes de branding. Links legítimos do conteúdo e do dashboard continuam disponíveis quando permitidos.

A regressão de frontend passou com 18 suítes e 135 testes. No backend, 63 dos 64 testes de PDF, e-mail e Slack passaram, incluindo as verificações de assinatura. O teste `render-body-prometheus-metric-test` parou ao abrir a porta efêmera do Prometheus, bloqueada pelo sandbox. Oxlint, Oxfmt, Stylelint, cljfmt e `git diff --check` passaram.

O [roteiro do lote 11](../smoke-tests/saopaulov65-smoke.md#lote-11--assinatura-institucional) separa PDFs do navegador e do servidor, incorporações e canais. Envio real por e-mail e Slack, incorporação em uma aplicação hospedeira e o build de produção ficam para as etapas correspondentes.

AS65-06 e AS65-07 foram marcados como não exercitados localmente e podem ser validados em homologação. O usuário aprovou AS65-08 em 06/12/2026 para o dashboard 2 incorporado como convidado em página hospedeira local, em largura normal e estreita. A ocultação da marca e a implantação com prefixo de caminho ficaram sem confirmação. A prévia de incorporação no próprio Metabase foi aprovada em AS65-01.

Em 06/12/2026, o usuário aprovou AS65-01 a AS65-05. A compilação de `static-viz`, que estava ausente no checkout local, recuperou a maioria dos cards do PDF do servidor. As duas falhas restantes, por estouro de pilha, foram resolvidas no ambiente de desenvolvimento reiniciando o backend com `-J-Xss8m`. A inspeção visual e a extração de texto do PDF final do dashboard 2 confirmaram a renderização dos cards afetados e a assinatura sem links nas duas páginas. A necessidade dessa opção com o build de produção segue pendente de verificação.

## Lote 12 — Contraste em Permissões por grupo (EDD-1659)

A correção de `d148aec823e` da v64 foi portada para o módulo CSS da tabela compartilhada de permissões na v65. O link para o banco usa o token de texto principal do tema. A Central de incorporação continua usando seu token de marca para esses links. O aceite visual em ambos os temas e na Central consta no [roteiro do lote 12](../smoke-tests/saopaulov65-smoke.md#lote-12--contraste-em-permissões-por-grupo-edd-1659).

Passaram 19 testes em 5 suítes de permissões e rotas da Central de incorporação. Oxlint, Oxfmt, Stylelint e `git diff --check` passaram. Em 07/12/2026, o usuário aprovou EP65-01 a EP65-03, incluindo o contraste nos temas claro e escuro e a navegação na Central de incorporação.

## Fechamento técnico local

A revisão de referência desta rodada é `6a08e266fa48c82026288b333caed08f9fb72637`, sobre a tag oficial `v0.65.7.4` (`615478ea918fa1488412a846f0380609d7f3d54b`). O build OSS usa a identificação `v0.65.7.4-SAOPAULO`. Os logs e artefatos locais ficam em `.merge-sp/metabase-65-oficial/fechamento-2026-12-07/`.

Em 07/12/2026, passaram a compilação ClojureScript de produção, a geração de versão, idiomas e licenças, os builds do frontend e de `static-viz` e o empacotamento OSS. A inspeção do JAR e o comando `version` confirmaram `v0.65.7.4-SAOPAULO` e `6a08e26`. O JAR de 966.873.895 bytes tem SHA-256 `003b2027e65c49180e813efa5e342aca4cbaaac4d15fc5b1e5db04525fa022e1`. Foram conferidos o bundle `static-viz`, o frontend, o catálogo pt-BR, o brasão, Rawline e os arquivos de licenças no pacote. O build preservou o JAR anterior no diretório de evidências e restaurou a ausência de `resources/version.properties` no checkout de desenvolvimento.

O JAR foi executado em loopback com H2 novo e isolado. Inicialização, frontend, configuração da conta de teste e consultas ao Sample Database passaram. `POST /api/dashboard/2/pdf` retornou 200 com a pilha padrão da JVM. O PDF de teste exibiu os gráficos de barras horizontais e combinado, além do brasão e da assinatura **Feito com Dashboards SP**. A inspeção confirmou os dois gráficos renderizados, zero anotações de link e nenhum estouro de pilha nos logs. O processo foi encerrado ao final. A cópia do banco local de desenvolvimento foi recusada pela proteção do JAR contra bancos migrados por builds de desenvolvimento.

O build local usou `bun run build-release:cljs`, `bun run build-release:js` e `bun run build-release:static-viz` com `MB_EDITION=oss` e `WEBPACK_BUNDLE=production`. A etapa `clojure -X:build:build/all :edition :oss :version '"v0.65.7.4-SAOPAULO"' :steps '[:version :translations]'` gerou a versão e as traduções. `clojure -X:drivers:build:build/all :edition :oss :steps '[:licenses]'` gerou as licenças e `clojure -X:drivers:build:build/uberjar :edition :oss` montou o JAR.

`bun run type-check-pure` passou na tag oficial e falhou na branch SP com `TS2589`. O rastreamento apontou para tipos recursivos dos resultados de consulta, metadados de campos e cards no reducer do editor de consultas. Os ajustes experimentais foram retirados após o erro reaparecer em outras operações do reducer. A interrupção do WSL ocorreu durante esses experimentos. O JAR validado e o PDF já estavam no disco. A checagem global de tipos continua pendente.

O [workflow de verificação da imagem](../../../.github/workflows/build-saopaulov65-image.yml) usa a versão SP e a revisão do checkout. Ele confere os rótulos OCI, o digest do manifesto, os metadados do JAR extraído da imagem e a inicialização em H2. A verificação é acionada por alteração na branch, pull request ou despacho manual.

A [execução do CI para `fd41cfe115c`](https://github.com/bradoctech/metabase/actions/runs/47904344303) compilou o JAR e exportou a imagem. A etapa de verificação encerrou com código 1 antes da inspeção do JAR, sem indicar a comparação que falhou. A revisão do workflow passou a usar um único arquivo exportado pelo Buildx. O job verifica o índice, o manifesto e a configuração antes de carregar esse mesmo arquivo no Docker. Testes locais com arquivos simulados aceitaram descritores repetidos para o mesmo digest e rejeitaram divergências no índice, manifesto, configuração e associação de tag.

A [execução do CI para `3f9a14d7002`](https://github.com/bradoctech/metabase/actions/runs/47907833013) passou em 07/12/2026. A imagem de verificação teve digest de manifesto OCI `sha256:1ac6e23d37adb41abff00e7a62589c962ebb9af038e10ccadd3d84029ce4baff`. O JAR extraído confirmou `v0.65.7.4-SAOPAULO`, revisão `3f9a14d`, data `2026-12-07` e o bundle `static-viz`. O contêiner iniciou com H2 isolado e passou no `/api/health`. O pipeline de deploy precisa registrar o digest da imagem que publicar.

O smoke de migração a partir de uma cópia isolada da v64 continua acompanhado na [revisão de incorporação](#revisão-de-incorporação--v64-para-v65). A homologação do Estúdio e Monitor depende de banco gravável, perfis e licenças para EM65-06 a EM65-08. A assinatura exige SMTP e Slack de teste para AS65-06 e AS65-07. A publicação com prefixo de caminho e os controles para ocultar a marca também ficaram sem exercício local. [Roteiro de smoke](../smoke-tests/saopaulov65-smoke.md)

## Correções após o fechamento técnico

### EDD-1821 — Traduções em pt-BR no Estúdio de dados e na Administração

A correção entrou na `saopaulov65` pela PR #161 (`03dc6253bd1`, patch `864ac79020b`). Foram ajustados os textos do Guia do Estúdio, da persistência de modelos e das Ações de dados, o link de uso das chaves de API, a opção **Nenhuma** em Segurança SMTP, o título das incorporações de convidados publicadas e a configuração de leitura de resultados pelo Metabot. [PR #161](https://github.com/bradoctech/metabase/pull/161)

Em 09/12/2026, os sete cenários receberam aceite manual local, incluindo o reteste de Ações arquivadas e as verificações da Central de incorporação e do Metabot. [Roteiro e aceite local](../smoke-tests/EDD-1821-smoke.md#retorno-manual)

### EDD-1822 — Contraste e paleta SP

A correção entrou na `saopaulov65` pela PR #162 (`1e127fad7e5`). No tema escuro, os azuis SP substituem os tons da escala `octopus` na barra da Administração, no seletor de grupos, em Permissões, nos filtros e no realce de sintaxe, logs e notificações Slack. No tema claro, o hover da árvore de Permissões passou a usar texto branco e as palavras-chave do editor SQL passaram a usar azul SP. [Configuração do tema SP](../../../frontend/src/metabase/ui/colors/constants/sp-theme.ts)

O smoke local aprovou EDD-1822-01 a EDD-1822-05 e o subcenário de logs da EDD-1822-06 em claro e escuro. O subcenário Slack ficou sem execução por falta de notificações de teste. O QA tem uma checklist própria para registrar a revisão do build e o resultado em DEV. As barras pretas dos gráficos e os demais pontos de contraste relatados na issue ficam para a revisão com o time de Design System. [Aceite local](../smoke-tests/EDD-1822-smoke.md#retorno-manual) · [Checklist de QA em DEV](../smoke-tests/EDD-1822-qa.md)

### EDD-1904 — Menu lateral de Permissões

A correção entrou na `saopaulov65` em 15/12/2026 pela PR #163 (`a6f3e67a199`, patch `d11e750ecd2`). [PR #163](https://github.com/bradoctech/metabase/pull/163)

A árvore lateral de **Administração → Permissões** usa os mesmos tokens de Configuração para o fundo de hover e seleção em cada tema, o intervalo entre linhas e o recuo lateral. Os rótulos usam peso regular, os ícones usam a cor de marca e o item ativo é destacado pelo fundo. O ajuste substitui os fundos da árvore validados em EDD-1822-03. O usuário aprovou EDD-1904-01 e EDD-1904-02 em claro e escuro. As capturas registram a árvore de grupos e as telas de banco de dados, coleções e confirmação de alteração nos dois temas. [Smoke da EDD-1904](../smoke-tests/EDD-1904-smoke.md)
