# Smoke da EDD-1822

Use o build da branch `EDD-1822`, uma conta administradora e a interface em **Português (Brasil)**. Para alternar o tema, use **Configurações da conta → Perfil → Tema**. Quando houver um build de referência disponível, capture as mesmas áreas antes e depois, omitindo dados pessoais da tabela.

| ID | Cenário | Estado do aceite |
| --- | --- | --- |
| EDD-1822-01 | Resumo e seletor da coluna Grupos | OK nos temas claro e escuro |
| EDD-1822-02 | Barra superior da Administração em tela larga e estreita | OK nos temas claro e escuro |
| EDD-1822-03 | Árvore e barra de edição de permissões | OK nos temas claro e escuro |
| EDD-1822-04 | Filtros do editor de perguntas | OK nos temas claro e escuro |
| EDD-1822-05 | Realce do editor SQL | OK nos temas claro e escuro |
| EDD-1822-06 | Realce em logs e ícone do Slack em notificações | Logs OK nos temas claro e escuro · Slack não exercitado, dispensado pelo usuário |

## EDD-1822-01 — Coluna Grupos

**Pré-requisito** — pelo menos uma pessoa com a função Administrador aparece em **Administrador → Pessoas → Pessoas** (`/admin/people`).

1. Selecione **Escuro** e abra a listagem de Pessoas. Localize o rótulo **Administrador** na coluna **Grupos**.
2. Abra o seletor dessa linha, passe o mouse sobre **Administradores** e confira a marca de seleção. Clique fora para fechar, sem alterar a associação.
3. Repita no tema **Claro**.

**Resultado esperado** — no escuro, o rótulo usa o azul suave SP (`#ADD7FB`). No hover do menu, texto e marca de seleção ficam escuros sobre o azul suave. No claro, o seletor conserva a aparência anterior. Em ambos os temas, o seletor abre e fecha e indica a associação atual.

## EDD-1822-02 — Barra superior da Administração

**Pré-requisito** — acesso às seções **Pessoas** e **Banco de dados** e possibilidade de redimensionar a janela.

1. No tema **Escuro**, abra a Administração em tela larga e passe o mouse em **Banco de dados** enquanto **Pessoas** está selecionada. Clique para trocar de seção.
2. Reduza a janela até a navegação virar um menu, abra-o e navegue de volta para **Pessoas**.
3. Repita os passos no tema **Claro**.

**Resultado esperado** — no escuro, a barra e o menu estreito usam o azul-marinho SP (`#233254`), com texto branco nos itens em repouso e texto escuro sobre fundo branco no hover e na seleção. No claro, a barra conserva o fundo `#1A1A1A`. Em ambos os temas, a navegação abre a seção correta.

## EDD-1822-03 — Permissões

**Pré-requisito** — conta administradora, ao menos dois grupos na árvore e um grupo comum com acesso editável a um banco de teste.

1. No tema escuro, abra **Administrador → Permissões** na aba de dados, na visão por grupos. Selecione um grupo e passe o mouse sobre outro na árvore.
2. Altere provisoriamente uma configuração editável do grupo de teste. Confira a barra de alterações, clique em **Cancelar** e descarte a edição.
3. Repita no tema claro.

**Resultado esperado** — no escuro, a linha selecionada e a barra de alterações usam azul-marinho SP (`#233254`), e o hover de outra linha tem fundo azul SP (`#034EA2`). No claro, o hover tem fundo cinza-escuro (`#404040`). O texto no hover é branco nos dois temas. O cancelamento descarta a edição.

## EDD-1822-04 — Filtros de perguntas

**Pré-requisito** — acesso ao editor visual de perguntas e à tabela **Products** do Sample Database ou equivalente com uma coluna de categoria.

1. No tema escuro, crie uma pergunta no editor visual e adicione um filtro por categoria. Selecione um valor e confira a etiqueta na etapa de filtros.
2. Visualize os resultados e expanda os filtros pelo contador ao lado de **Filtrar**. Confira a etiqueta no painel de filtros e troque a categoria.
3. Repita no tema claro.

**Resultado esperado** — no escuro, a etiqueta no editor tem fundo azul suave SP (`#ADD7FB`) com texto escuro. No painel de filtros, o texto usa azul suave sobre fundo azulado. No claro, as etiquetas conservam o azul anterior. Nos dois temas, os resultados refletem a categoria escolhida.

## EDD-1822-05 — Realce de SQL

**Pré-requisito** — acesso ao editor SQL e a um banco de teste que aceite `SELECT` sem tabela, como o Sample Database.

1. No tema escuro, abra uma nova consulta SQL e digite `SELECT 1 AS valor WHERE 1 = 1 AND 2 = 2`.
2. Confira o realce das palavras-chave e execute a consulta.
3. Repita no tema claro.

**Resultado esperado** — as palavras-chave e os operadores lógicos aparecem em azul SP (`#034EA2`) no claro e em azul claro SP (`#A1DDF7`) no escuro. A consulta retorna uma linha com `valor = 1` nos dois temas.

## EDD-1822-06 — Logs e notificações

**Pré-requisito** — cada subcenário depende de acesso ao Monitoramento, além de um trecho de log com cor ANSI roxa ou de uma notificação existente com canal Slack, respectivamente.

1. Em `/monitor/logs`, localize o trecho de referência e compare o realce nos temas claro e escuro.
2. Em `/monitor/notifications`, abra o detalhe da notificação e compare a cor do ícone do canal Slack no cabeçalho nos dois temas.
3. Se faltar acesso ou dado de teste, registre o subcenário correspondente como não exercitado.

**Resultado esperado** — no escuro, os trechos antes roxos e o ícone do canal Slack usam azul claro SP (`#A1DDF7`). No claro, conservam as cores anteriores.

## Retorno manual

Em 13/12/2026, o usuário aprovou EDD-1822-01 e EDD-1822-02 nos temas claro e escuro e enviou três capturas da página **Pessoas** após a correção.

- **EDD-1822-01** — duas capturas no tema escuro mostram o rótulo **Administrador** em azul suave e o seletor fechado e aberto. Com o seletor aberto, **Administradores** aparece com fundo azul suave e marca de seleção escura. A captura no tema claro mostra o rótulo e o seletor aberto, com texto e marca brancos no item destacado.
- **EDD-1822-02** — as capturas em tela larga mostram a barra azul-marinho no tema escuro e a barra de fundo escuro no tema claro, com **Pessoas** selecionado. Duas capturas adicionais de **Configuração → Geral**, em tela estreita, mostram a barra nos dois temas e o botão de menu visível com o menu fechado. A abertura do menu e a troca de seção constam no aceite manual, sem registro em imagem.

Gráficos, links administrativos, etiquetas da página inicial e cabeçalhos de tabela ficam para a revisão do tema escuro com o time de Design System. Esses itens não foram exercitados nesta rodada.

Em 14/12/2026, o usuário enviou capturas dos cenários EDD-1822-03 a EDD-1822-06 e retornou por tema.

- **EDD-1822-03** — escuro aprovado no primeiro teste. No claro, o usuário solicitou texto branco no hover e aprovou o reteste de 14/12/2026. A nova captura mostra **Todos os usuários** em branco sobre o fundo cinza-escuro do hover.
- **EDD-1822-04** — claro e escuro aprovados. As capturas mostram o filtro por intervalo de preço no painel de resultados de **Products**.
- **EDD-1822-05** — escuro aprovado no primeiro teste, com captura do resultado `1`. No claro, a primeira captura mostrou as palavras-chave em roxo. No reteste de 14/12/2026, o usuário aprovou a correção e enviou uma captura com `SELECT`, `AS`, `WHERE` e `AND` em azul SP e o resultado `1`.
- **EDD-1822-06** — logs aprovados nos dois temas, com capturas. O subcenário Slack foi dispensado pelo usuário por falta de alertas ou notificações no ambiente e segue como não exercitado em ambos os temas.

```text
EDD-1822-01 — Claro [OK / falhou / não exercitado] | Escuro [OK / falhou / não exercitado] | evidência e observações
EDD-1822-02 — Claro [OK / falhou / não exercitado] | Escuro [OK / falhou / não exercitado] | evidência e observações sobre tela larga e estreita
EDD-1822-03 — Claro [OK / falhou / não exercitado] | Escuro [OK / falhou / não exercitado] | evidência e observações
EDD-1822-04 — Claro [OK / falhou / não exercitado] | Escuro [OK / falhou / não exercitado] | evidência e observações
EDD-1822-05 — Claro [OK / falhou / não exercitado] | Escuro [OK / falhou / não exercitado] | evidência e observações
EDD-1822-06 — Logs [Claro / Escuro] | Slack [Claro / Escuro] | OK, falhou ou não exercitado por tema
```
