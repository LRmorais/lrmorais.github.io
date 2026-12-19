# Entrega: site de Lucas Morais

## Objetivo e linha de base
- Objetivo: pessoas que recebem a mensagem do Lucas tocam no botão de WhatsApp.
- Medição: Umami Cloud, evento `whatsapp` com a propriedade `onde` (`abertura`, `sobre`, `fim`, `flutuante`).
- Linha de base: sem medição antes; o site antigo não tinha contagem de cliques.

## Lighthouse mobile (2026-12-15, `localhost`, Lighthouse via npx)
| Página | Desempenho | Acessibilidade | Boas práticas | SEO |
|---|---|---|---|---|
| index | 100 | 100 | 100 | 100 |
| privacidade | 100 | 100 | 100 | 100 |
| 404 | 100 | 100 | 100 | 58 (`noindex` de propósito) |
LCP 1,7 s, CLS 0, TBT 0 ms na página inicial. Por HTTP na rede local, "boas práticas" caiu para 78 só pela ausência de HTTPS. Medir de novo após publicar.

## Checklist
- [x] Título e descrição únicos, canonical, `lang="pt-BR"`, um `h1`
- [x] JSON-LD LocalBusiness, Open Graph (1200×630), sitemap.xml, robots.txt, 404
- [x] Imagens WebP com largura e altura, `alt`, carregamento preguiçoso fora da primeira tela, sem metadados de localização
- [x] 360 px sem rolagem lateral; tema claro e escuro; foco visível; link "Pular para o conteúdo"
- [x] Efeitos desligados com `prefers-reduced-motion`; conteúdo visível sem eles
- [x] Sem cookies e sem popup; política de privacidade
- [x] Fotos de terceiros CC0, em `docs/creditos.md`
- [x] HTTPS e Lighthouse na página publicada (2026-12-15): 100/100/100/100, LCP 1,7 s, CLS 0, TBT 0 ms
- [ ] Search Console: cadastrar e enviar o sitemap
- [ ] Conferir o preview do link no WhatsApp após publicar (o WhatsApp guarda cache)

## Pendências
- Publicar (precisa da aprovação do Lucas): `git push` na `main`.
- Foto original em alta resolução do Lucas, se quiser usá-la na abertura.
- Site do Roberto (robertomorais.adv.br) e depoimento dele adicionados em 2026-12-19; assinatura "Roberto Ribeiro", avaliação publicada no Google e autorização de portfólio dadas por ele.
- Site da fisioterapia: entra quando estiver no ar e autorizado.
- Texto da política de privacidade: conferir se os compromissos são os que o Lucas cumpre.
