# Smoke da EDD-1822

Use o build da branch `EDD-1822`, uma conta administradora e a interface em **Português (Brasil)**. Para alternar o tema, use **Configurações da conta → Perfil → Tema**. Quando houver um build de referência disponível, capture as mesmas áreas antes e depois, omitindo dados pessoais da tabela.

| ID | Cenário | Estado do aceite |
| --- | --- | --- |
| EDD-1822-01 | Resumo e seletor da coluna Grupos | OK nos temas claro e escuro |
| EDD-1822-02 | Barra superior da Administração em tela larga e estreita | OK nos temas claro e escuro |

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

## Retorno manual

Em 13/12/2026, o usuário aprovou EDD-1822-01 e EDD-1822-02 nos temas claro e escuro e enviou três capturas da página **Pessoas** após a correção.

- **EDD-1822-01** — duas capturas no tema escuro mostram o rótulo **Administrador** em azul suave e o seletor fechado e aberto. Com o seletor aberto, **Administradores** aparece com fundo azul suave e marca de seleção escura. A captura no tema claro mostra o rótulo e o seletor aberto, com texto e marca brancos no item destacado.
- **EDD-1822-02** — as capturas em tela larga mostram a barra azul-marinho no tema escuro e a barra de fundo escuro no tema claro, com **Pessoas** selecionado. Duas capturas adicionais de **Configuração → Geral**, em tela estreita, mostram a barra nos dois temas e o botão de menu visível com o menu fechado. A abertura do menu e a troca de seção constam no aceite manual, sem registro em imagem.

Gráficos, links administrativos, etiquetas da página inicial e cabeçalhos de tabela ficam para a revisão do tema escuro com o time de Design System. Esses itens não foram exercitados nesta rodada.

```text
EDD-1822-01 — Claro [OK / falhou / não exercitado] | Escuro [OK / falhou / não exercitado] | evidência e observações
EDD-1822-02 — Claro [OK / falhou / não exercitado] | Escuro [OK / falhou / não exercitado] | evidência e observações sobre tela larga e estreita
```
