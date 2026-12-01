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
