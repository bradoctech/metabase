# Dashboards SP — Atualização da versão 64 para a 65 (cliente)

> Exportação em Markdown da página do Confluence da AIS (ID 491226870, versão 4), gerada em 16/12/2026 para conferência. O texto abaixo reproduz a página publicada; os colchetes como **[Concluída]** são os selos de situação, e **[IMAGEM n: inserir]** são os espaços reservados para as imagens. O sumário automático da página foi omitido.

**Projeto Trilha de Conformidade** | 15 de dezembro de 2026 | Metabase 65 | Pacote: `v0.65.7.4-SAOPAULO` (criado em 2026-12-15, hash `a6f3e67`) | Implantação na PRODESP: em preparação

**[64 → 65]**  **[Implantação em preparação]** 

## Resumo executivo

A atualização dos Dashboards SP para a versão 65 do Metabase integra o ciclo contínuo de sustentação preventiva e evolutiva da solução, com foco na preservação dos investimentos realizados pelo Estado, na continuidade operacional e na incorporação controlada de melhorias tecnológicas.

**Principais indicadores da entrega**

| **12** lotes de reaplicação de customizações | **10** áreas da solução com customizações reaplicadas | **67+** cenários de aceite manual aprovados | **5** correções específicas realizadas pelo consórcio |
|---|---|---|---|

Os resultados demonstram a abrangência do trabalho de sustentação necessário para incorporar a evolução tecnológica da plataforma, preservando as características institucionais e funcionais da solução disponibilizada ao Estado.

### Situação da entrega

| Entrega | Situação |
|---|---|
| **Atualização da base tecnológica** | **[Concluída]** |
| **Reaplicação das customizações** | **[Concluída]** |
| **Testes internos no escopo documentado** | **[Concluídos]** |
| **Empacotamento da versão** | **[Concluído]** |
| **Implantação na PRODESP** | **[Em preparação]** |
| **Validação com dados e perfis reais** | **[A confirmar]** |
| **Validações complementares de QA** | **[Em andamento]** |

### Síntese

| Tema | Síntese |
|---|---|
| **Valor entregue ao Estado** | A plataforma do Dashboards SP foi atualizada para o Metabase 65 sem reconstrução da solução existente, com melhorias de usabilidade, estabilidade e segurança. A implantação na PRODESP está em preparação e será registrada conforme a situação real. |
| **Investimentos e funcionalidades preservados** | As customizações do Dashboards SP foram reaplicadas em 12 lotes, cobrindo 10 áreas da solução (identidade institucional, página inicial, dashboards, tabelas, filtros, gráficos, traduções, Estúdio de dados e Monitor, assinatura institucional e permissões), com 67 ou mais cenários de aceite manual aprovados. |
| **Riscos que buscamos mitigar** | Defasagem tecnológica; perda ou descaracterização de customizações; regressões nas funcionalidades existentes; incompatibilidades com integrações e controles de acesso; perda de perguntas e painéis existentes; alteração indevida nas opções de incorporação. A mitigação combina testes por lote, verificação prévia do pacote, teste de continuidade com base preexistente e conferência no ambiente da PRODESP. O que depende do ambiente da PRODESP segue como “a confirmar no ambiente da PRODESP”. |
| **Trabalho especializado do consórcio** | Inventário e reaplicação seletiva das customizações, adaptação a telas e componentes novos da versão, 5 correções feitas diretamente pelo consórcio, ajustes de tradução (129 entradas, 7 correções e 11 entradas novas) e verificação automatizada do pacote. |
| **Indicadores e evidências** | Os indicadores estão em “Indicadores da entrega” e as imagens, em “Evidências da execução”. O que ainda não foi medido está declarado como a confirmar. |

Como ler este documento: em cada tabela de recursos, a primeira coluna mostra o que o Metabase disponibilizou, a segunda o que o consórcio precisou fazer para incorporar essa evolução e a terceira o benefício para o Estado. O trabalho do consórcio e o benefício são o foco da sustentação.

## Por que atualizamos

Como parte da sustentação preventiva e evolutiva dos Dashboards SP, o consórcio realizou a atualização da plataforma tecnológica para o Metabase 65, reduzindo os riscos associados à defasagem tecnológica e incorporando melhorias de segurança, estabilidade e usabilidade, sem a necessidade de reconstrução da solução existente.

A versão 64 consolidou a base de segurança; a versão 65 acrescenta recursos que o usuário vê em tela, correções de estabilidade e desempenho e uma base preparada para estudos futuros. A política do consórcio é manter o ambiente atualizado conforme o Metabase lança novas versões. Esta atualização é uma etapa dessa linha: cada nova versão passa pela reaplicação da identidade SP, pelos testes por cenário e pela validação antes de chegar ao ambiente. 

[Notas da versão 65 do Metabase](https://www.metabase.com/releases/metabase-65)

## Trabalho executado pelo consórcio

- **Inventário e reaplicação de customizações.** Para preservar o investimento já realizado pelo Estado de São Paulo, a equipe identificou, adaptou e testou as customizações existentes, buscando assegurar que a evolução da plataforma não comprometa as funcionalidades, a identidade institucional e as características específicas da solução. A reaplicação foi feita em 12 lotes, cada um com seu roteiro de teste: tema, marca, login e navegação; página inicial; dashboards; tabelas; filtros em cascata e valores nulos; eixos, dicas e paleta SP dos gráficos; traduções e política SP; Estúdio de dados e Monitor; assinatura institucional; e permissões por grupo. Brasão, tipografia, paletas institucionais e traduções foram conferidos nas telas exercitadas.
- **Adequação de componentes à versão 65.** A equipe adaptou a identidade SP a telas e componentes novos da versão: a Central de incorporação (em português e sem ofertas comerciais), o Estúdio de dados e o Monitor (marca e navegação SP) e os componentes de página inicial, de indicadores numéricos e de tabela. Os títulos longos na página inicial continuam contidos no card, com o nome completo ao passar o cursor.
- **Correções de tradução e legibilidade.** A equipe identificou e corrigiu inconsistências de tradução introduzidas pela evolução da plataforma, preservando a experiência dos usuários brasileiros e a padronização institucional da solução. Sete cenários relacionados às traduções foram validados e aceitos em 09/12/2026. Também ajustou a legibilidade do tema escuro, com os azuis da paleta SP na barra da Administração, nos filtros e no realce de SQL e logs, e deixou os nomes dos bancos em Permissões por grupo legíveis nos temas claro e escuro. O menu lateral de Permissões (árvore de grupos) foi padronizado no padrão visual das telas de Configuração, nos temas claro e escuro, com o mesmo fundo de hover e de seleção, espaçamento e recuo, rótulos com peso regular, ícones na cor de marca e item ativo destacado pelo fundo. Essa padronização substitui o ajuste anterior da árvore, e dois cenários foram aprovados nos dois temas nos testes locais, com validação de QA em DEV em andamento.
- **Prevenção de regressões.** Antes da atualização do ambiente da PRODESP, a equipe realizou verificações preventivas de compatibilidade e funcionamento, reduzindo o risco de introdução de falhas nas funcionalidades existentes e contribuindo para uma atualização controlada do ambiente. Isso incluiu compilar a aplicação e o pacote executável, executar testes automatizados direcionados em cada lote e verificar o pacote e a imagem de publicação de forma automatizada, com inicialização em banco isolado. O pacote foi identificado pela versão e pelo hash para dar rastreabilidade à publicação.

## Impactos avaliados na Trilha de Conformidade

A tabela abaixo diferencia o que já foi observado nos testes e nos ambientes de validação do que ainda depende de verificação com clientes da API, fontes reais, painéis existentes e filtros de competência e unidade.

| Área | O que foi avaliado | Resultado e alcance |
|---|---|---|
| **API, integrações e permissões** | Mudanças nos mecanismos de integração e controle de acesso da nova versão: endpoints sem uso pela aplicação foram removidos (passam a retornar 404), o endpoint MCP deixou de aceitar sessões e chaves de API, ações passam a ser exclusivas de administradores e não podem ser usadas por quem tem acesso filtrado por segurança de linha ou coluna, e conexões com os caracteres ? & ; # em host, porta, banco, catálogo ou conta são recusadas. | A equipe realizou uma análise preventiva dessas mudanças, identificando pontos que demandam atenção antes da conclusão da implantação. Essa atuação busca reduzir o risco de incompatibilidades com sistemas integrados e preservar os controles de acesso às informações. A navegação carregou nos cenários exercitados com administrador e usuário comum. As verificações específicas das integrações externas serão complementadas no ambiente da PRODESP. |
| **Conexões e drivers** | Formulários de conexão em português (174 mensagens conferidas) e consultas ao banco de exemplo. | Consultas de demonstração concluídas no escopo local. As conexões reais e eventual necessidade de adequação devem ser confirmadas com o inventário de fontes da Trilha de Conformidade. |
| **Painéis e indicadores** | Visualização de painéis, diferença entre indicador zerado e consulta sem linhas e continuidade dos itens criados antes da atualização. | A equipe realizou testes de continuidade utilizando uma base preexistente, verificando a preservação dos objetos analíticos após a atualização. No ambiente interno de testes, em 15/12/2026, uma pergunta criada em 27/11/2026 retornou 1.109 linhas em 951 ms na versão 65. Essa validação contribui para proteger o trabalho já realizado pelos usuários e reduzir o risco de perda de ativos analíticos. A confirmação dos resultados dos painéis com dados reais será realizada no ambiente da PRODESP. |
| **Exportação e assinatura** | Conteúdo em PNG e PDF exportados pelo menu, PDF gerado no servidor, prévia e rodapé de incorporação, e-mail e Slack. | A marca institucional foi confirmada nos fluxos exercitados localmente. A confirmação de envios programados por e-mail e Slack depende da configuração e da validação do canal. |
| **Incorporação** | A versão 65 reúne as opções de incorporação modular e de convidado em um único controle e traz a nova Central de incorporação. | No ambiente da PRODESP, ainda na versão 64, a incorporação de convidado está habilitada, a chave de incorporação está configurada e nenhum painel ou pergunta está publicado como incorporado. Após a atualização, será conferido que a incorporação de convidado continua habilitada e que a chave é a mesma. |

## Recursos da plataforma e aplicação na Trilha de Conformidade

A tabela separa três coisas: o que o Metabase disponibilizou, o que o consórcio precisou fazer para incorporar essa evolução ao Dashboards SP e o benefício que esse trabalho traz ao Estado. Os recursos estão agrupados entre os que aparecem em tela e os que a versão melhora sem aparecer em tela.

| 1. O que o Metabase disponibilizou | 2. O que o consórcio fez para incorporar | 3. Benefício ao Estado |
|---|---|---|
| **Em tela: eventos em dashboards, com marcadores nas séries temporais e painel de eventos, inclusive em links públicos e incorporações (leitura).** | Reaplicou o estilo SP em cards e cabeçalhos dos dashboards (5 cenários aprovados). A demonstração do recurso com uma linha do tempo cadastrada fica a confirmar. | Contextualizar picos e quedas das séries temporais com marcos cadastrados. |
| **Em tela: nova interface de filtros no nível do card, com seletor de data renovado.** | Reaplicou os dashboards sobre a nova base e conferiu os filtros em cascata do editor de perguntas (5 cenários cada). | Aplicar filtros diretamente no card nos painéis com filtros de período. |
| **Em tela: esqueleto de carregamento no lugar do indicador giratório, abas com divisor único, barra de filtros fixa sem borda residual e valores longos truncados em Número e Tendência.** | Adaptou o tratamento de valores nulos e os componentes de Número e Tendência ao componente novo, com 570 testes automatizados e 5 cenários aprovados. | Abertura de painéis mais clara e acabamento visual consistente, com a identidade SP preservada. |
| **Em tela: assunto personalizado nos e-mails de assinatura, estilo de duração, rótulo próprio no eixo y direito, quebras de linha em tabelas, busca no seletor de colunas e botão Testar conexão na Administração.** | Reaplicou a assinatura institucional em e-mail e Slack (corpo HTML conferido localmente; envio real a confirmar) e os eixos e dicas dos gráficos em português (5 cenários aprovados). | Diferenciar envios programados e ampliar as opções de formatação, consulta e administração. |
| **Sem efeito visível em tela: filtros vinculados com a chave estrangeira correta e sem multiplicação de linhas; clique após drill-through; cards que não se espalham ao carregar; texto cortado corrigido.** | Verificou a convivência dessas correções com os filtros em cascata reaplicados antes de publicar o pacote. | Filtros vinculados mais confiáveis e rápidos e menos falhas de acabamento nos painéis. |
| **Sem efeito visível em tela: carregamento mais rápido do aplicativo, rolagem horizontal de tabelas sem acionar o botão voltar do navegador e correções de segurança e estabilidade (1 mitigação de vulnerabilidade, 2 correções de acesso e senha e 114 correções de erros nas notas da base).** | Incorporou a base atualizada em lotes, com verificação automatizada do pacote e da imagem de publicação (candidato de 14/12/2026); o pacote final de 15/12/2026 foi gerado com sucesso. | Mais estabilidade e segurança na base atualizada. Não houve medição antes e depois, portanto não há percentual de ganho a declarar. |
| **Consórcio: adequação de títulos longos na página inicial, reaplicação da identidade SP, adaptação da assinatura nas exportações e na incorporação e padronização do menu lateral de Permissões.** | Executou o inventário, a reaplicação em 12 lotes e as 5 correções feitas diretamente pelo consórcio. | Preservar a leitura dos nomes dos painéis, a consistência da navegação da Administração nos temas claro e escuro e a identidade institucional quando as análises circulam fora da aplicação. |

IA e MCP são capacidades da plataforma Metabase. O ambiente não tem provedor de IA conectado, e o Metabot não está habilitado. Os recursos da versão 65 nessa área, como o Metabot respondendo com o resultado da consulta, a exploração guiada de perguntas amplas e o provedor de modelos hospedado pelo próprio cliente, constituem oportunidades futuras e habilitam estudos, não são ganho entregue. Existe um estudo de viabilidade de uma IA própria dentro da VDI, sem enviar dados a IAs de mercado, possivelmente por MCP, sem prazo nem compromisso. Uma eventual adoção na Trilha de Conformidade depende de configuração, avaliação de segurança e validação dos casos de uso, acessos e dados envolvidos.

[Metabase 64](https://www.metabase.com/releases/metabase-64) · [Metabase 65](https://www.metabase.com/releases/metabase-65)

## Indicadores da entrega

Os números abaixo vêm dos registros do trabalho. Onde não há medição, o texto não apresenta percentual.

| Indicador | Resultado | Observação |
|---|---|---|
| **Lotes de reaplicação das customizações** | 12 | Cada lote com roteiro de teste próprio, mais uma revisão específica de incorporação. |
| **Áreas da solução com customização reaplicada** | 10 | Identidade, página inicial, dashboards, tabelas, filtros e valores nulos, gráficos, traduções, Estúdio de dados e Monitor, assinatura institucional e permissões por grupo. |
| **Cenários de aceite manual aprovados** | 67 ou mais | Em 10 dos 12 lotes e nas três correções posteriores (traduções, contraste do tema escuro e menu lateral de Permissões). Outros 5 cenários (Estúdio de dados e Monitor, e-mail e Slack reais) seguem para confirmação no ambiente da PRODESP. |
| **Testes automatizados direcionados** | 19 a 1.004 por lote | Executados nos lotes com contagem registrada, além de 157 testes de frontend e 22 de backend na revisão de incorporação. |
| **Ajustes de tradução** | 129 entradas, 7 correções e 11 entradas novas | As 11 entradas são da Central de incorporação; 174 mensagens de conexão foram conferidas em pt-BR. |
| **Correções feitas diretamente pelo consórcio** | 5 | Títulos longos na página inicial, nomes de bancos em Permissões, textos em português, contraste do tema escuro e padronização do menu lateral de Permissões nos temas claro e escuro, no padrão das telas de Configuração. As de contraste e de menu lateral de Permissões foram aprovadas nos testes locais e seguem em validação de QA em DEV. |
| **Correções de segurança da plataforma incorporadas** | 1 mitigação de vulnerabilidade e 2 correções de acesso e senha | Registradas nas notas das versões 65.0 a 65.7 (base da entrega): mitigação de CVE, rejeição da senha atual na redefinição e consultas de valores de campo para usuários com acesso filtrado. |
| **Correções de erros da plataforma nas notas da base** | 114 | Itens de correção das versões 65.0 a 65.7. Nem todos se aplicam às funcionalidades em uso no Dashboards SP. |
| **Continuidade de itens existentes** | 1.109 linhas em 951 ms | Pergunta criada em 27/11/2026 aberta na versão 65, no ambiente interno de testes. |
| **Verificação automatizada do pacote** | Aprovada para o candidato de 14/12/2026; pacote final de 15/12/2026 gerado com sucesso | Imagem, pacote executável e inicialização em banco isolado verificados no candidato de 14/12/2026. O pacote final de 15/12/2026 foi gerado com sucesso e publicado no ambiente interno de testes; o registro da verificação automatizada completa desse pacote será acrescentado quando estiver disponível. |

## Validação e situação da implantação

Os testes cobriram navegação, acessos, drivers, exportações, incorporação e a continuidade de uma base existente. As verificações com clientes da API, fontes reais, painéis existentes e filtros de competência e unidade seguem no ambiente da PRODESP. Onde ainda não houver evidência, o resultado é indicado como “a confirmar no ambiente da PRODESP”.

| Cenário | Resultado esperado | Resultado obtido | Ambiente |
|---|---|---|---|
| **Navegação e identidade SP** | Aplicação abre com navegação e marca visíveis. | Cenários exercitados aprovados. | Teste local |
| **Título longo na página inicial** | Título contido no card e acessível por inteiro. | Reticências e nome completo ao passar o cursor confirmados. | Teste local |
| **Perfis autorizados** | Áreas disponíveis conforme o perfil testado. | Cenários locais de acesso exercitados com administrador e usuário comum. Perfis com banco gravável e acesso ao Estúdio de dados e ao Monitor a confirmar. | Teste local |
| **Exportação e assinatura** | Conteúdo legível e assinatura institucional nos destinos exercitados. | PNG, PDF do menu, PDF do servidor e prévia de incorporação conferidos. Envio real por e-mail e Slack a confirmar. | Teste local |
| **Textos em português e contraste no tema escuro** | Textos integralmente em português e contraste legível nos temas claro e escuro. | Aprovado nos testes locais; sete cenários de tradução aceitos em 09/12/2026. O menu lateral de Permissões foi aprovado nos temas claro e escuro nos testes locais. Validações complementares de QA em DEV em andamento. | Teste local e ambiente interno |
| **Continuidade de uma base existente** | Itens criados antes da atualização continuam presentes e carregam. | Itens preservados; pergunta de 27/11/2026 retornou 1.109 linhas em 951 ms em 15/12/2026. Resultados com dados reais a confirmar no ambiente da PRODESP. | Ambiente interno de testes |
| **Incorporação** | Configurações de incorporação preservadas na atualização. | Conferido na versão atual: convidado habilitado, chave de incorporação configurada e nada publicado. Conferência pós-atualização a confirmar. | Ambiente da PRODESP |
| **Painéis existentes, fontes reais e filtros de competência e unidade** | Consultas executam e retornam os valores esperados com os recortes e acessos definidos. | a confirmar no ambiente da PRODESP | Ambiente da PRODESP |

A atualização da base, a adequação das customizações e os testes foram concluídos no escopo documentado. A versão atualizada foi validada no ambiente interno de testes no escopo documentado; a implantação na PRODESP está em preparação e será registrada conforme a situação real. A validação com dados e perfis da Trilha de Conformidade faz parte da etapa nas VDIs, onde o cliente acessa e valida.

### Versão preparada para o ambiente da PRODESP

**[Publicado no ambiente interno]**  **[Implantação em preparação]**  **Pacote final:** `v0.65.7.4-SAOPAULO`, criado em 15/12/2026 (`2026-12-15`), hash `a6f3e67`, publicado no ambiente interno de testes e exibido na tela Sobre. A validação de QA está em andamento. A implantação na PRODESP segue em preparação e será atualizada conforme a situação real.

### Pré-requisitos da atualização

- **Backup do banco de aplicação da versão 64** antes da atualização das VDIs, com rollback possível. A AI Solutions orienta o responsável da PRODESP.
- **Incorporação:** após a atualização, conferir no administrador do Metabase que a incorporação de convidado continua habilitada e que a chave de incorporação é a mesma. A lista das variáveis de ambiente fica com o responsável pela instalação na PRODESP.

## Evidências da execução

As capturas de demonstração usarão dados de exemplo e ilustrarão o comportamento da versão atualizada. Os espaços abaixo estão reservados para as imagens, que serão inseridas antes do envio deste documento; quando há comparação, as imagens de antes e depois ficam lado a lado. Evidências que dependem de validações ainda pendentes, como a conferência posterior à implantação na PRODESP, serão incluídas somente após a confirmação.

### Versão instalada (tela Sobre)

**[IMAGEM 1: inserir]**

**Legenda:** Identificação do pacote final v0.65.7.4-SAOPAULO (criado em 15/12/2026, hash a6f3e67) na tela Sobre do ambiente interno de testes, dando rastreabilidade ao pacote antes da implantação na PRODESP.

### Página inicial e títulos longos

**[IMAGEM 2: inserir]**

**Legenda:** Preservação da legibilidade dos títulos na página inicial após a atualização tecnológica, com o nome completo acessível ao passar o cursor.

### Traduções: antes e depois

| Antes | Depois |
|---|---|
| **[IMAGEM 3: inserir]** | **[IMAGEM 4: inserir]** |

**Legenda:** Correção de inconsistências de tradução introduzidas pela atualização tecnológica, preservando a padronização em português da solução disponibilizada aos usuários do Estado.

### Contraste no tema escuro: antes e depois

| Antes | Depois |
|---|---|
| **[IMAGEM 5: inserir]** | **[IMAGEM 6: inserir]** |

**Legenda:** Correção de problemas de legibilidade identificados durante a atualização, preservando a experiência de utilização nos temas claro e escuro.

### Menu lateral de Permissões nos temas claro e escuro

**[IMAGEM 7: inserir]**

**Legenda:** Padronização visual do menu lateral de Permissões com o de Configuração, preservando a legibilidade e a consistência da navegação nos temas claro e escuro.

### Continuidade de pergunta e painel preexistentes

**[IMAGEM 8: inserir]**

**Legenda:** Validação da continuidade dos objetos analíticos preexistentes no ambiente interno de testes, contribuindo para a preservação do trabalho já realizado pelos usuários.

### Identidade institucional nos dashboards

**[IMAGEM 9: inserir]**

**Legenda:** Preservação da identidade institucional do Estado de São Paulo após a atualização tecnológica, demonstrando a continuidade das customizações realizadas na solução.

### PDF exportado com a assinatura Dashboards SP

**[IMAGEM 10: inserir]**

**Legenda:** Preservação da identidade institucional nos documentos compartilhados fora da aplicação: o PDF exportado mantém o brasão e a assinatura do Dashboards SP.

### Prévia de painel incorporado

**[IMAGEM 11: inserir]**

**Legenda:** Continuidade da assinatura institucional nos painéis incorporados, preservando a identidade do Dashboards SP após a atualização.

### Incorporação: antes e depois da atualização

| Antes (versão atual) | Depois (a confirmar no ambiente da PRODESP) |
|---|---|
| **[IMAGEM 12: inserir]** | **[IMAGEM 13: inserir]** |

**Legenda:** Verificação preventiva das configurações de incorporação, para preservar o comportamento atual dos painéis incorporados. A imagem posterior à atualização fica a confirmar no ambiente da PRODESP.

### Estúdio de dados e Monitor

**[IMAGEM 14: inserir]**

**Legenda:** Continuidade da marca e da navegação SP no Estúdio de dados e no Monitor após a atualização, com textos em português.

## Conclusão executiva

A atualização dos Dashboards SP para a versão 65 do Metabase demonstra a atuação contínua da sustentação na preservação, manutenção e evolução da solução tecnológica disponibilizada ao Estado de São Paulo.

O trabalho realizado permitiu incorporar a evolução da plataforma de origem, preservar as customizações institucionais e funcionais existentes e preparar uma implantação controlada, apoiada por testes, verificações automatizadas e evidências de funcionamento.

A continuidade desse processo contribui para reduzir os riscos de defasagem tecnológica, preservar os investimentos realizados e manter a solução preparada para atender às necessidades atuais e futuras da Trilha de Conformidade.

---

## Anexo para conferência (interno, não vai ao cliente)

Este anexo não faz parte do texto destinado ao cliente. Ele reúne as fontes dos indicadores em destaque, as alterações já combinadas com o Felipe que ainda não foram aplicadas na página e as perguntas para o Codex.

### a) Indicadores em destaque: fonte e derivação

| Indicador | Fonte e derivação |
|---|---|
| **12 lotes** | `reaplicacao-saopaulov65.md` na branch `saopaulov65` do GitHub: o lote 1 está na introdução (tema, marca, login e navegação, commit 4bf8f2e) e os lotes 2 a 12 têm seção própria. Verificado em 15/12/2026. |
| **10 áreas** | Agrupamento dos 12 lotes do registro: lote 1 (tema, marca, login e navegação), lote 2, lote 3, lote 4, lotes 5 e 6 juntos (mesmo commit 15344e32f10), lotes 7 e 8 juntos (gráficos), lote 9, lote 10, lote 11 e lote 12. O número 10 não aparece literalmente no registro; a derivação é mecânica a partir dos títulos dos lotes. |
| **67+ cenários** | Soma dos aceites do registro: lote 2 (5), lote 3 DS65 (5), lote 4 DG65 (5), lote 5 FC65 (5), lote 6 NU65 (5), lote 7 AX65 (5), lote 8 PA65 (9), lote 10 EM65-01 a 05 (5), lote 11 AS65-01 a 05 e 08 (6), lote 12 EP65-01 a 03 (3), EDD-1821 (7), EDD-1822-01 a 05 (5) e EDD-1904-01 e 02 (2, aprovados em claro e escuro). Total: 67. O lote 9 e o lote 1 não têm contagem de cenários no registro e o subcenário de logs da EDD-1822 não foi somado. O EDD-1822-03 (fundos da árvore de Permissões) segue contado, embora o ajuste tenha sido substituído pela EDD-1904. Os 7 cenários da EDD-1821 estão no roteiro `docs/internal/smoke-tests/EDD-1821-smoke.md` (EDD-1821-01 a 07, todos OK em 09/12/2026) e entraram na soma. |
| **5 correções** | Jira EDD-1659 e EDD-1660 (To Deploy, portadas nos lotes 12 e 2), EDD-1821 (Feito, PR #161), EDD-1822 (To Test, PR #162) e EDD-1904 (PR #163, mesclada em a6f3e67 em 15/12/2026). A EDD-1904 substitui o ajuste da árvore de Permissões da EDD-1822-03 e conta como uma entrega sobre a anterior, não como entrega separada sobre o mesmo ponto. Contagem por issue, não por commit. |
| **3 áreas adaptadas (retirado)** | O registro não traz esse número nem uma lista de adaptações. Ele menciona adaptações a componentes da v65 em lotes diferentes (lote 2: texto responsivo; lote 4: cabeçalho do DataGrid; lote 9: Hub e Central de incorporação; lote 10: Estúdio de dados e Monitor), e o agrupamento em 3 foi uma leitura nossa, não do registro. O número saiu do destaque, da tabela de indicadores e do resumo; o texto diz apenas “adaptação a telas e componentes novos da versão”. |

Outros números do texto, para conferência:

| Número | Fonte |
|---|---|
| 5 cenários pendentes (EM65-06, EM65-07, EM65-08, AS65-06 e AS65-07) | Registro, lotes 10 e 11 |
| 19 a 1.004 testes automatizados por lote; 157 de frontend e 22 de backend na revisão de incorporação | Registro; 157 e 22 vêm da revisão de incorporação (03/12) |
| Traduções: 129 entradas, 7 correções, 11 entradas novas, 174 mensagens de conexão | Registro, lote 9 |
| 1 mitigação de CVE e 2 correções de acesso e senha | Changelog oficial da série 65, seções 65.6 (#87462), 65.3 (#86023) e 65.1-65.2 (#83482). A classificação como segurança foi feita a partir do texto; o changelog não tem selo de segurança. Itens de 65.8 a 65.10 não estão na base v0.65.7.4 |
| 114 correções de erros | Changelog oficial da série 65, seção de correções de 65.0 a 65.7, sem duplicatas por número de PR |
| 1.109 linhas em 951 ms | Print do Felipe em 15/12/2026, ambiente interno de testes |
| Verificação automatizada | GitHub Actions: Verify Dashboards SP v65 image #11 (push de a6f3e67, sucesso), Candidate · saopaulov65 #10 (sucesso, digest sha256:061b9f66…) e promote-stable #5 (sucesso, copia o mesmo digest para a tag estável). Nenhum run faz deploy na PRODESP |

### b) Alterações já combinadas com o Felipe e ainda não aplicadas na página

1. **Deploy confirmado na PRODESP**, nos ambientes DES e de homologação. Os prints da tela Sobre mostram v0.65.7.4-SAOPAULO, 2026-12-15 e a6f3e67. A página v4 ainda diz “Implantação na PRODESP: em preparação”.
2. **QA concluído** no ambiente interno, sobre o mesmo pacote. A página v4 ainda diz “validação de QA em andamento”.
3. **Nome “Trilha de Conformidade” confirmado.**
4. **Indicador “áreas adaptadas”** continua fora, por falta de fonte.
5. **Novo texto da verificação automatizada**, que substituirá o trecho atual do indicador “Verificação automatizada do pacote”:

> O pacote final v0.65.7.4-SAOPAULO (hash a6f3e67) passou pela verificação automatizada do pipeline: construção da imagem, conferência da versão e do hash no pacote e inicialização com banco isolado, com resposta de saúde positiva. A validação de QA foi concluída no ambiente interno de testes do consórcio, antes da implantação. Em seguida, esse mesmo pacote, com a mesma versão e o mesmo hash, foi promovido para a versão estável e implantado nos ambientes de desenvolvimento e de homologação da PRODESP.

### c) Perguntas para o Codex

1. Confirme ou corrija cada indicador em destaque (12 lotes, 10 áreas, 67+ cenários, 5 correções) e a fonte indicada.
2. Os 7 cenários da EDD-1821 aceitos em 09/12/2026 estão incluídos na contagem de 67+ cenários? Pela nossa soma, estão (ver item a).
3. Existe alguma base para um indicador de “áreas adaptadas a novos componentes”? Se sim, quais adaptações contam e quantas são?
4. Aponte qualquer trecho do documento que vá além do que foi de fato feito na v65, e qualquer validação descrita como concluída que ainda esteja pendente.
