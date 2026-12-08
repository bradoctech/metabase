# Publicação de imagens do Metabase São Paulo

Abra o PR de aplicação na branch da versão que você alterou e testou, como [saopaulov64](https://github.com/bradoctech/metabase/tree/saopaulov64) ou [saopaulov65](https://github.com/bradoctech/metabase/tree/saopaulov65). A branch `saopaulo-workflow` tem histórico próprio e recebe os PRs de publicação de imagens.

1. Em [Promote branch to candidate](https://github.com/bradoctech/metabase/actions/workflows/promote-sp-candidate.yml), execute o workflow a partir de `saopaulo-workflow` e escolha a branch de origem. A imagem verificada recebe a tag fixa `metabase-sp-build-<id da execução>` e a tag `metabase-sp-candidate` no Depot AIS e no GHCR (`ghcr.io/bradoctech/metabase`). Para apenas testar o build e a inicialização, marque **Verify the build and startup without publishing images**. Essa execução não gera um candidato.
2. Em `saturno-dev`, confira se o pod pronto usa o digest exibido no resumo da execução. Registre a **Candidate build URL** no aceite da homologação.
3. Quem tem permissão de escrita executa [Promote candidate to stable](https://github.com/bradoctech/metabase/actions/workflows/promote-sp-stable.yml) em `saopaulo-workflow`, mantém a operação `promote-stable` e informa a URL aprovada pela homologação. A execução aguarda a aprovação de um dos revisores do Environment `stable` antes de publicar o digest com a tag fixa de versão e a tag `metabase-sp-stable` no Depot PRODESP e no GHCR.

Em [Deployments → candidate](https://github.com/bradoctech/metabase/deployments/candidate), cada novo deployment usa uma tag Git que identifica o candidato, a branch de origem e a versão do Metabase, como `rc7-saopaulov65-v0.65.7.4`. A promoção ou o rollback do candidato atualiza esse histórico quando as tags do AIS e do GHCR apontam para o mesmo digest. O rollback reutiliza a tag e a URL do build original. A [API pública do candidato atual](https://api.github.com/repos/bradoctech/metabase/deployments?environment=candidate&per_page=1) também informa o commit, o digest e a URL da operação em `payload.operation_url`. O pod pronto em `saturno-dev` confirma a versão em execução. Se o registro no GitHub falhar, execute [Record candidate deployment](https://github.com/bradoctech/metabase/actions/workflows/record-sp-candidate.yml) com a URL do build atual para repetir apenas o registro.

O build percorre o primeiro pai de cada commit da branch selecionada até encontrar a tag numérica OSS mais próxima de `metabase/metabase` na mesma série. Por exemplo, a tag `v0.65.7.4` produz `v0.65.7.4-SAOPAULO`. O resumo da execução registra a tag de origem e o commit do fork. Se não houver uma tag compatível ou se houver duas no mesmo commit de origem, o build para antes de publicar.

A versão numérica da imagem é comparada com a tag atual do canal antes da publicação. A homologação consulta o AIS e o GHCR e atualiza a tag do AIS por último. A publicação estável consulta o PRODESP e o GHCR. Assim, um hotfix v64 aprovado ainda pode ir para o estável v64 enquanto a homologação testa v65. Se qualquer destino do canal já estiver em v65, a promoção comum de v64 falha. A primeira publicação e correções da mesma versão são permitidas.

Se uma publicação estável parar entre os dois destinos, consulte os digests no resumo e repita com a mesma URL aprovada. O workflow verifica os destinos novamente e completa as cópias pendentes. Uma tag fixa com outro digest exige investigação.

## Rollback

No workflow de promoção estável, selecione `rollback-candidate` para o AIS e o GHCR ou `rollback-stable` para o PRODESP e o GHCR. Informe a URL exata da execução de destino, registre o motivo e confirme que verificou a compatibilidade entre a imagem e o banco de aplicação do Metabase. O rollback move a tag do canal. Qualquer restauração de banco exige uma operação separada.

## Acesso

Quem tem permissão de escrita pode gerar candidatos e solicitar promoções para estável. Somente administradores podem solicitar rollback de qualquer canal. O workflow verifica a permissão de quem iniciou a execução e de quem pediu a reexecução, tanto antes da revisão quanto antes da publicação. O Environment `stable` aceita somente a branch `saopaulo-workflow` e requer o aceite de um dos revisores cadastrados para promoções e rollbacks. Atualize a lista de revisores em **Settings → Environments → stable** quando mudarem os administradores do repositório.

Os dois workflows usam o secret de repositório `DEPOT_TOKEN`, que permite publicar tanto no AIS (`9q8jcs5cd0`) quanto no PRODESP (`v66jhnplxn`). A aprovação protege a publicação pelo workflow de promoção. Outros workflows com acesso ao secret também podem gravar no PRODESP. Para o GHCR, cada publicação usa o `GITHUB_TOKEN` do respectivo job com permissão de escrita em pacotes.
