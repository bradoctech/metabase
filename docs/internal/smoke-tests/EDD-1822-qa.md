# EDD-1822 — Checklist de homologação no DEV

Valide as cores da Administração, dos filtros, do editor SQL e do Monitoramento no [Metabase SP em DEV](https://dev.saturno.aisolutions.tec.br/dashboards/). Os IDs correspondem ao [smoke da branch EDD-1822](./EDD-1822-smoke.md).

## Preparação

- [ ] Em **Sobre**, registre a versão e o hash do build publicado. Confirme que o build inclui as correções da EDD-1822. O commit `52961027eaa` contém os últimos ajustes visuais da branch.
- [ ] Entre com uma conta administradora e use a interface em **Português (Brasil)**. Alterne os temas em **Configurações da conta → Perfil → Tema**.
- [ ] Execute cada cenário nos temas **Claro** e **Escuro**. Registre **OK**, **Falhou** ou **Não exercitado** por tema. Ao anexar capturas, oculte nomes, e-mails e outros dados pessoais. Para falhas, descreva o passo e o resultado observado.

- **Data da execução** —
- **Versão / hash do build** —
- **QA / navegador / viewport** —

## EDD-1822-01 — Coluna Grupos

**Pré-requisito** — ao menos uma pessoa com o rótulo **Administrador** na [listagem de Pessoas](https://dev.saturno.aisolutions.tec.br/dashboards/admin/people).

1. Abra **Administrador → Pessoas → Pessoas** e confira o rótulo **Administrador** na coluna **Grupos**.
2. Abra o seletor da linha e passe o mouse sobre **Administradores**. Confira a marca de seleção. Clique fora para fechar sem alterar a associação.

- [ ] **Claro** — o rótulo e o hover mantêm o azul do tema claro, com texto e marca brancos no item sob o mouse. O seletor abre, fecha e indica a associação atual.
- [ ] **Escuro** — o rótulo e o fundo do item sob o mouse usam azul suave SP (`#ADD7FB`). O texto e a marca no hover são escuros. O seletor abre, fecha e indica a associação atual.

## EDD-1822-02 — Barra superior da Administração

**Pré-requisito** — acesso a **Pessoas** e **Banco de dados** e possibilidade de redimensionar a janela.

1. Em tela larga, abra **Administrador → Pessoas**, passe o mouse sobre **Banco de dados** e clique para trocar de seção.
2. Estreite a janela até aparecer o botão de menu. Abra o menu, confira os itens e volte para **Pessoas**. Capture o menu aberto.

- [ ] **Claro** — barra com fundo `#1A1A1A` e navegação funcional em tela larga e estreita.
- [ ] **Escuro** — barra e menu estreito com fundo azul-marinho SP (`#233254`). Os itens em repouso têm texto branco. No hover e na seleção, o texto é escuro sobre fundo branco. A navegação funciona nas duas larguras.

## EDD-1822-03 — Árvore e barra de edição de permissões

**Pré-requisito** — dois grupos na árvore e um grupo de teste com permissão editável em um banco de teste.

1. Abra **Administrador → Permissões → Dados → Grupos**. Selecione um grupo e passe o mouse sobre outro.
2. Faça uma edição provisória no grupo de teste. Confira a barra de alterações, clique em **Cancelar** e descarte a edição.

- [ ] **Claro** — o grupo sob o mouse tem texto branco sobre fundo cinza-escuro (`#404040`). A edição é descartada.
- [ ] **Escuro** — a linha selecionada e a barra de edição usam azul-marinho SP (`#233254`). A linha sob o mouse tem texto branco sobre azul SP (`#034EA2`). A edição é descartada.

## EDD-1822-04 — Filtros de perguntas

**Pré-requisito** — acesso ao editor visual e à tabela **Products** do Sample Database, ou a uma tabela de teste equivalente com coluna de categoria.

1. Crie uma pergunta no editor visual, adicione um filtro por **Category** e confira a etiqueta na etapa de filtros.
2. Visualize os resultados. Abra o painel pelo contador ao lado de **Filtrar**, confira a etiqueta e troque a categoria. Veja se os resultados acompanham o novo valor.

- [ ] **Claro** — as etiquetas mantêm o azul do tema claro e os resultados refletem o filtro aplicado.
- [ ] **Escuro** — no editor, a etiqueta tem fundo azul suave SP (`#ADD7FB`) e texto escuro. No painel de resultados, o texto é azul suave sobre fundo azulado. Os resultados refletem o filtro aplicado.

## EDD-1822-05 — Realce do editor SQL

**Pré-requisito** — acesso ao editor SQL e a um banco de teste que aceite `SELECT` sem tabela, como o Sample Database.

1. Abra uma nova consulta SQL e digite o trecho abaixo.

   ```sql
   SELECT 1 AS valor WHERE 1 = 1 AND 2 = 2
   ```

2. Confira o realce de `SELECT`, `AS`, `WHERE` e `AND`. Execute a consulta.

- [ ] **Claro** — os quatro termos aparecem em azul SP (`#034EA2`) e a consulta retorna uma linha com `valor = 1`.
- [ ] **Escuro** — os quatro termos aparecem em azul claro SP (`#A1DDF7`) e a consulta retorna uma linha com `valor = 1`.

## EDD-1822-06 — Logs e notificações

**Pré-requisito** — acesso ao Monitoramento. Para logs, use um trecho com realce ANSI roxo na referência. Para Slack, use uma notificação já existente com esse canal, se disponível no DEV.

1. Abra [Logs do aplicativo](https://dev.saturno.aisolutions.tec.br/dashboards/monitor/logs) e compare o mesmo trecho nos dois temas.
2. Se houver uma notificação com canal Slack, abra seus detalhes no [Gerenciamento de alertas](https://dev.saturno.aisolutions.tec.br/dashboards/monitor/notifications) e confira o ícone no cabeçalho.

- [ ] **Logs, claro** — o trecho conserva a cor original e permanece legível.
- [ ] **Logs, escuro** — o trecho de referência antes roxo aparece em azul claro SP (`#A1DDF7`). Se o trecho não estiver disponível, registre **Não exercitado** para a troca de cor ANSI.
- [ ] **Slack, claro** — o ícone conserva a cor original.
- [ ] **Slack, escuro** — o ícone usa azul claro SP (`#A1DDF7`). Se não houver uma notificação com Slack, registre **Não exercitado** para Slack nos dois temas e prossiga com o retorno.

## Retorno para a EDD-1822

Registre os resultados na issue e anexe as capturas pelo ID do cenário, indicando tema e estado observado. Use esta estrutura para o retorno.

```text
Data | Versão / hash | Navegador / viewport
EDD-1822-01 — Claro […] | Escuro […] | Evidências e observações
EDD-1822-02 — Claro […] | Escuro […] | Evidências em tela larga e estreita
EDD-1822-03 — Claro […] | Escuro […] | Evidências e observações
EDD-1822-04 — Claro […] | Escuro […] | Evidências e observações
EDD-1822-05 — Claro […] | Escuro […] | Evidências e observações
EDD-1822-06 — Logs Claro […] / Escuro […] | Slack Claro […] / Escuro […] | Evidências ou motivo da não execução
```
