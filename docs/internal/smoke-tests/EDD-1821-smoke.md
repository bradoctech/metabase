# Smoke da EDD-1821

Use um ambiente com o build da branch EDD-1821, uma conta administradora e o idioma da interface em **Português (Brasil)**. Em **Configurações da conta → Perfil → Tema** (`/account/profile`), alterne entre **Claro** e **Escuro**. Execute cada cenário nos dois temas e capture o trecho traduzido. Em ambos os temas, o texto deve ficar legível, sem cortes ou sobreposições.

| ID | Cenário | Estado do aceite |
| --- | --- | --- |
| EDD-1821-01 | Parágrafo do Guia do Estúdio | OK |
| EDD-1821-02 | Parágrafo de Persistência do modelo | OK |
| EDD-1821-03 | Estado vazio, menu e listagem de Ações arquivadas | OK no reteste de 09/12/2026 |
| EDD-1821-04 | Link de uso das chaves de API | OK |
| EDD-1821-05 | Opção de Segurança SMTP | OK |
| EDD-1821-06 | Título de incorporações para convidados publicadas | OK nos temas claro e escuro |
| EDD-1821-07 | Configuração de leitura de resultados pelo Metabot | OK nos temas claro e escuro |

## EDD-1821-01 — Guia do Estúdio

**Pré-requisito** — o Guia apresenta a seção **Adicione contexto aos seus dados**.

1. Abra **Configuração → Estúdio de dados → Guia**. Se a barra lateral estiver recolhida, expanda-a pelo ícone ou pelo atalho `[`.
2. Leia e capture o parágrafo **Adicione contexto aos seus dados**.

**Esperado** — o parágrafo inteiro está em pt-BR e mantém **Dados conectados**, **Segmentos** e **Medidas** em destaque.

## EDD-1821-02 — Persistência do modelo

**Pré-requisito** — a página de Persistência do modelo está disponível para o administrador.

1. Abra **Configuração → Administrador → Desempenho → Persistência do modelo**.
2. Leia e capture o parágrafo explicativo. Deixe o controle na posição em que estava ao abrir a página.

**Esperado** — o texto em pt-BR explica a criação de uma tabela por modelo em um schema dedicado, a atualização programada e o uso dessas tabelas pelas perguntas e consultas. O nome do aplicativo aparece no texto.

## EDD-1821-03 — Ações de dados

**Pré-requisito** — o administrador pode abrir `/data-studio/actions` e as listas de ações ativas e arquivadas estão vazias.

1. Abra **Estúdio de dados → Ações de dados** e confira a mensagem da lista vazia.
2. Abra o menu **…** e capture a mensagem e o item do menu.
3. Clique em **Ver ações arquivadas** e confira se a listagem de arquivadas abre.
4. Capture o breadcrumb e a mensagem da lista vazia em `/data-studio/actions/archived`.

**Esperado** — a tela inicial exibe **Consultas que alteram dados**. O item **Ver ações arquivadas** abre a tela com o breadcrumb **Ações de dados → Ações arquivadas** e a mensagem **Nenhuma ação arquivada**. Se houver itens em alguma das listas, registre o estado vazio correspondente como não exercitado.

## EDD-1821-04 — Chaves de API

**Pré-requisito** — o administrador tem acesso à página de chaves de API.

1. Abra **Configuração → Administrador → Configuração → Autenticação → Chaves de API**.
2. Capture e clique em **Ver uso das chaves de API**.

**Esperado** — o link está em pt-BR e abre a tela de uso das chaves de API.

## EDD-1821-05 — Segurança SMTP

**Pré-requisito** — o administrador pode abrir o formulário de SMTP auto-hospedado.

1. Abra **Configuração → Administrador → Configuração → E-mail → Configurar**.
2. Confira e capture as opções em **Segurança SMTP**.
3. Feche o formulário sem salvar.

**Esperado** — a opção **Nenhuma** aparece junto de **SSL**, **TLS** e **STARTTLS**.

## EDD-1821-06 — Segurança da incorporação

**Pré-requisito** — o ambiente já tem pelo menos um dashboard ou uma pergunta publicados para incorporação de convidados.

1. Abra **Central de incorporação → Segurança** (`/embedding/security`).
2. Role até a lista de dashboards e perguntas incorporados e capture apenas o cartão dessa lista.

**Esperado** — o cartão exibe **Incorporações para convidados publicadas** e os itens publicados continuam visíveis.

## EDD-1821-07 — Leitura de resultados pelo Metabot

**Pré-requisito** — a aba **Interno** das configurações do Metabot exibe a opção de leitura de resultados.

1. Abra **Administrador → IA → Configurações de IA** (`/admin/metabot`).
2. Em **Configurações do Metabot → Interno**, leia e capture o título, a descrição e o rótulo da opção de leitura de resultados. Deixe o interruptor na posição inicial.

**Esperado** — aparecem **Permitir que o Metabot leia os resultados das consultas** e **Permitir que o Metabot execute consultas e leia os resultados**. A descrição em pt-BR explica as permissões usadas, o envio das linhas ao provedor de IA e a exceção para Slack e aplicativos incorporados.

## Retorno manual

Em 09/12/2026, o usuário aprovou EDD-1821-01, EDD-1821-02, EDD-1821-04 e EDD-1821-05. Em EDD-1821-03, aprovou a lista ativa e o menu e enviou uma captura da página de arquivadas no tema claro com **Archived actions** no breadcrumb e **No archived actions** no estado vazio.

No reteste de 09/12/2026, o usuário aprovou EDD-1821-03. A captura enviada mostra **Ações de dados → Ações arquivadas** e **Nenhuma ação arquivada** no tema claro. Os cinco cenários iniciais receberam aceite manual.

No complemento ao reteste de EDD-1821-03, o usuário confirmou o tema escuro como OK. A evidência visual enviada corresponde ao tema claro.

Em 09/12/2026, o usuário aprovou EDD-1821-06 e EDD-1821-07 nos temas claro e escuro. As capturas enviadas mostram **Incorporações para convidados publicadas** em Segurança da incorporação e o título, a descrição e o rótulo da opção de leitura de resultados do Metabot em pt-BR. Os sete cenários receberam aceite manual.
