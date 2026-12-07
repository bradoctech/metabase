# Smoke da saopaulov65

A primeira leva cobre tema, marca, login e navegação sobre a tag oficial `v0.65.7.4` (`615478ea918`). Use a aplicação de desenvolvimento em `http://localhost:3002` e o H2 de teste. Para os cenários autenticados, entre com o administrador de teste e mantenha o Sample Database disponível.

| ID | Cenário | Estado do aceite |
| --- | --- | --- |
| SP65-01 | Login SP em desktop e tela estreita | OK — confirmado pelo usuário em 01/12/2026 |
| SP65-02 | Brasão, favicon e fonte Rawline | OK — confirmado pelo usuário em 01/12/2026 |
| SP65-03 | Sidebar em tema claro e escuro | OK — confirmado pelo usuário em 01/12/2026 após restaurar o tema automático |
| SP65-04 | Contraste da navegação administrativa | OK — confirmado pelo usuário em 01/12/2026 |
| SP65-05 | Lixeira e pergunta no Sample Database | OK — confirmado pelo usuário em 01/12/2026 |

## SP65-01 — Login SP

**Pré-requisito** — janela anônima ou sessão desconectada.

1. Abra a aplicação em uma janela larga e observe o painel institucional e o formulário.
2. Reduza a janela para cerca de 390 px de largura.
3. Entre com a conta de teste.

**Esperado** — o painel exibe a imagem e o texto Dashboards SP em desktop. Em tela estreita, o formulário e o brasão continuam visíveis, com o painel lateral recolhido e sem rolagem horizontal. O login leva à home.

## SP65-02 — Marca e tipografia

**Pré-requisito** — conta de teste e painel de rede do navegador aberto.

1. Recarregue a página de login e confira o brasão e o ícone da aba do navegador.
2. Entre e confira o brasão na barra superior.
3. Localize uma requisição de fonte `Rawline` na aba Rede e confira o status da resposta.

**Esperado** — o brasão aparece no login e na barra superior, o favicon SP aparece na aba e pelo menos um arquivo Rawline é carregado com sucesso.

## SP65-03 — Sidebar nos dois temas

**Pré-requisito** — sessão autenticada, sidebar aberta e tema claro selecionado no perfil.

1. Na home, passe o mouse sobre outro item da sidebar.
2. Use Tab até focar um link da navegação e confirme que o indicador de foco é visível.
3. Em **Configurações da conta → Perfil → Tema** (`/account/profile`), selecione **Escuro** e repita a verificação de item ativo, hover e foco. Se quiser que a aplicação acompanhe a aparência do sistema, restaure **Usar o padrão do sistema** ao terminar.

**Esperado** — no claro, os fundos de seleção e hover são cinza `#EBEBEB` e o texto permanece legível. No escuro, a sidebar usa o fundo de seleção do tema escuro e o texto continua legível. O foco por teclado aparece em ambos.

## SP65-04 — Navegação administrativa

**Pré-requisito** — administrador de teste em janela larga.

1. Abra Administração → Configurações e observe a aba selecionada.
2. Passe o mouse em outra aba da barra e abra-a.
3. Repita no tema escuro.

**Esperado** — abas selecionadas e em hover aparecem com texto preto sobre fundo branco. Os links inativos permanecem legíveis e a navegação abre a seção escolhida.

## SP65-05 — Lixeira e pergunta de exemplo

**Pré-requisito** — sessão autenticada com acesso ao Sample Database.

1. Na sidebar, abra Lixeira e aguarde o conteúdo.
2. Abra **New → Question → Sample Database → Orders** e clique em **Visualize**.

**Esperado** — a Lixeira renderiza a lista ou seu estado vazio. A consulta de Orders conclui e apresenta uma tabela com dados.

## Validação técnica local — 01/12/2026

O smoke automatizado em Chromium usou o frontend e o backend da branch com o H2 isolado. Os testes direcionados de autenticação, cores, fontes e navegação passaram em 29 suítes, com 252 testes.

| ID | Resultado no Chromium |
| --- | --- |
| SP65-01 | Login e painel institucional em desktop. Em 390 px, formulário e brasão visíveis, sem rolagem horizontal. Autenticação concluída. |
| SP65-02 | Brasão do login e da barra superior decodificado. Favicon de desenvolvimento servido e Rawline carregada no navegador. |
| SP65-03 | Seleção e hover `#EBEBEB` no claro. No escuro, ambos usaram `rgba(255, 22, 31, 0.21)`. Texto legível e contorno de foco de 2 px nos dois temas. |
| SP65-04 | Texto preto sobre fundo branco no item selecionado e em hover, nos dois temas. A navegação abriu a seção Bancos de dados. |
| SP65-05 | Metadados e lista da Lixeira responderam HTTP 200. A pergunta sobre Orders concluiu com 2.000 linhas e tabela renderizada. |

O subtítulo do painel fixo do login usa branco atenuado para manter contraste sobre o fundo escuro. O título também preserva contraste quando o tema muda. Os dois assets de manifesto sem consumidores removidos pela v65 (`favicon-16x16.png` e `safari-pinned-tab.svg`) seguem fora da árvore. A barra administrativa compartilha a mesma regra visual para hover e seleção.

Na tentativa de SP65-04 em Pessoas, o frontend oficial enviou `GET /api/user?status=deactivated&limit=0&tenancy=internal`. A validação do backend em desenvolvimento retornou HTTP 500 para `limit=0`. Os arquivos da tela e do endpoint coincidem com a tag oficial. A listagem comum retornou HTTP 200. O reteste visual usou Bancos de dados.

A checagem global de tipos encerrou com SIGKILL (137) enquanto os serviços locais estavam ativos. O bundle de desenvolvimento, o lint dos arquivos alterados e a formatação passaram.

## Retorno manual — 01/12/2026

O usuário aprovou SP65-01 e SP65-02. Em SP65-03, relatou que a aplicação permaneceu clara após mudar o tema do sistema. O smoke automatizado anterior havia deixado a conta de teste com o tema Claro fixado. A preferência dessa conta foi restaurada para Automático (`auto`). Uma sessão separada no Chromium confirmou a troca claro → escuro → claro ao emular a aparência do sistema. No retorno seguinte, o usuário confirmou SP65-03, SP65-04 e SP65-05 como OK, completando o aceite manual dos cinco cenários da primeira leva.

Ficaram fora do smoke manual o favicon no pacote de produção, o uso em subdiretório e as operações de arquivar, restaurar e excluir itens na Lixeira.

## Retorno do smoke

Copie os IDs exercitados e marque `OK`, `FALHOU` ou `NÃO EXERCITADO`. Para uma falha, indique o passo, o tema e o resultado observado.

```text
SP65-01:
SP65-02:
SP65-03:
SP65-04:
SP65-05:
```

## Lote 2 — Home

Use a `saopaulov65` em `http://localhost:3002` com o H2 de teste. Os cartões exibidos dependem do perfil, do conteúdo disponível e da atividade recente. Registre qual seção apareceu e marque as demais como não exercitadas se elas estiverem indisponíveis.

| ID | Cenário | Estado do aceite |
| --- | --- | --- |
| HM65-01 | Saudação, tema e largura da home | OK — confirmado pelo usuário em 01/12/2026 |
| HM65-02 | Recentes, identificadores e navegação | OK — confirmado pelo usuário no reteste de 01/12/2026 |
| HM65-03 | Populares, identificadores e navegação | OK — confirmado pelo usuário no reteste de 01/12/2026 |
| HM65-04 | X-ray e abertura de exploração | OK — confirmado pelo usuário em 01/12/2026 |
| HM65-05 | Títulos longos e tooltip por mouse e teclado | OK — confirmado pelo usuário no reteste de 01/12/2026 |

### HM65-01 — Saudação, tema e largura da home

**Pré-requisito** — sessão autenticada com a saudação habilitada.

1. Abra a home padrão em desktop. Confira a saudação, o destaque do primeiro nome, o fundo e o começo da seção abaixo dela.
2. Mude entre claro e escuro em **Configurações da conta → Perfil → Tema** e volte à home em cada tema.
3. Reduza a janela para cerca de 390 px, recolha a sidebar se ela estiver aberta e observe como os cartões se reorganizam.

**Esperado** — nome em negrito e saudação sem avatar Metabot. Textos permanecem legíveis nos dois temas. Os cartões quebram em linhas e cabem na janela. O card **Metabase tips** fica oculto na home SP.

### HM65-02 — Recentes

**Pré-requisito** — conta com acesso a uma pergunta e um dashboard salvos e com histórico recente. O instalador consegue chegar a Recentes após abrir os itens e voltar à home.

1. Abra o dashboard e as perguntas na coleção de teste **Smoke Home V65**, fora de **Examples**. Recarregue **Início** e localize **Continue de onde parou (Pick up where you left off)**.
2. Confira os cartões de uma pergunta ou um dashboard e, se disponível, de uma tabela recentemente visitada. Veja se o identificador superior corresponde à coleção, ao dashboard de origem ou ao banco, conforme o item.
3. Clique em um cartão e confirme o destino.

**Esperado** — cartões SP com ícone, título e identificador de origem quando distinto do título. O clique abre o item mostrado.

### HM65-03 — Populares

**Pré-requisito** — conta que exibe a seção de itens populares. Normalmente ela é disponibilizada a uma conta não instaladora com acesso a pergunta e dashboard, e atividade suficiente para o Metabase retornar itens populares.

1. Abra a seção de itens populares e confira o tamanho e o alinhamento dos cartões.
2. Compare o título, o ícone e o identificador de origem de dois itens.
3. Clique em um deles e confira o destino.

**Esperado** — cartões com o mesmo padrão de Recentes, links correspondentes aos itens e seção sem card de dicas.

### HM65-04 — X-ray

**Pré-requisito** — X-rays habilitados e Sample Database sincronizado. Use uma conta que caia nas sugestões de exploração, por exemplo sem acesso a uma pergunta e a um dashboard salvos ao mesmo tempo.

1. Abra a home e localize a seção de explorações.
2. Confira o raio vermelho, o identificador da tabela e a frase de exploração de um cartão. Se houver uma tabela com nome longo, observe o identificador em janela estreita.
3. Clique no cartão e confira a tabela explorada.

**Esperado** — a sugestão abre a exploração correspondente. O identificador permanece em uma linha e usa reticências se faltar espaço. Os cartões ficam alinhados.

### HM65-05 — Títulos longos e tooltip

**Pré-requisito** — Recentes ou Populares com uma pergunta ou dashboard cujo título tenha várias palavras e outro cujo título seja longo e sem espaços.

1. Compare um cartão longo com os vizinhos. Repita com um título sem espaços, em desktop e em janela estreita.
2. Passe o mouse sobre o cartão e leia o tooltip.
3. Retire o mouse e use **Tab** até focar o cartão. Confira o tooltip e aperte **Enter**.

**Esperado** — o título quebra dentro do cartão, usa reticências ao exceder quatro linhas e deixa o ícone e o identificador legíveis. O tooltip mostra o título completo pelo mouse e pelo foco. Enter abre o item.

### Validação técnica do lote 2 — 01/12/2026

No Chromium em localhost, a saudação com o primeiro nome em destaque e os cartões X-ray foram conferidos nos dois temas. O card de Orders abriu a exploração real do Sample Database. Recentes e Populares foram exercitados com respostas de atividade simuladas no navegador e destinos de tabelas reais. Nos dois estados, o título sem espaços ficou em quatro linhas e o tooltip completo apareceu por mouse e por Tab. A largura de 390 px permaneceu sem rolagem horizontal na home.

### Retorno manual do lote 2 — 01/12/2026

O usuário aprovou HM65-01 e HM65-04. HM65-02, HM65-03 e HM65-05 ficaram sem aceite porque a home permaneceu em X-ray e passou a ficar sem cartões quando o recurso foi desligado.

A pergunta do teste foi salva dentro do dashboard de exemplo em **Examples**. O backend oficial exclui dashboards internos de `has_question_and_dashboard`. O indicador estava em `false`, mesmo com itens no histórico de Recentes e Populares. Desligar X-ray desabilita a seção de fallback. A escolha de Recentes ou Populares ainda exige conteúdo próprio elegível e os critérios de atividade e perfil previstos na v65.

Foi criada a coleção **Smoke Home V65** no H2 isolado, com o dashboard de teste e duas perguntas de títulos longos, uma com espaços e outra sem espaços. O backend passou a retornar `has_question_and_dashboard: true` para o administrador de teste. O Chromium confirmou o dashboard e as duas perguntas em Recentes com histórico real, além do tooltip do título sem espaços. A v65 grava as visualizações em lotes de 20 segundos.

No reteste, o usuário confirmou HM65-02 (Recentes), HM65-03 (Populares) e HM65-05 (títulos longos e tooltip) como OK. Os cinco cenários da home têm aceite manual local. O retorno de HM65-05 não discriminou em qual seção os títulos foram conferidos.

Múltiplos esquemas no X-ray, truncagem do identificador com nome longo de tabela e uso em subdiretório continuam sem aceite específico.

### Retorno do lote 2

Marque `OK`, `FALHOU` ou `NÃO EXERCITADO`. Informe a seção usada no HM65-05 e qualquer cenário parcial.

```text
HM65-01:
HM65-02:
HM65-03:
HM65-04:
HM65-05:
```

## Lote 3 — Dashboards

Use a `saopaulov65` em `http://localhost:3002` com o administrador de teste. No H2 isolado, abra **Nossas análises → Smoke Home V65 → Smoke Dashboard V65**. O painel contém uma pizza, um escalar com descrição e um texto com o fundo oculto.

| ID | Cenário | Estado do aceite |
| --- | --- | --- |
| DS65-01 | Sombra, borda e cantos dos cards | OK — confirmado pelo usuário em 01/12/2026 |
| DS65-02 | Legenda e espaçamento no painel e na pergunta | OK — confirmado pelo usuário em 01/12/2026 |
| DS65-03 | Card de texto com fundo oculto | OK — confirmado pelo usuário em 01/12/2026 |
| DS65-04 | Hover, teclado e modo de edição | OK — confirmado pelo usuário em 01/12/2026 |
| DS65-05 | Cabeçalhos do dashboard salvo e do X-ray | OK — confirmado pelo usuário em 01/12/2026 |

### DS65-01 — Estilo dos cards

**Pré-requisito** — dashboard de teste aberto no modo de visualização.

1. Em janela larga, compare a pizza **Produtos por categoria — Smoke V65** e o escalar **Total de produtos — Smoke V65**.
2. Confira os quatro cantos, a sombra e a borda. Se usar DevTools, inspecione o contêiner do card e veja se `border-radius` é `8px`.
3. Faça a mesma comparação no tema escuro pelo perfil da conta.

**Esperado** — os cards com fundo têm raio de 8 px, sombra discreta e borda zero. Os dados permanecem legíveis nos dois temas.

### DS65-02 — Legenda e espaçamento

**Pré-requisito** — pizza carregada no dashboard de teste.

1. Confira se o título acima da pizza e a legenda ficam legíveis e se o gráfico cabe no card.
2. Se usar DevTools, confira peso `600` no título do card e `8px` de padding inferior, esquerdo e direito em `[data-testid="chart-with-legend"]`.
3. Abra a própria pergunta **Produtos por categoria — Smoke V65** pelo título do card ou pela coleção **Smoke Home V65**. Compare o mesmo contêiner na pergunta com o do painel.

**Esperado** — a pizza mantém legenda e gráfico visíveis. O espaçamento do contêiner é de 8 px no dashboard e 14 px na pergunta.

### DS65-03 — Texto sem fundo

**Pré-requisito** — dashboard de teste no modo de visualização.

1. Localize **Texto do smoke com fundo oculto**, abaixo da pizza.
2. Compare com os cards com fundo. Entre no modo de edição e confira o texto novamente.
3. Saia da edição com **Cancelar**.

**Esperado** — em visualização, o texto aparece sobre o fundo do painel, com borda e sombra ausentes. Em edição, o texto segue editável e sem sombra própria.

### DS65-04 — Hover, teclado e edição

**Pré-requisito** — dashboard de teste aberto com permissão para editar.

1. Passe o mouse sobre o card **Total de produtos — Smoke V65** e depois sobre o ícone de informação. Leia a descrição.
2. Navegue com **Tab** até o menu de um card salvo. Pressione **Enter** para abrir, confira as opções disponíveis e feche com **Esc**.
3. Clique em **Editar painel**, passe o mouse na pizza e confira os controles de edição. Saia com **Cancelar**.

**Esperado** — a descrição do escalar aparece no hover. O botão do menu fica visível quando focado e abre por teclado. Os controles do modo de edição permanecem acessíveis.

### DS65-05 — Cabeçalhos

**Pré-requisito** — acesso ao dashboard salvo e ao Sample Database.

1. Abra **Smoke Dashboard V65**. Confira o título do painel e o brasão na barra principal.
2. Abra a exploração de Orders em `http://localhost:3002/auto/dashboard/table/2`. Confira o título e o ícone de raio do X-ray.
3. Compare a área ao lado dos títulos nos dois cabeçalhos.

**Esperado** — o logo do Governo de São Paulo fica oculto nos dois cabeçalhos, sem um espaço vazio no lugar da imagem. O brasão da barra principal permanece visível.

### Validação técnica do lote 3 — 01/12/2026

O smoke no Chromium usou o dashboard de teste salvo no H2, com consultas reais do Sample Database. Mediu o raio de 8 px, a sombra e a borda dos cards, verificou o padding de 8 px no painel e 14 px na pergunta e confirmou peso 600 no título. O texto ficou sem sombra em visualização e edição. A descrição do escalar apareceu em hover, o menu abriu com Tab e Enter e fechou com Esc. A edição abriu e foi cancelada. O logo do Governo de São Paulo ficou oculto nos cabeçalhos salvo e automático.

O usuário confirmou os cinco cenários no smoke manual local em 01/12/2026. Ações, incorporação, subdiretório e o card de cabeçalho sem fundo ficam sem validação específica nesta rodada.

### Retorno do lote 3

Marque `OK`, `FALHOU` ou `NÃO EXERCITADO`. Se só testou um dos temas, o modo de visualização ou um dos cabeçalhos, informe no ID correspondente.

```text
DS65-01:
DS65-02:
DS65-03:
DS65-04:
DS65-05:
```

## Lote 4 — Tabelas

Use o administrador de teste em `http://localhost:3002`. Os dados vêm da tabela Orders do Sample Database. No H2 local, abra a [pergunta em tabela](http://localhost:3002/question/45), a [pergunta agregada](http://localhost:3002/question/46) e o [dashboard de tabelas](http://localhost:3002/dashboard/4), todos na coleção **Smoke Home V65**.

| ID | Cenário | Estado do aceite |
| --- | --- | --- |
| DG65-01 | Congelar, rolar e descongelar colunas | OK — confirmado pelo usuário em 01/12/2026 |
| DG65-02 | Hover e marcação por clique | OK — confirmado pelo usuário em 01/12/2026 |
| DG65-03 | Teclado, reordenação, redimensionamento e cópia | OK — confirmado pelo usuário em 01/12/2026 |
| DG65-04 | Tabela de registros de um resultado agregado | OK — confirmado pelo usuário em 01/12/2026 |
| DG65-05 | Tabela em dashboard e paginação | OK — confirmado pelo usuário em 01/12/2026 |

### DG65-01 — Congelamento na pergunta

**Pré-requisito** — pergunta **Pedidos em tabela — Smoke V65** aberta, com rolagem horizontal e espaço para fixar três colunas de dados.

1. Se a tabela couber inteira, reduza a largura da janela ou aumente a largura de uma coluna no fim da tabela. Passe o mouse sobre o terceiro cabeçalho de dados e clique em **Congelar até esta coluna**.
2. Role a tabela horizontalmente. Observe as três primeiras colunas e os cabeçalhos das demais.
3. Clique em **Descongelar colunas** num cabeçalho fixado e role novamente.

**Esperado** — as três primeiras colunas de dados ficam à esquerda enquanto as outras rolam. O botão tem nome próprio e mantém o nome do cabeçalho acessível. Ao descongelar, as colunas de dados voltam a rolar. O menu do cabeçalho continua disponível ao clicar no título da coluna.

### DG65-02 — Destaque de linha

**Pré-requisito** — pelo menos uma coluna de dados congelada na mesma pergunta.

1. Passe o mouse por uma linha, cruzando a parte fixa e a parte rolável. Mova o cursor para fora da tabela.
2. Clique em uma célula. Se aparecer um menu, feche com **Esc**. Mova o cursor para fora e observe a linha.
3. Clique na mesma linha do outro lado da tabela. Depois, clique em outra linha.

**Esperado** — o hover cobre a linha inteira e some quando o cursor sai. O clique mantém a marcação após o hover, um segundo clique na mesma linha a remove e clicar em outra linha a destaca. Os menus e ações da célula seguem disponíveis.

### DG65-03 — Teclado e operações de coluna

**Pré-requisito** — pergunta **Pedidos em tabela — Smoke V65**, no navegador desktop.

1. Use **Tab** até focar o botão **Congelar até esta coluna** e acione-o com **Enter**. Volte ao botão **Descongelar colunas** e acione-o com **Espaço**.
2. Arraste um cabeçalho de dados para outra posição, redimensione uma coluna e congele até a coluna que mudou de posição.
3. Selecione células e use **Ctrl+C** (ou **Cmd+C** no macOS). Cole em um editor de texto para conferir o conteúdo.

**Esperado** — o botão fica visível com foco e alterna o congelamento pelo teclado. A ordem apresentada define quais colunas são fixadas. Redimensionamento, seleção e cópia continuam funcionando.

### DG65-04 — Ver registros

**Pré-requisito** — pergunta agregada **Pedidos por quantidade — Smoke V65** aberta.

1. Clique em um valor da coluna de contagem e selecione **Olhe estes(as) registros** (em inglês, **See these Orders**).
2. Na tabela de registros aberta, congele até a segunda coluna de dados.
3. Passe o mouse por uma linha entre a área fixa e a rolável. Descongele as colunas.

**Esperado** — a tabela abre com os registros do valor escolhido. Congelamento, descongelamento e hover de linha funcionam nessa tabela.

### DG65-05 — Tabela no dashboard

**Pré-requisito** — dashboard **Smoke Tabelas V65** aberto, com dados no card da tabela e **Paginar resultados** ativo.

1. Congele até a segunda coluna. Avance e volte uma página pelos controles do rodapé.
2. Reduza a largura da janela e confira a rolagem da tabela. Se as colunas fixadas excederem o limite de 90% da largura do grid, confira se ainda é possível descongelar.
3. Alterne os temas claro e escuro pelo menu do perfil e confira a legibilidade dos valores e controles.

**Esperado** — os controles da paginação ficam inteiros e operáveis no rodapé de 50 px. A tabela respeita o limite de largura das colunas fixadas e mantém os dados e controles legíveis nos dois temas.

### Validação técnica do lote 4 — 01/12/2026

No Chromium com dados reais de Orders, o teste confirmou o congelamento de três colunas durante a rolagem horizontal, o hover e a marcação por clique nas partes fixa e rolável, e os botões de congelamento e descongelamento acionados por teclado. O congelamento também funcionou na exploração dos registros da pergunta agregada. No dashboard, com **Paginar resultados** ativo, o rodapé mediu 50 px e os controles avançaram e voltaram a faixa de linhas exibida.

O usuário confirmou os cinco cenários no smoke manual local em 01/12/2026. Toque e uso em incorporação ficam sem validação específica neste lote.

### Retorno do lote 4

Marque `OK`, `FALHOU` ou `NÃO EXERCITADO` por ID. Indique se alguma etapa ficou sem teste.

```text
DG65-01:
DG65-02:
DG65-03:
DG65-04:
DG65-05:
```

## Lote 5 — Filtros em cascata no editor de perguntas

Depois de iniciar o backend e o frontend na `saopaulov65`, abra **Nova → Pergunta** e selecione **People** no Sample Database. Use o editor em modo notebook, no bloco **Filtrar** do mesmo estágio. Os exemplos abaixo usam os campos **State**, **City** e **Address**, que podem estar traduzidos na interface. Para conferir as requisições, abra **DevTools → Network**, selecione **Fetch/XHR** e limpe o log antes da ação de cada cenário. Na aba **Payload**, `field_id` identifica o campo do filtro irmão. O ID na URL identifica o campo cujas opções estão sendo abertas.

| ID | Cenário | Estado do aceite |
| --- | --- | --- |
| FC65-01 | Abrir valores sem filtros irmãos | OK — confirmado pelo usuário em 02/12/2026 |
| FC65-02 | Aplicar State e abrir City | OK — confirmado pelo usuário em 02/12/2026 |
| FC65-03 | Trocar e remover o filtro State | OK — confirmado pelo usuário em 02/12/2026 |
| FC65-04 | Trocar City por Address ao editar | OK — confirmado pelo usuário em 02/12/2026 |
| FC65-05 | Pesquisar e limpar a busca com filtro irmão | OK — confirmado pelo usuário em 02/12/2026 |

### FC65-01 — Seletor sem filtro irmão

**Pré-requisito** — pergunta nova de People, sem filtros.

1. Adicione um filtro por **City** e abra o seletor de valores com o operador **É**.
2. Confira a lista. Se a interface exigir texto para buscar, digite algumas letras de uma cidade conhecida.
3. Confira o Network e feche o editor do filtro sem aplicar.

**Esperado** — a lista ou a busca retorna opções normalmente. A consulta de valores usa o GET oficial de valores ou de busca, conforme a configuração de City. Pode vir do cache. Nenhum POST `/filtered-values` é necessário.

### FC65-02 — State restringe City

**Pré-requisito** — pergunta de People sem filtro de City aplicado.

1. No bloco **Filtrar**, aplique **State é CO**.
2. Adicione **City é** no mesmo bloco e abra os valores. Se a busca exigir texto, procure por `Aguilar`.
3. Confira o POST `/api/field/<id-de-city>/filtered-values` no Network. Abra **Payload** e **Preview**.

**Esperado** — as opções correspondem a cidades de Colorado. O POST retorna HTTP 200 e envia a igualdade de State com valor `CO` em `constraints`. O retorno inclui `field_id`, `values` e `has_more_values`.

### FC65-03 — Trocar e remover State

**Pré-requisito** — pergunta com **State é CO** e sem filtro de City salvo.

1. Feche o seletor de City e troque **State** para **CA**.
2. Abra City novamente. Procure por `Chico`, que está entre as cidades de CA no Sample Database, e confira o valor de State no POST.
3. Feche o seletor, remova **State** e reabra City.

**Esperado** — o seletor acompanha a mudança para CA. Depois de excluir o último filtro irmão, City volta às opções gerais via GET oficial ou cache. Nenhum novo POST de cascata é necessário nessa última abertura.

### FC65-04 — Editar City e trocar a coluna

**Pré-requisito** — pergunta com **State é CO** e **City é Aguilar**, ou outra cidade oferecida para CO.

1. Edite o filtro de **City**. No Network, confira que a própria City fica fora de `constraints`.
2. Dentro do editor desse filtro, use a seta **Voltar** para escolher **Address** como nova coluna. Mantenha **State**.
3. Escolha o operador **É** e, se necessário, digite `a`. Confira o POST para Address em **Payload**.

**Esperado** — tanto ao editar City quanto ao trocar para Address, as opções usam State = CO como contexto. O valor antigo de City fica fora das restrições de Address. O autocomplete deve exibir endereços compatíveis com o texto digitado.

### FC65-05 — Pesquisar e limpar

**Pré-requisito** — pergunta com **State é CO** e um filtro **Address é** aberto em modo de busca. Se Address estiver configurado como lista, use outro campo textual de People com busca no banco.

1. Digite parte de um valor, como `a` em Address, e aguarde as sugestões.
2. Confira que o POST de busca envia `query`, `limit` e a restrição de State. Escolha uma sugestão e confira se ela fica selecionada.
3. Limpe o texto da busca. Se a escolha já tiver limpado o texto, digite novamente e apague. Confirme o filtro e rode a pergunta.

**Esperado** — as sugestões respeitam o texto e State = CO, o valor pode ser selecionado e limpar o texto encerra a busca digitada. A pergunta executa com o filtro aplicado.

### Validação técnica do lote 5 — 02/12/2026

O Jest passou em 22 suítes e 426 testes. A rodada final dos pickers e do helper passou em 3 suítes e 97 testes, incluídos na cobertura da rodada ampliada. Os três testes HTTP da rota nova passaram em H2 com 16 asserções. Cobriram listagem na mesma tabela e por chave estrangeira, busca, restrições ausentes ou nulas, busca vazia ou só com espaços e negação de acesso sem permissão de consulta do campo.

Os serviços de desenvolvimento ficaram desligados durante a validação automatizada. A checagem global de tipos foi interrompida com cerca de 128 MB de RAM disponível e segue pendente.

O usuário confirmou os cinco cenários no smoke manual local em 02/12/2026. O retorno por ID veio sem detalhes da inspeção no Network.

### Retorno do lote 5

Marque `OK`, `FALHOU` ou `NÃO EXERCITADO` por ID. Informe o campo usado se substituiu um exemplo e diga se conferiu o Network. Múltiplos filtros irmãos com seleção múltipla, o drill **Filtrar por esta coluna**, filtros numéricos ou FK em ambiente real e incorporação ficam sem aceite manual nesta rodada.

```text
FC65-01:
FC65-02:
FC65-03:
FC65-04:
FC65-05:
```

## Lote 6 — Valores nulos em tabelas e indicadores

Use **Nova → Consulta SQL** no Sample Database (SQLite). As consultas a seguir são somente leitura. No DevTools, confira `data.rows` e `data.cols` na resposta da consulta em **Network → Fetch/XHR** quando precisar distinguir um zero real de um nulo exibido como zero.

| ID | Cenário | Estado do aceite |
| --- | --- | --- |
| NU65-01 | Nulo numérico e textual lado a lado na tabela | OK — confirmado pelo usuário em 02/12/2026, com captura da tabela |
| NU65-02 | Cópia de célula e exportação com nulos | OK — confirmado pelo usuário em 02/12/2026, incluindo o CSV |
| NU65-03 | Número com uma linha nula e com zero linhas | OK — confirmado pelo usuário em 02/12/2026 |
| NU65-04 | Número com SUM nulo e comparação com COUNT zero | OK — confirmado pelo usuário em 02/12/2026 |
| NU65-05 | Tendência com nulo no ponto atual e no anterior | OK — confirmado pelo usuário em 02/12/2026 |

### NU65-01 — Nulos lado a lado na tabela

**Pré-requisito** — consulta SQL aberta no Sample Database, com visualização **Tabela**.

```sql
SELECT CAST(NULL AS DOUBLE PRECISION) AS valor, CAST(NULL AS VARCHAR) AS rotulo
UNION ALL
SELECT 12.5, 'Controle';
```

1. Execute a consulta e compare as duas células da primeira linha.
2. Confira a segunda linha. No Network, compare `data.rows` e os tipos em `data.cols`.

**Esperado** — a primeira linha mostra **0** em `valor` e vazio em `rotulo`. A segunda conserva 12,5 e Controle. A API conserva `[null, null]` na primeira linha, com metadados numérico e textual, respectivamente.

### NU65-02 — Cópia e exportação

**Pré-requisito** — resultado em tabela de NU65-01.

1. Selecione a célula numérica nula, copie com **Ctrl+C** ou **Cmd+C** e cole em um editor de texto.
2. Repita com a célula que mostra 12,5.
3. Se o menu de exportação estiver disponível, baixe CSV e confira a primeira linha de dados.

**Esperado** — na cópia formatada, a célula nula fica vazia, mesmo com o zero visível na tabela. O cabeçalho pode vir junto. A célula preenchida mantém o valor e o CSV mantém os nulos como campos vazios.

### NU65-03 — Uma linha nula e nenhuma linha

**Pré-requisito** — consulta SQL no Sample Database, com visualização **Número**.

```sql
SELECT p.price AS valor
FROM (SELECT 1) AS x
LEFT JOIN products AS p ON 1 = 0;
```

1. Execute e confirme que a API traz uma linha `[null]`.
2. Confira o card **Número**. Em seguida, acrescente `WHERE 1 = 0` antes do ponto e vírgula e execute de novo.
3. Compare a tela e confira que a segunda execução retorna `data.rows: []`.

**Esperado** — uma linha numérica nula aparece como **0**. A consulta sem linhas exibe **Sem resultados**.

### NU65-04 — SUM nulo e zero real

**Pré-requisito** — consulta SQL no Sample Database, com acesso às visualizações **Número** e **Tabela**.

1. Execute `SELECT SUM(price) AS valor FROM products WHERE 1 = 0;` e compare o **Número**, a **Tabela** e a API.
2. Execute a consulta abaixo e repita a comparação. Ela agrega duas linhas com valores nulos.
3. Execute `SELECT COUNT(*) AS valor FROM products WHERE 1 = 0;` e compare com o primeiro resultado.

```sql
WITH dados AS (
  SELECT p.price AS valor
  FROM (SELECT 1 UNION ALL SELECT 2) AS x
  LEFT JOIN products AS p ON 1 = 0
)
SELECT SUM(valor) AS valor FROM dados;
```

**Esperado** — os dois SUMs devolvem `[[null]]`. O Número mostra **0** e a Tabela preserva a célula vazia quando o metadado é de tipo desconhecido. O COUNT devolve zero na API e também mostra **0** no Número.

### NU65-05 — Tendência e comparação com o valor anterior

**Pré-requisito** — consulta SQL no Sample Database, com as colunas `mes` e `valor` e visualização **Tendência**.

```sql
SELECT created_at AS mes, CASE WHEN id = 1508 THEN NULL ELSE total END AS valor
FROM orders
WHERE id IN (8685, 1508)
ORDER BY created_at;
```

1. Execute a consulta. Em **Tendência**, use `valor` como métrica, `mes` como data e **Valor anterior** como comparação.
2. Troque somente `id = 1508` no `CASE` por `id = 8685`. Execute novamente e compare.
3. Se possível, confira na API qual dos dois pontos veio com `null` em cada execução.

**Esperado** — com o ponto mais recente nulo, o indicador mostra **0** e **−100%** em relação ao anterior positivo. Com o ponto anterior nulo, o valor atual continua positivo e a comparação exibe **+∞%**. A API conserva o nulo correspondente.

### Validação técnica do lote 6 — 02/12/2026

Passaram 570 testes em 27 suítes Jest. No reteste do Número, passaram 30 testes, incluindo o clique que entrega o nulo original com zero visível. Os seis testes Clojure do driver SQLite e da inferência de metadados passaram com 29 asserções. As consultas deste roteiro foram conferidas diretamente no arquivo SQLite de exemplo em modo somente leitura.

O usuário confirmou os cinco cenários no smoke manual local em 02/12/2026. A captura de NU65-01 mostra 0 na célula numérica nula, a célula textual vazia e a linha de controle com 12,5 e Controle. O usuário confirmou também a exportação CSV em NU65-02.

### Retorno do lote 6

Marque `OK`, `FALHOU` ou `NÃO EXERCITADO` por ID. Informe os subcenários conferidos quando o teste for parcial. Dashboard com filtros, recarga com usuário comum, KPIs e drivers do banco real seguem sem validação específica nesta rodada.

```text
NU65-01:
NU65-02:
NU65-03:
NU65-04:
NU65-05:
```

## Lote 7 — Eixos e tooltips dos gráficos

Use **Nova → Consulta SQL** no Sample Database, cole a consulta e clique no botão ▶ do editor para executar.

```sql
SELECT 'departamento regional norte' AS categoria, 10 AS valor, 20 AS outra
UNION ALL
SELECT 'departamento regional sul', 20, 10
UNION ALL
SELECT 'gestão de dados e educação', 30, 15
UNION ALL
SELECT 'vendas', 15, 12;
```

### Configurar o gráfico de Barra para AX65-01

1. Depois que o resultado aparecer, clique em **Visualização** no canto inferior esquerdo. Escolha **Barra**, o ícone com barras verticais.
2. Clique na **engrenagem ao lado do botão Visualização** e abra a aba **Dados**.
3. Em **Eixo X**, clique no campo ou na seta ao lado dele e selecione `categoria`. Essa é a dimensão que fornece os nomes sob as barras.
4. Em **Eixo Y**, selecione `valor`. Se `outra` tiver sido incluída automaticamente, retire-a no **×** ao lado do campo. Deixe apenas `valor` para este cenário.
5. Feche a engrenagem para ampliar o gráfico. Salve a pergunta numa coleção de teste para reutilizá-la no dashboard.

Os campos de seleção das colunas ficam na aba **Dados**. Use a aba **Eixos** para configurações como escala e título.

| ID | Cenário | Estado do aceite |
| --- | --- | --- |
| AX65-01 | Barras verticais com prefixos iguais | OK — confirmado pelo usuário em 02/12/2026 |
| AX65-02 | Barras horizontais em pergunta e dashboard | OK — confirmado pelo usuário em 02/12/2026 |
| AX65-03 | Linha, Combo, tooltip de dados e Visualizer | OK — confirmado pelo usuário em 02/12/2026 |
| AX65-04 | Dimensões temporais e numéricas | OK — confirmado pelo usuário em 02/12/2026 |
| AX65-05 | Exportações de dados e imagem | OK — confirmado pelo usuário em 02/12/2026, com formatos testados não discriminados |

### AX65-01 — Barras com categorias longas

**Pré-requisito** — consulta de categorias em **Barra**, configurada pelos passos acima, em janela larga.

1. Confira os dois rótulos de departamento e o rótulo curto `vendas`.
2. Passe o mouse sobre cada rótulo que começa com `Departamen`. Em seguida, mova o cursor para fora do eixo.
3. Passe o cursor sobre as barras de Norte e Sul e confira os respectivos valores.

**Esperado** — os departamentos exibem `Departamen...` e a categoria curta exibe `Vendas`. Cada tooltip de eixo mostra o texto completo do seu departamento e desaparece ao sair. Os tooltips das barras mostram os valores 10 e 20.

### AX65-02 — Gráfico de barras horizontais

**Pré-requisito** — mesma consulta em **Linha** (ícone de barras horizontais). Na engrenagem da visualização, abra **Dados**, selecione `categoria` no **Eixo Y** e `valor` no **Eixo X**. Para testar no dashboard, salve essa pergunta e a de **Barra** e adicione as duas.

1. Passe o cursor sobre cada categoria de departamento na pergunta. Mova o cursor ao longo do mesmo rótulo e depois saia.
2. Repita no dashboard, com os dois gráficos visíveis. Estreite o card horizontal e passe o cursor no rótulo abreviado.
3. Alterne entre os temas claro e escuro e repita o hover.

**Esperado** — o tooltip do gráfico horizontal acompanha o cursor sem atraso intencional. O fundo e o texto ficam legíveis nos dois temas. O texto permanece completo e pertence ao rótulo sob o cursor mesmo com pouco espaço ou com dois gráficos juntos.

### AX65-03 — Linha, Combo e Visualizer

**Pré-requisito** — consulta de categorias disponível e permissão para editar o dashboard de teste.

1. Abra **Visualização → Linha** (ícone de linha com pontos). Na engrenagem, use **Dados → Eixo X → categoria** e **Eixo Y → valor**. Confira os rótulos e os tooltips dos pontos.
2. Troque para **Visualização → Combo**. Em **Dados → Eixo Y**, use **Adicionar outra série** para incluir `outra`, se ela ainda estiver ausente. Nos **três pontos** ao lado de cada série, ajuste **Tipo de exibição** para barra em `valor` e linha em `outra`. Confira a legenda e passe por um ponto e uma barra.
3. No dashboard, clique no lápis para editar, passe o cursor sobre o card e abra **Editar visualização** ou **Visualizar de outra maneira** para acessar o Visualizer. Confira o mesmo eixo e experimente uma ação de clique do gráfico, se disponível.

**Esperado** — os eixos encurtam o rótulo e mostram seu texto completo no hover. As séries e seus valores continuam distintos. Quando houver ação de clique, ela usa a categoria original.

### AX65-04 — Datas e formatação numérica

**Pré-requisito** — perguntas de teste com uma data ou um número como dimensão e uma métrica distinta. No Sample Database, pode usar **Orders → Resumir → Contagem por Created At (mês)** para datas e **Products → Resumir → Contagem por Price** para dimensões numéricas. Desative a discretização de Price se estiver ativa.

1. Na pergunta temporal, escolha **Linha**, confira o eixo de datas e passe o mouse sobre um rótulo.
2. Na pergunta numérica, abra a engrenagem da visualização e vá a **Dados → Eixo X**. Clique nos **três pontos** ao lado de `Price` e use **Estilo → Moeda** ou personalize a unidade. Observe o eixo e seu tooltip.
3. Confira a escala e os números no eixo da métrica em ambos.

**Esperado** — datas, moeda e unidades mantêm o formato configurado. O tooltip conserva o valor completo de um rótulo abreviado. O eixo da métrica continua com sua formatação própria.

### AX65-05 — Exportações

**Pré-requisito** — perguntas salvas com as categorias de teste. Para PDF, use um dashboard contendo o gráfico de Barras e o horizontal.

1. Na pergunta, clique no ícone **Fazer download de resultados** e escolha CSV ou JSON. Confira as categorias e os valores.
2. Exporte a imagem PNG de um gráfico, se a opção estiver disponível.
3. No dashboard, procure **Baixar como PDF** nos controles do topo, se a opção estiver habilitada no ambiente.

**Esperado** — os dados exportados incluem `departamento regional norte` e `departamento regional sul` por extenso com os valores originais. PNG e PDF mostram os rótulos abreviados e legíveis.

### Validação técnica do lote 7

Passaram 98 suítes Jest, com 1.004 testes aprovados e um ignorado pela suíte. A cobertura inclui opções cartesianas, gráfico horizontal, interação do tooltip, Visualizer e renderização estática. A suíte de cores de séries ficou fora da repetição após três divergências entre as expectativas da paleta oficial e as cores SP já presentes na fundação. A checagem global de tipos permanece pendente.

O usuário confirmou os cinco cenários no smoke manual local em 02/12/2026. O retorno de AX65-05 registra a aprovação do cenário de exportação no escopo exercitado. A confirmação individual de CSV, JSON, PNG e PDF fica pendente.

### Retorno do lote 7

Use `OK`, `FALHOU` ou `NÃO EXERCITADO`. Indique os subcenários ou formatos conferidos se o teste for parcial. BoxPlot, Área, Dispersão, Cascata e assinaturas por e-mail ficam sem aceite manual específico neste lote.

```text
AX65-01:
AX65-02:
AX65-03:
AX65-04:
AX65-05:
```

## Lote 8 — Paleta SP nos gráficos e no Visualizer

Reutilize a [consulta de categorias do lote 7](#lote-7--eixos-e-tooltips-dos-gráficos), com `categoria`, `valor` e `outra`. Use a engrenagem ao lado de **Visualização** para abrir as configurações da pergunta. Nos seletores de cores fixas, a paleta SP tem 30 posições, incluindo os tons repetidos da referência.

| ID | Cenário | Estado do aceite |
| --- | --- | --- |
| PA65-01 | Cores de duas séries no gráfico de Barra | OK — confirmado pelo usuário em 03/12/2026 |
| PA65-02 | Persistência na pergunta aberta pelo dashboard | OK — confirmado em 03/12/2026 pelo menu do card. Alteração local exercitada em PA65-03 |
| PA65-03 | Cor local no Visualizer depois de recarregar | OK — confirmado pelo usuário em 03/12/2026, no mesmo percurso de PA65-02 |
| PA65-04 | Paleta por fatia e agrupamento no gráfico de Pizza | OK — confirmado pelo usuário em 03/12/2026 |
| PA65-05 | Cores por faixa no Número | OK — confirmado pelo usuário em 03/12/2026 |
| PA65-06 | Formatação condicional em tabela | OK — confirmado pelo usuário em 03/12/2026 |
| PA65-07 | Escala do mapa de regiões | OK — confirmado pelo usuário em 03/12/2026 |
| PA65-08 | Temas, gráfico estreito e série Outros cartesiana | OK — confirmado pelo usuário em 03/12/2026 no escopo exercitado. Série Outros sem confirmação específica |
| PA65-09 | Cores nas exportações | OK — PNG e PDF confirmados pelo usuário em 03/12/2026 |

Em 03/12/2026, passaram 585 testes em 62 suítes Jest, incluindo a persistência da cor fixa após serialização e seu uso em renderização estática. Um teste foi ignorado pela suíte. O usuário aprovou os nove cenários no escopo exercitado, com PNG e PDF confirmados. O retorno de PA65-08 não discriminou a série cartesiana **Outros**.

### Primeiro grupo — PA65-01 a PA65-05

#### PA65-01 — Duas séries em Barra

**Pré-requisito** — consulta de categorias executada e visualização **Barra** (barras verticais) selecionada.

1. Abra a **engrenagem → Dados**. Deixe `categoria` em **Eixo X**. Em **Eixo Y**, deixe `valor` e clique em **Adicionar outra série** para incluir `outra` se necessário.
2. Clique na amostra de cor ao lado de `valor`. Confira as 30 posições e escolha o vermelho SP. Abra a amostra de `outra` e escolha um azul ou verde.
3. Confira os dois nomes na legenda e os valores no tooltip das barras. Salve a pergunta na coleção de teste.

**Esperado** — o mesmo seletor aparece nas duas séries. Cada série usa a cor escolhida e mantém a categoria, o nome e o valor.

#### PA65-02 — Salvar e reabrir uma cor fixa

**Pré-requisito** — pergunta de Barra salva e adicionada a um dashboard de teste como card da pergunta original.

1. No dashboard em modo de visualização, abra **… → Editar pergunta** no card.
2. Na pergunta, abra **engrenagem → Dados** e confira ou altere as cores. Salve a pergunta, recarregue e confirme a seleção.
3. Volte ao dashboard e confira o card da pergunta. Use PA65-03 para testar uma cor própria do card pelo Visualizer.

**Esperado** — as cores da pergunta persistem ao reabrir. O card da pergunta exibe essas cores quando segue a visualização original.

**Aceite** — o usuário editou a pergunta pelo menu **… do card → Editar pergunta**. No card de Barra, a v65 oferece **Visualize de outra maneira** para a edição local de cores em modo de edição do dashboard. A engrenagem legada aparece somente nos tipos de card elegíveis fora dessa integração com o Visualizer. O teste pelo Visualizer confirmou PA65-03. A substituição de um `accent` herdado por uma cor fixa na composição das configurações do card tem cobertura automatizada.

#### PA65-03 — Cor local do Visualizer

**Pré-requisito** — dashboard de teste editável com uma pergunta de Barra.

1. No dashboard, clique no lápis. Passe o mouse sobre o card e abra **Visualize de outra maneira** ou **Editar visualização**.
2. Na configuração do gráfico no Visualizer, localize as séries em **Dados** e use a amostra de cor de uma série para escolher um tom SP diferente do da pergunta.
3. Aplique a visualização, salve o dashboard e recarregue a página. Reabra o Visualizer do card.

**Esperado** — a cor fixa aparece no card depois de recarregar e no Visualizer ao reabrir. O visual salvo no dashboard pode ter outra cor que a pergunta-fonte. Os valores e as séries permanecem corretos.

#### PA65-04 — Fatias da Pizza

**Pré-requisito** — cópia da consulta de categorias aberta como **Pizza**, em **engrenagem → Dados**.

1. Selecione `categoria` e `valor` como as colunas para os nomes e os valores das fatias.
2. Na lista de fatias, clique na amostra de cor de duas categorias e escolha dois tons SP. Salve e recarregue a pergunta.
3. Na engrenagem, abra **Exibição → Porcentagem mínima de porção** e aumente para 20% para exercitar o agrupamento, caso o controle esteja disponível.

**Esperado** — as fatias editadas mantêm as cores selecionadas. O agrupamento continua aparecendo na legenda quando ativado. O agrupamento **Outros** da Pizza usa a cor padrão do gráfico.

#### PA65-05 — Cores condicionais no Número

**Pré-requisito** — execute `SELECT 25 AS valor;` no Sample Database e escolha **Número**.

1. Abra a **engrenagem → Cores condicionais → Adicione um intervalo**. Use limites que incluam 25, por exemplo de 0 a 30, e escolha a cor pela amostra da faixa.
2. Adicione uma segunda faixa, confira que recebe uma cor válida e remova-a. Mantenha a primeira faixa e salve a pergunta.
3. Recarregue e confira a cor do número e os limites da faixa.

**Esperado** — a faixa oferece a paleta SP, a cor aparece no Número para o valor coberto e os limites permanecem salvos.

**Retorno do primeiro grupo**

```text
PA65-01:
PA65-02:
PA65-03:
PA65-04:
PA65-05:
```

### Segundo grupo — PA65-06 a PA65-09

#### PA65-06 — Formatação condicional em Tabela

**Pré-requisito** — consulta de categorias aberta como **Tabela**.

1. Abra **engrenagem → Formatação condicional → Adicionar uma regra** e selecione a coluna `valor`.
2. Escolha **Cor única → Maior que**, digite **15** e clique na amostra de cor para escolher um tom SP. Confira as células ou linhas que atendem à condição e salve a regra.
3. Abra outra regra em **Gama de cores** e confira as opções de gradiente.

**Esperado** — a regra sólida oferece a paleta SP e destaca os valores 20 e 30. Os gradientes semânticos continuam disponíveis.

#### PA65-07 — Mapa de regiões

**Pré-requisito** — pergunta compatível com mapa, como **People → Resumir → Contagem por State** no Sample Database.

1. Em **Visualização → Mapa**, abra a engrenagem. Em **Tipo de mapa**, escolha **Mapa da região**. Selecione **United States** como mapa, **State** como campo de região e a **Contagem** como campo de métrica.
2. Na configuração de **Cor**, escolha outra base SP e confira a legenda e as regiões.
3. Salve, recarregue e confira um tooltip de região.

**Esperado** — o mapa usa uma escala derivada da base escolhida e a mantém ao recarregar. Região e total exibidos continuam corretos.

#### PA65-08 — Temas, espaço e outras séries

**Pré-requisito** — dashboard com card de cor fixa e pergunta cartesiana com categorias suficientes para testar agrupamento de séries, se disponível.

1. No dashboard, alternando tema claro e escuro, confira a cor fixa salva e a legibilidade do seletor em um card estreito.
2. Na pergunta cartesiana, confira o seletor em **Linha**, **Área**, **Combo** ou no gráfico horizontal, conforme as opções disponíveis.
3. Se uma pergunta existente já mostrar **Outros** nas configurações de séries cartesianas, altere a amostra ao lado dele. A v65 mantém ocultos os controles de limite de categorias. Se **Outros** estiver indisponível, registre esse subcenário como não exercitado.

**Esperado** — a troca de tema mantém a cor fixa. Os seletores aplicáveis exibem as cores SP e o grupo **Outros** cartesiano usa a cor escolhida. Indique as visualizações e os subcenários exercitados.

#### PA65-09 — Exportações e cores

**Pré-requisito** — pergunta e dashboard salvos com pelo menos uma cor SP personalizada.

1. Na pergunta, clique no ícone **Fazer download de resultados** e escolha **PNG**, se disponível. Abra a imagem e confira a cor da série.
2. No dashboard, use **Baixar como PDF**, se disponível, e compare com a cor do card antes da exportação.

**Esperado** — as saídas disponíveis preservam as cores escolhidas, nomes e valores. Informe quais formatos foram conferidos.

**Retorno do segundo grupo**

```text
PA65-06:
PA65-07:
PA65-08:
PA65-09:
```

Use `OK`, `FALHOU` ou `NÃO EXERCITADO`. Informe a etapa ou o formato indisponível em cenários parciais.

## Revisão de incorporação

Use uma cópia isolada do banco de aplicação da v64 e as aplicações hospedeiras de teste dos modos em uso. Mantenha o ambiente de origem disponível para levantar a referência. Registre somente IDs ou títulos internos, modos, estados das flags e resultados. O [registro da revisão](../atualizacao-metabase-sp/reaplicacao-saopaulov65.md#revisão-de-incorporação--v64-para-v65) descreve a matriz de configurações.

| ID | Cenário | Estado |
| --- | --- | --- |
| EMB65-01 | Inventário na v64 | Parcial — versão e estado visível no Admin do Saturno confirmados. Flags de deploy, embeds cadastrados e ambiente do cliente pendentes |
| EMB65-02 | Migração da cópia e configuração legada | Pendente de cópia isolada da v64 |
| EMB65-03 | Troca para a configuração modular | Pendente de cópia isolada da v64 |
| EMB65-04 | Incorporações publicadas nas aplicações hospedeiras | Pendente de ambiente isolado e exemplos ativos. Nenhum exemplo ativo foi identificado no Saturno |

### EMB65-01 — Inventário na v64

**Pré-requisito** — administrador ou inventário sanitizado do ambiente de referência, com as flags efetivas da implantação.

1. No Saturno, abra **Admin → Incorporação**. Veja os métodos habilitados. Em **Incorporações de convidado**, se houver uma aba separada, confira **Incorporações publicadas**. A lista na v64 depende do estado da opção de convidado. Registre se ela estiver indisponível.
2. Abra **Admin → Configuração → Compartilhamento público**. Registre se está habilitado e, quando as listas estiverem disponíveis, a quantidade de perguntas e dashboards compartilhados.
3. Para cada modo em uso, anote um exemplo representativo, se houver, e se ele abre e executa na página hospedeira. Para completar o inventário, confirme com a equipe que publicou a instância quais flags foram definidas no deploy e qual é o tipo do banco de aplicação.

**Esperado** — a referência identifica os modos e recursos a comparar depois do upgrade. Este levantamento é de leitura e pode ser iniciado antes da cópia do banco. [Incorporação na v64](https://dev.saturno.aisolutions.tec.br/dashboards/admin/embedding) · [Compartilhamento público na v64](https://dev.saturno.aisolutions.tec.br/dashboards/admin/settings/public-sharing)

**Retorno de 03/12/2026** — no Saturno, a tela **Sobre** mostrou `v0.64.1-SAOPAULO`, criada em 28/11/2026, hash `db90651`. A captura de **Incorporação** mostrou o modo convidado desabilitado. O usuário informou que o compartilhamento público está habilitado, com listas vazias. A v64 oculta a lista de embeds publicados quando o modo convidado está desligado. O ambiente do cliente, acessível via VDI, ainda precisa de inventário próprio.

### EMB65-02 — Migração com as configurações legadas

**Pré-requisito** — cópia isolada do banco de aplicação da v64, com a configuração de referência e a revisão da v65 a validar.

1. Inicie a v65 apontada para a cópia. Mantenha a configuração de incorporação da v64 nessa primeira subida.
2. Confira o fim das migrações e a inicialização. Compare a configuração efetiva de incorporação modular.
3. No Hub de incorporação da v65, consulte **Segurança** e compare as incorporações de convidado publicadas com o inventário. Compare links públicos separadamente onde houver.

**Esperado** — subida e migrações concluídas. A lista de recursos publicados corresponde à referência no escopo da cópia.

### EMB65-03 — Adotar a flag modular

**Pré-requisito** — cópia isolada validada em EMB65-02 e relação dos modos efetivamente usados.

1. Ajuste a configuração de teste para usar `MB_ENABLE_EMBEDDING_MODULAR` conforme os modos em uso. Remova da configuração de teste `MB_ENABLE_EMBEDDING`, `MB_ENABLE_EMBEDDING_SIMPLE` e `MB_ENABLE_EMBEDDING_STATIC` quando adotar a nova flag.
2. Mantenha ou configure SDK React e full-app conforme o inventário. Confira também as origens e a autenticação desses modos.
3. Reinicie a instância isolada e confira o estado de cada modo na v65.

**Esperado** — inicialização concluída sem conflito de flags. Os modos ativos correspondem ao inventário.

### EMB65-04 — Abrir incorporações existentes

**Pré-requisito** — exemplos representativos de EMB65-01 acessíveis nas páginas hospedeiras de teste, apontadas para a instância isolada.

1. Abra uma pergunta e um dashboard publicados de cada modo em uso, conforme disponível.
2. Confira carregamento, consultas, filtros e parâmetros bloqueados de um embed assinado. Em SDK React ou full-app, confira autenticação e autorização pelo perfil previsto.
3. Registre os modos exercitados e o resultado por exemplo.

**Esperado** — as incorporações existentes abrem na página hospedeira, executam as consultas e preservam as permissões e os parâmetros definidos.

```text
EMB65-01:
EMB65-02:
EMB65-03:
EMB65-04:
```

## Lote 9 — Traduções pt-BR e política SP

Use a `saopaulov65`, com a conta de teste em **Português (Brasil)**. Os catálogos foram regenerados. Reinicie o backend pelo seu terminal e recarregue o navegador. Se o frontend estiver ligado, deixe recompilar os bundles. O roteiro só consulta ou abre configurações e pode ser executado sem salvar formulários.

| ID | Cenário | Estado do aceite |
| --- | --- | --- |
| TS65-01 | Geral em pt-BR e textos de coleta | OK |
| TS65-02 | E-mail e LDAP, conforme disponibilidade | OK parcial. Textos conferidos em pt-BR. Controle de CC/BCC e envio via SMTP sem exercício, sem bloqueio para o aceite local. |
| TS65-03 | String e ajuda local do PostgreSQL | OK |
| TS65-04 | Rótulos, opções e ajuda dos drivers | OK nos três drivers da instância local (MySQL, PostgreSQL e SQLite). Athena, BigQuery, Druid e Snowflake ficaram sem exercício. |
| TS65-05 | Mapas e rótulo de compartilhamento | OK no trecho exercitado. Rótulo e descrição de Mapas confirmados na captura. Compartilhar sem confirmação específica. Cadastro de GeoJSON sem exercício. |
| TS65-06 | Navegação administrativa e páginas comerciais sem recurso | OK. Compartilhamento público acessível pelo fim do menu lateral de Configuração. As cinco rotas redirecionaram para Geral e as ofertas ficaram ocultas. |
| TS65-07 | Uploads e Ajuda | OK |
| TS65-08 | Central de incorporação | OK. Política comercial aprovada e traduções em pt-BR confirmadas no reteste do seletor de áreas, de Primeiros passos e de Segurança. |
| TS65-09 | Introdução, informações do conteúdo e aviso da Lixeira | OK. Trecho opcional da coleção arquivada sem confirmação específica. |

### Primeiro grupo — TS65-01 a TS65-05

#### TS65-01 — Geral em português

**Pré-requisito** — administrador de teste, em **Português (Brasil)**.

1. Abra **Admin → Configuração → Geral**.
2. Procure a configuração da página inicial, **Tabelas e raios-X** e a opção de coleta de uso.
3. Recarregue a página e confira os textos novamente.

**Esperado** — o menu mostra **Geral** e os rótulos ficam em português. A descrição da coleta de dados anônimos termina com um ponto.

#### TS65-02 — E-mail e autenticação LDAP

**Pré-requisito** — administrador com acesso às páginas de configuração. SMTP é necessário apenas para o trecho de destinatários quando a tela depende dele.

1. Abra **Admin → Configuração → E-mail**. Procure **Adicionar destinatários como CC ou BCC**, caso o controle esteja visível.
2. Abra **Configuração → Autenticação → LDAP**. Confira as descrições de atributos, mapeamento de grupos e aviso de salvar configurações.
3. Se uma seção estiver indisponível, registre qual pôde conferir.

**Esperado** — as mensagens disponíveis ficam em pt-BR. Termos técnicos, chaves e exemplos de configuração continuam com seus nomes originais.

#### TS65-03 — PostgreSQL, string e ajuda integrada

**Pré-requisito** — administrador com acesso a **Banco de dados → Adicionar banco de dados**.

1. Selecione **PostgreSQL**. Use a opção de preencher com string de conexão, se o formulário oferecer a escolha.
2. Confira o rótulo **String de conexão (opcional)** e a URI de exemplo.
3. Clique em **A ajuda está aqui** no formulário. Confira as seções de conexão, sincronização e string de conexão. Feche e reabra o painel.

**Esperado** — rótulo e documento de ajuda em português, com exemplos e comandos preservados. O formulário oferece a ajuda integrada.

#### TS65-04 — Metadados de conexão de outros drivers

**Pré-requisito** — cadastro de banco aberto. Use os drivers disponíveis nessa instância.

1. Alterne entre os drivers que a instância oferece. Inclua Athena, BigQuery, Druid ou Snowflake quando disponíveis.
2. Expanda as opções avançadas e observe exemplos de campos como **Região**, **Conjuntos de dados**, **Porta do nó broker** e **Função**.
3. Anote quais drivers abriu e eventual rótulo, descrição ou opção de interface ainda em inglês.

**Esperado** — os textos cobertos pelo catálogo aparecem em pt-BR. Protocolos, variáveis, exemplos e valores enviados pelo formulário permanecem originais.

O formulário usa a lista de drivers disponíveis retornada pelo backend. O comando local usa um perfil sem o alias Clojure `:drivers`. Athena, BigQuery, Druid e Snowflake pertencem aos módulos de drivers incluídos por esse alias e seguem sem cobertura manual nesta instância.

#### TS65-05 — Mapas e Compartilhar

**Pré-requisito** — acesso administrativo a Mapas e a uma pergunta ou dashboard salvo.

1. Abra **Admin → Configuração → Mapas**. Confira o rótulo da URL pública do servidor de blocos e a descrição sobre chaves privadas.
2. Abra uma pergunta ou um dashboard e passe o mouse no ícone de compartilhamento. Abra e feche o menu.

**Esperado** — rótulo e descrição do servidor de mapas em português. O botão de compartilhamento mostra **Compartilhar** e o menu continua disponível.

O modal **Adicione um novo mapa** preenche os dois seletores com as chaves de `properties` do GeoJSON após informar a URL e clicar em **Carregar**. Até carregar um arquivo com essas chaves, os seletores ficam sem opções. Esta etapa de cadastro é independente da conferência dos textos do servidor de blocos.

```text
TS65-01:
TS65-02:
TS65-03:
TS65-04:
TS65-05:
```

### Segundo grupo — TS65-06 a TS65-09

#### TS65-06 — Navegação e menus de administração

**Pré-requisito** — administrador de teste, preferencialmente na edição OSS ou sem as funcionalidades licenciadas das telas em teste.

1. Abra **Admin → Configuração** e confira o menu de administração.
2. Abra **Geral** e **Autenticação**. Abra **Compartilhamento público** no fim do menu lateral principal de **Configuração**, abaixo de **Uploads**.
3. Na mesma instância, abra `/admin/settings/whitelabel`, `/admin/settings/remote-sync`, `/admin/settings/custom-visualizations`, `/admin/settings/cloud` e `/admin/settings/license`, uma por vez, e anote o destino de cada endereço.

**Esperado** — os itens promocionais e o menu Licença ficam ocultos. Páginas estritamente comerciais redirecionam sem loop. Os recursos licenciados habilitados continuam sujeitos aos controles oficiais.

#### TS65-07 — Uploads e Ajuda

**Pré-requisito** — administrador de teste e acesso ao menu de dados.

1. Em **Admin → Configuração → Uploads**, confira a tela de configuração disponível.
2. Volte para a área principal, abra **Adicionar dados** (botão `+` da seção **Dados** na barra lateral, quando disponível) e selecione **CSV**. Confira o estado inicial ou a mensagem de configuração necessária.
3. Abra **Admin → Ajuda**. Confira as opções de diagnóstico e as informações técnicas.

**Esperado** — configuração de Uploads, fluxo de CSV e diagnóstico acessíveis. As ofertas de compra de armazenamento e os links externos de ajuda cobertos pela política ficam ocultos.

#### TS65-08 — Central de incorporação

**Pré-requisito** — administrador de teste com acesso ao Hub de incorporação.

1. Abra o Hub pelo seletor de áreas (ícone de quatro quadrados) ou acesse `/embedding`. Confira as abas de introdução, **Segurança** e **Permissões**.
2. Sem licença para temas, abra diretamente `/embedding/appearance` e confira se termina em `/embedding/security`.
3. Em **Segurança**, confira a opção **Ativar incorporações para convidados**. Volte a `/embedding/get-started`, abra a etapa **Obter trecho de código de incorporação** e feche o assistente sem publicar.

**Esperado** — configurações de segurança e assistente acessíveis. Abas exclusivamente promocionais ficam ocultas e o acesso direto a uma aba coberta pela política abre Segurança. Com a funcionalidade habilitada, a aba correspondente continua disponível.

**Reteste de pt-BR**

1. Com a conta em **Português (Brasil)** e o novo catálogo carregado, abra o seletor de áreas e confira **Central de incorporação**. Abra essa área e confira o mesmo nome no cabeçalho lateral.
2. Abra `/embedding/get-started`. Confira **Primeiros passos**, **Primeiros passos com a incorporação do Metabase**, **Crie sua primeira incorporação** e o texto introdutório. Confira as descrições de **Obter trecho de código de incorporação** e **Configurar IA**.
3. Abra `/embedding/security`. Confira **Ativar incorporação**, a descrição da incorporação modular e **Chave secreta para incorporações de convidados**. Mantenha o estado atual dos controles.

**Esperado** — os rótulos e descrições indicados estão em português no seletor de áreas e nas duas páginas.

**Resultado** — reteste manual em 03/12/2026 aprovado pelo usuário.

#### TS65-09 — Introdução e informações do conteúdo

**Pré-requisito** — aplicação local com uma pergunta salva e acesso à tela de introdução.

1. Acesse `/getting-started` e confira os passos de introdução disponíveis.
2. Abra uma pergunta salva e clique no ícone `ⓘ` de **Mais informações** no cabeçalho.
3. Confira os controles e informações disponíveis para o perfil.
4. Se já houver uma coleção de teste na Lixeira, abra-a e confira o aviso no topo.

**Esperado** — passos de configuração e informações da pergunta continuam disponíveis. Rodapés de ajuda externa e ofertas cobertas pela política ficam ocultos. A coleção arquivada exibe **Esta coleção está no lixo.**

```text
TS65-06:
TS65-07:
TS65-08:
TS65-09:
```

Use `OK`, `FALHOU` ou `NÃO EXERCITADO`. Identifique o trecho pendente em cenários parciais. Testes de envio SMTP, autenticação LDAP real, upload completo, licenças e integração publicada dependem do ambiente. Data Studio, Monitor e transformações terão roteiro próprio.

## Lote 10 — Estúdio de dados, Monitor e transformações

Use a instância local da `saopaulov65` com as alterações recompiladas. Os cinco primeiros cenários podem ser feitos com a configuração local atual. Anote variações de acesso por usuário e licença.

| ID | Cenário | Estado do aceite |
| --- | --- | --- |
| EM65-01 | Brasão e navegação do Estúdio de dados | OK em 04/12/2026, incluindo o reteste do rótulo **Ações de dados**. |
| EM65-02 | Páginas comerciais do Estúdio de dados | OK em 04/12/2026. |
| EM65-03 | Marca e ferramentas do Monitor | OK em 04/12/2026. Captura adicional confirma a abertura dos detalhes de uma tarefa. |
| EM65-04 | Usuário comum e rotas diretas | OK em 04/12/2026. |
| EM65-05 | Configuração e estado de transformações | OK em 04/12/2026 para a tela de ativação com o aviso de banco incompatível. Lista, menu de criação, editor e execução sem exercício. |
| EM65-06 | Lista e editor de transformação com banco elegível | Não exercitado. Transformações seguem desativadas na instância local. Adiado para homologação com banco isolado gravável. |
| EM65-07 | Analista e usuário com permissão de monitoramento | Não exercitado. Sem conta analista ativa na instância local. Perfis de analista e de monitoramento delegado ficam para homologação. |
| EM65-08 | Diagnósticos e Python habilitados por licença | Validação completa não exercitada. A captura cobre o detalhe de uma tarefa do Monitor, registrado em EM65-03. Os recursos licenciados ficam para homologação. |

### Primeiro grupo — EM65-01 a EM65-05

#### EM65-01 — Estúdio de dados

**Pré-requisito** — conta administradora local.

1. No seletor de áreas, abra **Estúdio de dados** e confira o brasão no topo da barra lateral.
2. Clique em **Guia**, **Dados conectados** e **Glossário**. Recolha a barra pelo botão ao lado do brasão. Depois passe o mouse sobre o brasão e expanda novamente.
3. Passe o mouse em um item e use **Tab** para navegar. Confira a distinção entre item ativo e foco de teclado. Se puder alternar o tema no ambiente local, confira claro e escuro.
4. Volte ao **App principal** pelo seletor de áreas.

**Esperado** — marca SP e controles acessíveis. O destaque usa o padrão do menu SP no tema ativo, com ícone na cor da marca e texto legível. A barra recolhida conserva os atalhos disponíveis.

**Reteste de pt-BR** — com uma conta em Português (Brasil), reinicie o backend após a regeneração do catálogo e recarregue a página. Abra o Estúdio de dados e confira **Ações de dados** em **Biblioteca**. Clique no link e confirme o mesmo nome no título da página.

**Resultado do reteste** — OK em 04/12/2026, conforme retorno do usuário.

#### EM65-02 — Rotas sem recurso no Estúdio de dados

**Pré-requisito** — administrador local sem Biblioteca, dependências, visualizador de esquema ou sincronização remota habilitados.

1. Abra o Estúdio de dados. Confira os links funcionais de **Biblioteca**, como **Glossário** e **Snippets de SQL**. Procure o grupo **Ferramentas** quando os dois recursos desse grupo estiverem indisponíveis.
2. Abra `/data-studio/dependencies`, `/data-studio/schema-viewer`, `/data-studio/library` e `/data-studio/git-sync` uma por vez no endereço local.
3. Anote o endereço final de qualquer rota que se comportar de modo diferente.

**Esperado** — o grupo formado apenas por ofertas fica oculto. As rotas dos recursos indisponíveis terminam em `/data-studio/guide` e o Guia abre normalmente. Um recurso licenciado ativo continua acessível conforme as permissões.

#### EM65-03 — Monitor

**Pré-requisito** — administrador local sem diagnóstico premium.

1. No seletor de áreas, entre em **Monitor**. Confira se abre **Tarefas em segundo plano** e se o brasão e o ícone do Monitor aparecem no cabeçalho lateral.
2. Abra **Jobs agendados**, **Logs do aplicativo** e **Gerenciamento de alertas**. Recolha a barra e expanda novamente.
3. Abra diretamente `/monitor/dependency-diagnostics` e `/monitor/errors`. Confira a página final de cada endereço.

**Esperado** — a navegação funcional abre suas telas, inclusive quando a lista estiver vazia. As duas rotas de recursos indisponíveis redirecionam para as tarefas do Monitor. Os controles de navegação continuam acessíveis.

**Evidência adicional em 04/12/2026** — detalhes da tarefa `classify-tables` do Sample Database abriram no Monitor com status **Sucesso**, detalhes em JSON e registros visíveis.

#### EM65-04 — Usuário comum

**Pré-requisito** — conta de teste existente sem papel de administrador ou analista e sem permissão de monitoramento, modelagem ou transformações.

1. Abra uma janela privativa e entre com a conta comum.
2. Abra o seletor de áreas e confira a visibilidade de **Estúdio de dados** e **Monitor**.
3. Abra `/data-studio/guide`, `/monitor` e `/monitor/tasks` diretamente.

**Esperado** — as duas entradas estão ocultas e as três URLs apresentam acesso negado. Se faltar a conta de teste, marque o cenário como não exercitado.

#### EM65-05 — Transformações no ambiente local

**Pré-requisito** — administrador local. O cenário cobre o estado que a instância já tem.

1. No Estúdio de dados, abra **Transformação de dados** ou acesse `/data-studio/transforms`.
2. Se aparecer a tela de ativação ou o aviso de banco incompatível, confira o conteúdo e volte pelo **Guia**. Deixe a configuração no estado atual.
3. Se a lista já estiver disponível, abra **Novo** e confira **Consulta SQL**. Sem o recurso Python, confira a ausência de **Script Python**, biblioteca Python e ofertas. Feche o menu.

**Esperado** — a tela funcional de ativação, conexão necessária ou lista corresponde à instância. A opção SQL fica disponível na lista quando o perfil permite criar. Informe qual estado apareceu. Editor e execução ficam para EM65-06.

**Resultado em 04/12/2026** — captura com **Ativar transformações** e **Nenhuma conexão de banco de dados compatível**. As verificações que exigem banco gravável permanecem em EM65-06.

```yaml
EM65-01:
EM65-02:
EM65-03:
EM65-04:
EM65-05:
```

### Segundo grupo — EM65-06 a EM65-08

#### EM65-06 — Lista, editor e execução

**Pré-requisito** — banco de teste isolado compatível com transformações, com escrita no esquema de teste, recurso habilitado e perfil autorizado.

1. No Estúdio de dados, abra **Transformação de dados → Novo → Consulta SQL**. Selecione o banco isolado e confira se o editor abre.
2. Crie uma transformação de teste que lê uma tabela de teste e grava o resultado em uma nova tabela no esquema isolado. Execute manualmente e confira a tabela criada e a execução na aba **Execuções**.
3. Com uma conta sem permissão para transformar nesse banco, verifique que as ações de edição e execução ficam indisponíveis.

**Esperado** — SQL, gravação, estado da execução e permissão por perfil funcionam. Registre separadamente a abertura do editor e a execução efetiva.

#### EM65-07 — Analista e monitoramento delegado

**Pré-requisito** — conta analista e conta com permissão explícita de monitoramento, sem administração.

1. Entre como analista. Abra os recursos do Estúdio de dados disponíveis ao perfil. Se houver diagnóstico habilitado, acesse o Monitor pelo seletor.
2. Entre com a conta de monitoramento. Abra o Monitor e confira **Tarefas em segundo plano**, jobs e logs.
3. Confira se **Gerenciamento de alertas**, sessões e uso de chaves de API continuam restritos ao administrador.

**Esperado** — as entradas acompanham o que cada perfil consegue abrir e o Monitor inicia em uma seção disponível. A conta de monitoramento mantém as ferramentas concedidas.

#### EM65-08 — Recursos licenciados

**Pré-requisito** — instância de teste com licenças e plugins de diagnósticos, ferramentas do Estúdio de dados ou Python conforme o trecho. Para abrir o editor Python, use um banco compatível e perfil autorizado.

1. Abra os diagnósticos habilitados pelo Monitor. Confira que o link da barra e a rota direta abrem a mesma ferramenta.
2. Abra os recursos habilitados do Estúdio de dados, como Biblioteca, grafo de dependências ou visualizador de esquema.
3. Com o direito a Python, confira **Script Python**, biblioteca e a aba de inspeção quando aplicável. Abra o editor sem publicar alterações.

**Esperado** — funcionalidades habilitadas seguem as permissões oficiais de cada recurso e continuam acessíveis.

```yaml
EM65-06:
EM65-07:
EM65-08:
```

Use `OK`, `FALHOU` ou `NÃO EXERCITADO`. Identifique os trechos parciais.

## Lote 11 — Assinatura institucional

Use a instância local da `saopaulov65` com frontend recompilado e backend reiniciado pelo operador. Use apenas perguntas e dashboards de teste. A composição tem prefixo localizado, brasão SP e o nome **Dashboards SP**. O rodapé de incorporação usa **Desenvolvido por**. Exportações e canais usam **Feito com** em pt-BR.

| ID | Cenário | Estado do aceite |
| --- | --- | --- |
| AS65-01 | Prévia de incorporação de pergunta e dashboard | OK no reteste em 06/12/2026 após resolver a divergência de origem. |
| AS65-02 | Links públicos de teste | OK em 06/12/2026. |
| AS65-03 | PNG e imagem copiada | OK em 06/12/2026 em todos os caminhos relatados. |
| AS65-04 | PDF exportado pelo navegador | OK em 06/12/2026. |
| AS65-05 | PDF gerado pelo servidor | OK em 06/12/2026 com `static-viz` de desenvolvimento e `-J-Xss8m`. Assinatura sem link nas duas páginas e cards renderizados. |
| AS65-06 | Corpo HTML de assinatura e alerta por e-mail e PDF anexo | Não exercitado localmente. Candidato a homologação com SMTP de teste. |
| AS65-07 | Mensagem de assinatura e PDF anexo no Slack | Não exercitado localmente. Candidato a homologação com workspace e canal de teste. |
| AS65-08 | Visibilidade da marca e incorporação hospedada | OK em 06/12/2026 para incorporação de convidado em página hospedeira local, em largura normal e estreita. Ocultação da marca e implantação com prefixo de caminho sem confirmação. |

### Primeiro grupo — AS65-01 a AS65-05

#### AS65-01 — Prévia de incorporação

**Pré-requisito** — conta administradora, uma pergunta com gráfico e um dashboard salvos para teste. Use a incorporação modular já habilitada na instância de teste.

1. No dashboard salvo, abra **Compartilhar → Incorporar**. Escolha a incorporação de convidado, se houver escolha, e localize o rodapé da prévia.
2. Repita com a pergunta salva. Confirme o prefixo **Desenvolvido por**, o brasão e **Dashboards SP**.
3. Diminua a janela do navegador ou a altura disponível para a prévia e confira o rodapé. Se a configuração da prévia oferecer temas, confira claro e escuro.
4. Feche o assistente mantendo o estado de publicação atual.

**Esperado** — o rodapé exibe a assinatura completa, legível, sem link na assinatura e sem corte no painel de prévia. Se a instância bloquear o fluxo pela configuração de incorporação, registre a tela alcançada.

**Retorno em 05/12/2026** — a prévia parou antes de renderizar porque compara protocolo, host e porta. Para retestar pelo endereço local `http://localhost:3002`, ajuste **Admin → Configuração → Geral → URL do site** para esse endereço, recarregue a aba e reabra **Compartilhar → Incorporar**. Se o campo estiver definido via ambiente, ajuste `MB_SITE_URL` ao reiniciar o backend local.

#### AS65-02 — Links públicos

**Pré-requisito** — link público de teste já disponível para uma pergunta ou dashboard, com assinatura visível na instância.

1. Abra o link em uma janela privativa.
2. Confira a assinatura no rodapé. Passe sobre o texto e o brasão e confira que não há link na assinatura.
3. Se houver download permitido nesse link, abra o menu e confira que os formatos previstos continuam disponíveis.

**Esperado** — a assinatura é **Desenvolvido por + brasão SP + Dashboards SP**. A consulta e as ações já permitidas continuam funcionando.

#### AS65-03 — PNG e imagem copiada

**Pré-requisito** — pergunta salva com gráfico e um card de gráfico em dashboard, com download permitido.

1. Abra a pergunta. Use o botão de download de resultados no rodapé e selecione **PNG**.
2. No dashboard, abra o menu `…` de um card e escolha o download em PNG. Confira as duas imagens.
3. Na pergunta, acione a cópia do gráfico para a área de transferência e cole em um editor que aceite imagens.
4. Se conseguir reproduzir uma exportação com conteúdo abaixo de 200 px de largura, confira a faixa reduzida separadamente.

**Esperado** — PNG e imagem copiada mantêm gráfico, legenda e assinatura. Na faixa abaixo de 200 px, o brasão e o nome permanecem e o prefixo é omitido. Informe quais caminhos foram exercitados.

#### AS65-04 — PDF exportado pelo navegador

**Pré-requisito** — dashboard de teste salvo, preferencialmente com várias páginas ao exportar.

1. Abra o dashboard e clique em **Baixar como PDF** no cabeçalho.
2. Abra o PDF. Confira assinatura, leitura dos gráficos e paginação.
3. Passe o mouse sobre a assinatura para verificar se ela contém um link.

**Esperado** — aparece a assinatura SP sem link na área de assinatura. Os gráficos e a paginação seguem legíveis. Registre se o PDF teve mais de uma página.

#### AS65-05 — PDF gerado pelo servidor

**Pré-requisito** — dashboard de teste salvo e sessão administradora local, com backend reiniciado.

1. Abra o dashboard de teste na mesma aba autenticada.
2. Abra DevTools, vá ao Console e execute o trecho abaixo na página do dashboard. O trecho usa o ID numérico da URL e aciona o endpoint de PDF da própria instância.
3. Abra o PDF. Confira o topo direito de cada página e a seleção do texto **Dashboards SP**. Para repetir em Letter, troque `"a4"` por `"letter"`.

```javascript
(async () => {
  const match = location.pathname.match(/\/dashboard\/(\d+)/);
  if (!match) throw new Error("Abra um dashboard salvo com ID numérico.");
  const dashboardId = match[1];
  const appRoot = location.pathname.split("/dashboard/")[0];
  const session = await fetch(`${appRoot}/api/user/current`);
  if (!session.ok) throw new Error("Confira sua sessão local.");
  const headers = { "Content-Type": "application/json" };
  const csrf = session.headers.get("X-Metabase-Anti-CSRF-Token");
  if (csrf) headers["X-Metabase-Anti-CSRF-Token"] = csrf;
  const pdf = await fetch(`${appRoot}/api/dashboard/${dashboardId}/pdf`, {
    method: "POST",
    headers,
    body: JSON.stringify({ paper_size: "a4" }),
  });
  if (!pdf.ok) throw new Error(`O PDF retornou HTTP ${pdf.status}.`);
  const url = URL.createObjectURL(await pdf.blob());
  const download = document.createElement("a");
  download.href = url;
  download.download = `dashboard-${dashboardId}-servidor.pdf`;
  download.click();
  setTimeout(() => URL.revokeObjectURL(url), 60000);
})();
```

**Esperado** — o PDF do servidor abre com o prefixo localizado, brasão vetorial e nome em texto selecionável, sem link na assinatura. O endpoint usa os filtros padrão do dashboard e as permissões da sessão.

**Retorno em 06/12/2026** — o PDF do dashboard 2 tem duas páginas, ambas com **Feito com Dashboards SP** e sem anotações de link. Os cards exibem `[Unable to render this card]`. O checkout local estava sem `resources/frontend_client/app/dist/lib-static-viz.bundle.js`, usado pelo renderizador do servidor. O bundle foi gerado e renderizou um SVG de barras em uma verificação isolada no GraalVM com `-Xss8m`. No reteste do PDF, se o backend registrar `Stack overflow`, acrescente `-Xss8m` às opções da JVM ao reiniciar o backend local. Confira assinatura e cards separadamente.

**Reteste com `static-viz` em 06/12/2026** — `AS65-05_static-viz.pdf` preservou a assinatura sem links nas duas páginas. Restaram dois avisos `[Unable to render this card]` na primeira página, nos cards `NU65-02 AX65` e `AX65-03`. O log da mesma exportação registrou duas ocorrências de `Resource exhausted: Stack overflow`. O endpoint retornou HTTP 200 porque o PDF foi gerado com avisos no lugar dos cards. Para retestar, reinicie o backend local inserindo `-J-Xss8m` entre `clojure` e `-M` no comando atual. Gere novamente o PDF do dashboard 2 e confira os dois cards.

**Reteste com `-J-Xss8m` em 06/12/2026** — aceito pelo usuário. A inspeção visual e a extração de texto de `AS65-05_-J-Xss8m.pdf` confirmaram os cards anteriormente afetados, as duas páginas com **Feito com Dashboards SP**, zero anotações de link e ausência de avisos de card no PDF. O log reportado contém avisos sobre as propriedades CSS `voice-family` e `elevation` e sobre o uso de `sun.misc.Unsafe` pelo Truffle. O ajuste de pilha foi validado para o bundle de desenvolvimento. O comportamento do build de produção segue pendente.

```yaml
AS65-01:
AS65-02:
AS65-03:
AS65-04:
AS65-05:
```

### Segundo grupo — AS65-06 a AS65-08

#### AS65-06 — E-mail e PDF anexo

**Pré-requisito** — ambiente isolado com captura SMTP, destinatário de teste e dashboard e pergunta de teste.

1. Abra o dashboard de teste e acione o envio imediato de uma assinatura por e-mail com PDF anexo.
2. Abra a mensagem capturada e confira corpo HTML e PDF separadamente. Repita com um alerta de pergunta que produza mensagem.
3. Registre quais modelos pôde receber e se o brasão aparece no cliente de teste.

**Esperado** — no corpo de dashboard e alerta, o brasão é incorporado ao e-mail e o nome aparece como texto sem link de marca. O PDF anexo usa a assinatura do servidor.

#### AS65-07 — Slack

**Pré-requisito** — integração autorizada em workspace e canal exclusivos de teste.

1. No dashboard de teste, use o envio imediato de uma assinatura para o canal de teste, com **Enviar dashboard como PDF** desativado.
2. Confira o rodapé nos blocos da mensagem. Depois repita com a opção de PDF ativada e abra o anexo.
3. Registre mensagem e anexo separadamente.

**Esperado** — a mensagem em blocos inclui brasão e texto SP. Se o upload do brasão falhar, a assinatura textual permanece na mensagem. O modo PDF inclui a marca no arquivo enviado.

#### AS65-08 — Visibilidade e ambiente hospedeiro

**Pré-requisito** — página de teste que já incorpore uma pergunta ou um dashboard. A prévia dentro do Metabase foi coberta pelo AS65-01. O controle de visibilidade é necessário apenas para o trecho de ocultação da marca.

Para montar o teste local, use **Compartilhar → Incorporar → Convidado → Obter código** no dashboard de teste publicado. Sirva a página hospedeira em outra porta local com o script `app/embed.js` apontando para a instância. Use um token de convidado recém-gerado e informe-o à página durante o teste. A página local desta rodada foi servida em `http://localhost:8790`, com o Metabase em `http://localhost:3002`.

1. Abra a página hospedeira com a mesma pergunta ou dashboard incorporado. Compare o rodapé, o idioma e as ações permitidas em largura normal e estreita.
2. Se a instância já dispuser de uma configuração autorizada para ocultar a marca, confira que ela some e que o download permitido continua disponível.
3. Confira o brasão em implantação com prefixo de caminho caso esse ambiente esteja disponível.

**Esperado** — a assinatura acompanha os controles de visibilidade e permanece legível nas integrações exercitadas.

**Retorno em 06/12/2026** — o usuário aprovou a incorporação de convidado do dashboard 2 na página local. As duas capturas mostram **Desenvolvido por**, brasão e **Dashboards SP** completos, em largura normal e estreita. A ocultação da marca e a implantação com prefixo de caminho ficaram sem confirmação.

```yaml
AS65-06:
AS65-07:
AS65-08:
```

Use `OK`, `FALHOU` ou `NÃO EXERCITADO` e indique os trechos parciais.

## Lote 12 — Contraste em Permissões por grupo (EDD-1659)

| ID | Cenário | Estado do aceite |
| --- | --- | --- |
| EP65-01 | Nomes dos bancos no tema claro | OK em 07/12/2026. |
| EP65-02 | Nomes dos bancos no tema escuro e acesso ao próximo nível | OK em 07/12/2026. |
| EP65-03 | Navegação equivalente na Central de incorporação | OK em 07/12/2026. |

### EP65-01 — Tema claro

**Pré-requisito** — conta administradora local, tema claro e ao menos um banco, como Sample Database.

1. Abra **Administrador → Permissões → Dados** e selecione um grupo na barra lateral. Se precisar, comece por `/admin/permissions/data/group`.
2. Na tabela central, localize o nome de um banco que pode ser aberto. Confira se o texto sublinhado é legível no fundo da tabela.

**Esperado** — o nome usa a cor de texto principal do tema e o link fica legível.

### EP65-02 — Tema escuro e navegação

**Pré-requisito** — mesma conta e mesmo grupo do cenário anterior, com tema escuro ativo.

1. Volte à lista de bancos do grupo e confira a leitura do nome do banco.
2. Clique no nome. Confira se a tabela passa a mostrar os esquemas ou as tabelas do banco.
3. Volte à lista pelo caminho de navegação. Deixe as opções de permissão como estavam.

**Esperado** — o texto é legível no tema escuro e o clique abre o próximo nível das permissões.

### EP65-03 — Central de incorporação

**Pré-requisito** — acesso administrativo à **Central de incorporação → Permissões**.

1. Abra `/embedding/permissions/data/group` na instância local.
2. Selecione um grupo e confira o nome do Sample Database na tabela. Clique no nome e confira se abre o próximo nível.

**Esperado** — os links usam a cor de marca da Central e a navegação funciona.

```yaml
EP65-01:
EP65-02:
EP65-03:
```

Use `OK`, `FALHOU` ou `NÃO EXERCITADO`. Informe o tema e o grupo se encontrar uma falha.
