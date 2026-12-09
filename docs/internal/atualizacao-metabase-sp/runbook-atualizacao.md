# Runbook de atualização do Metabase SP

Cada atualização começa em uma **nova tag oficial do Metabase upstream**. A branch SP da versão seguinte nasce da base oficial validada. A branch SP anterior fornece o inventário, os patches candidatos e o comportamento de referência. [Guia do agente](INSTRUCOES-AGENTE.md) · [Execução na v65](reaplicacao-saopaulov65.md)

## 1. Fixar as referências e validar a base oficial

1. Confira `git status -sb`, `git worktree list` e `git remote -v`. Identifique o checkout de trabalho e preserve alterações locais. Registre a revisão efetivamente usada da branch SP anterior e a base oficial correspondente.
2. Escolha um patch oficial no `upstream`. Consulte e busque a tag exata, depois registre o SHA do commit apontado por ela. O exemplo abaixo mostra as referências usadas na passagem 64→65. Substitua-as pelas da rodada em preparação.

   ```sh
   target_tag=v0.65.7.4
   previous_official=metabase-64-oficial
   previous_sp=saopaulov64

   git ls-remote --tags upstream "refs/tags/$target_tag" "refs/tags/$target_tag^{}"
   git fetch upstream tag "$target_tag"
   git rev-parse --verify "$target_tag^{commit}"
   git rev-parse --verify "$previous_official^{commit}"
   git rev-parse --verify "$previous_sp^{commit}"
   ```

3. Crie a branch de referência oficial diretamente do SHA da tag. Rode a aplicação oficial com banco de teste e confira inicialização, login ou setup, home, sidebar, Lixeira e uma consulta ao banco de exemplo. Registre os comandos e os resultados. Se a rodada tiver aceite da base oficial, confirme essa etapa antes de começar a reaplicação.
4. Crie a branch SP a partir da oficial validada. Registre a base e confira a ancestralidade com `git merge-base --is-ancestor <branch-oficial> <branch-sp>`. O roteiro histórico de merge e restore fica disponível para consultar as decisões que levaram à reaplicação seletiva. [Runbook histórico da v64](https://github.com/bradoctech/metabase/blob/db90651975e5f34589a5da95f3af15973b166ab5/docs/internal/atualizacao-metabase-sp/runbook-atualizacao.md)

## 2. Montar o inventário e aplicar por lote

Compare a base oficial anterior com a SP anterior para levantar as mudanças do fork. Use os SHAs registrados no relatório após a seleção das referências. A comparação com a tag alvo é uma segunda leitura, para ver como o upstream evoluiu nos mesmos caminhos e onde os componentes foram movidos.

```sh
git diff --name-status --find-renames "$previous_official" "$previous_sp"
git log --oneline "$previous_official..$previous_sp"
git diff --name-status --find-renames "$previous_official" "$target_tag"
```

Cruze o diff com o inventário, as listas históricas e os smokes da versão anterior. Uma mesma entrada pode aparecer em várias listas, e globs de assets e documentação podem abranger arquivos do upstream. Inclua candidatos encontrados fora das listas e correções posteriores ao último fechamento. Em saltos grandes, o Git pode limitar a detecção de renomes. Se isso ocorrer, compare os diretórios de origem e destino do lote e siga os símbolos ou fluxos que mudaram de lugar. [Manifesto da v64](https://github.com/bradoctech/metabase/blob/db90651975e5f34589a5da95f3af15973b166ab5/docs/internal/atualizacao-metabase-sp/manifesto-customizacoes.md) · [Inventário TSV da v64](https://github.com/bradoctech/metabase/blob/db90651975e5f34589a5da95f3af15973b166ab5/docs/internal/atualizacao-metabase-sp/inventario-saopaulov64.tsv)

Para cada candidato, registre **comportamento ou issue**, **revisão de origem**, **classe** (ativo próprio, adaptação ou comportamento), **caminhos de origem e destino**, **decisão** (portar, coberto pelo upstream ou adiado) e **teste associado**. Para uma decisão de adiamento, indique a dependência ou a condição de retomada. Um relatório por caminho pode ser gerado localmente, com as decisões e evidências registradas no Markdown da rodada.

Comece por tema, marca, login e navegação. Agrupe os demais lotes pelas dependências e confira os impactos de incorporação e migração cedo. Para cada patch, siga o ponto de entrada da versão alvo e reaplique somente os trechos que sustentam o comportamento SP. Quando uma mudança original combinar um ajuste SP com outras alterações, porte o ajuste isoladamente. Valide com os testes da versão alvo e o [roteiro de smoke e homologação](checklist-smoke-test.md).

## 3. Auditar o transporte e verificar o pacote

- Compare a branch SP resultante com sua base oficial. Cruze o diff com o inventário para encontrar candidatos sem decisão e diferenças sem justificativa. Revise especialmente arquivos removidos ou renomeados pelo upstream, código de versões diferentes no mesmo módulo, assets com globs amplos, traduções geradas, migrações, dependências, identidade visual e infraestrutura do fork. Uma mudança de código ou configuração fora do inventário precisa de revisão antes de entrar no lote. [Auditoria e fechamento da v64](https://github.com/bradoctech/metabase/blob/db90651975e5f34589a5da95f3af15973b166ab5/docs/internal/atualizacao-metabase-sp/fechamento-tecnico-saopaulov64.md#auditoria-do-transporte)
- Confira `git diff --check`, regressões do lote, tipos globais e build de produção. Garanta que as versões de `package.json`, `bun.lock` e `patches/` correspondam e regenere ClojureScript quando a checagem consumir código gerado. Coordene FE e BE e rode as etapas pesadas em sequência quando a memória exigir. Registre resultados, falhas e causas verificadas. [Build e fechamento no guia](INSTRUCOES-AGENTE.md#build-e-fechamento-técnico)
- Verifique a revisão, versão e os recursos do JAR. Na imagem, confira o digest, extraia o JAR do arquivo de imagem validado e teste a inicialização com banco isolado. Restaure o estado do checkout de desenvolvimento ao terminar. Registre a revisão realmente contida no pacote, inclusive quando ela diferir da revisão que só atualizou sua documentação. [Fechamento da v65](reaplicacao-saopaulov65.md#fechamento-técnico-local)
- Encaminhe para homologação o artefato identificado, o smoke por cenário e as dependências ainda abertas. Planeje a prova de migração com uma cópia isolada do banco da versão em uso. Registre o parecer de homologação e a decisão de implantação no ambiente correspondente. [Preparação da homologação](checklist-smoke-test.md#homologação-do-pacote-publicado)
