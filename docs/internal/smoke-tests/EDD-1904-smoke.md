# Smoke da EDD-1904 — Menu lateral de Permissões

Use um build com a EDD-1904 e uma conta administradora. Para homologar em DEV, confirme a revisão publicada em **Sobre**. Alterne entre **Claro** e **Escuro** em **Configurações da conta → Perfil → Tema**. [Metabase SP em DEV](https://dev.saturno.aisolutions.tec.br/dashboards/)

| ID | Cenário | Estado do aceite |
| --- | --- | --- |
| EDD-1904-01 | Comparação entre Configuração e Permissões por grupo | OK nos temas claro e escuro |
| EDD-1904-02 | Navegação, expansão e cancelamento em Permissões | OK nos temas claro e escuro |

## EDD-1904-01 — Estados do item na visão por grupos

**Pré-requisito** — **Administradores** e **Todos os usuários** aparecem em **Permissões → Dados → Grupos**.

1. Em **Administrador → Configuração**, abra **Geral** e passe o mouse sobre **E-mail** sem clicar. Capture a barra lateral com o item ativo e o item sob o mouse.
2. Em **Administrador → Permissões → Dados → Grupos**, selecione **Administradores**. Passe o mouse sobre **Todos os usuários**, confira qual grupo o painel apresenta e capture a barra lateral.
3. Tire o mouse da linha e clique em **Todos os usuários**. Compare o estado ativo com o anterior. Repita no outro tema.

**Resultado esperado** — Permissões usa o texto sem negrito, os ícones na cor de marca, os fundos cinza e o espaçamento de Configuração. As linhas têm 4 px de intervalo e recuo lateral de 16 px na escala padrão. O item selecionado é destacado pelo fundo, sem contorno de seleção. O hover sozinho preserva o grupo ativo. O clique troca o grupo e atualiza o painel.

## EDD-1904-02 — Navegação e cancelamento em Permissões

**Pré-requisito** — banco de teste com uma entrada expansível e grupo de teste com uma permissão editável.

1. Em **Administrador → Permissões → Dados**, mude para **Banco de dados**. Expanda um banco e navegue até uma entrada filha. Use **Tab** e **Enter** para selecionar um item.
2. Abra **Coleções** e confira o hover e a seleção de um item da árvore.
3. Volte à visão por **Grupos**, faça uma edição provisória no grupo de teste e use **Cancelar** para descartá-la. Confira o valor original. Repita no outro tema.

**Resultado esperado** — as árvores de banco e coleções exibem o mesmo padrão visual da árvore de grupos. O foco continua visível, a expansão e a navegação por teclado funcionam, e a edição descartada preserva a permissão original.

## Retorno manual

Em 15/12/2026, o usuário observou uma diferença no espaçamento entre linhas e pediu a remoção do contorno do item ativo. No reteste, aprovou o EDD-1904-01 nos temas claro e escuro. As três capturas de **Permissões → Dados → Grupos** mostram o espaçamento entre linhas e **Administradores** selecionado pelo fundo, sem contorno. As capturas com hover mostram **Todos os usuários** destacado sem trocar o grupo exibido no painel.

No retorno seguinte, o usuário aprovou o EDD-1904-02 nos temas claro e escuro. As três capturas do tema escuro mostram a tabela **Accounts** selecionada no **Sample Database**, a coleção **Examples** selecionada durante o hover sobre **Smoke Home V65** e a confirmação de alteração de acesso com a opção **Cancelar**. As três capturas do tema claro mostram **Analytic Events** selecionada, a mesma confirmação de alteração de acesso aberta em **Accounts** e a coleção **Examples** selecionada. A navegação por teclado e a conclusão do cancelamento constam no aceite manual.

Registre **OK**, **Falhou** ou **Não exercitado** por tema. Se faltar um pré-requisito, indique qual passo ficou sem exercício. Para EDD-1904-01, anexe a comparação de Configuração e Permissões no mesmo tema.

```text
EDD-1904-01 — Claro […] | Escuro […] | Capturas comparativas e observações
EDD-1904-02 — Claro […] | Escuro […] | Observações por passo
```
