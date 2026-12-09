# Roteiro de smoke e homologação do Metabase SP

Use este roteiro para montar os casos da versão em preparação. Registre os passos e resultados concretos em `docs/internal/smoke-tests/<branch>-smoke.md`. O [roteiro da v65](../smoke-tests/saopaulov65-smoke.md) exemplifica o nível de detalhe. A [checklist de QA da v64](https://github.com/bradoctech/metabase/blob/db90651975e5f34589a5da95f3af15973b166ab5/docs/internal/atualizacao-metabase-sp/checklist-qa-homologacao-saopaulov64.md) é a referência histórica para dados de apoio, perfis e coleta de evidência.

## Escolher os cenários do lote

| Área | O que comprovar |
| --- | --- |
| Inicialização e navegação | Setup ou login, home, sidebar, Lixeira e execução de uma pergunta. Na branch SP, compare também brasão, favicon, Rawline, temas claro e escuro e preferência do sistema. |
| Home e dashboards | Use contas e dados que alcancem Recentes, Populares e X-ray. Confira guarda de permissões, navegação, cartões, títulos longos, tooltips e caminhos sob o prefixo do deploy. |
| Consultas e tabelas | Valide hover e fixação na pergunta e em **Ver registros**. Em cascata, use campos correlacionados e confira os valores apresentados ao selecionar, trocar e remover o filtro anterior. |
| Nulos e indicadores | Use casos com zero real, nulo numérico, nulo textual e consulta sem linhas. Confira tipo e linhas retornados, exibição, exportação aplicável e significado do indicador com produto quando necessário. |
| Gráficos e exportações | Compare eixos e tooltips em gráficos que usem renderizadores diferentes. Confira paleta no gráfico, no dashboard e no Visualizer. Exercite PNG e PDF aplicáveis e verifique os gráficos desenhados no PDF do servidor. |
| Traduções, política SP e permissões | Confira pt-BR em telas novas e nos formulários efetivamente disponíveis. Use os perfis aplicáveis para testar menus, rotas, gates de licença e limites de acesso no Admin, no Estúdio e no Monitor. |
| Incorporação e assinatura | Teste os modos publicados em uso, a prévia e a aplicação hospedeira, com largura normal e estreita. Confira os canais de assinatura separadamente, incluindo PDF de servidor, SMTP e Slack quando aplicáveis. |

Escolha poucos casos com IDs estáveis por lote. Para cada um, registre pré-requisitos, passos numerados, resultado esperado, estado e evidência. Ao solicitar o teste no chat, apresente até cinco cenários por vez e um modelo de retorno por ID. Quando houver nova versão, use smokes anteriores para preparar dados e expectativas e colete o aceite do pacote em teste.

## Homologação do pacote publicado

1. Registre ambiente, URL e prefixo, versão e revisão do JAR, digest publicado e data da rodada. Confirme a correspondência com o pipeline de deploy e a versão em execução. Registre perfil, navegador e fonte de dados quando afetarem o caso.
2. Separe contas de QA por perfil, coleção gravável de teste e dados representativos. Inclua banco gravável para transformações, destinatários SMTP e canal Slack de teste conforme o escopo. Registre dependências por cenário para que os demais lotes possam avançar.
3. Exercite a migração em uma cópia isolada do banco de aplicação da versão anterior. Identifique flags efetivas, permissões e os modos de incorporação em uso. Confira a abertura na aplicação hospedeira e preserve o prefixo da implantação ao testar rotas diretas.
4. Confira a versão publicada com os cenários priorizados para homologação. Para divergências nas consultas, compare a resposta original da API, incluindo `data.rows` e `data.cols` quando presentes, com a exibição e a exportação. Use evidências que mostrem o resultado sem incluir credenciais, tokens ou dados pessoais desnecessários.
5. Consolide a rodada por ID. Use **OK** para os passos aplicáveis conferidos, **FALHOU** para divergências com os pré-requisitos atendidos, **PENDENTE** para execução parcial ou dependência e **NÃO APLICÁVEL** para exclusão confirmada com justificativa. Vincule defeitos aos retestes e à revisão nova. Registre o responsável pela pendência e o parecer no escopo efetivamente validado.

| ID | Resultado | Versão e revisão | Perfil e dados | Evidência ou impedimento | Responsável |
| --- | --- | --- | --- | --- | --- |
| `<ID do roteiro>` | PENDENTE | | | | |
