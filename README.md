# Publicação de imagens do Metabase São Paulo

Abra o PR de aplicação na branch da versão que você alterou e testou, como [saopaulov64](https://github.com/bradoctech/metabase/tree/saopaulov64) ou [saopaulov65](https://github.com/bradoctech/metabase/tree/saopaulov65). A branch `saopaulo-workflow` tem histórico próprio e recebe os PRs de publicação de imagens.

1. Em [Promote branch to candidate](https://github.com/bradoctech/metabase/actions/workflows/promote-sp-candidate.yml), execute o workflow a partir de `saopaulo-workflow` e escolha a branch de origem. A imagem verificada recebe a tag `metabase-sp-candidate` no Depot AIS.
2. Em `saturno-dev`, confira se o pod pronto usa o digest exibido no resumo da execução. Registre a **Candidate build URL** no aceite da homologação.
3. Em [Promote candidate to stable](https://github.com/bradoctech/metabase/actions/workflows/promote-sp-stable.yml), execute o workflow a partir de `saopaulo-workflow` e informe a URL aprovada. O mesmo digest recebe uma tag fixa de versão e a tag `metabase-sp-stable` no Depot PRODESP e no GHCR.
