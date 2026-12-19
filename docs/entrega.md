# Entrega: site de Lucas Morais

## Objetivo e linha de base
- Objetivo: pessoas que recebem a mensagem do Lucas tocam no botão de WhatsApp.
- Medição: Umami Cloud. Eventos: `whatsapp` (`onde`: abertura, preco, sobre, fim, flutuante), `exemplo` (rosi, roberto), `duvida` (`pergunta`), `avaliacoes` (depoimento, rodape), `contato` (email, linkedin).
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

## Skills executadas
| Data | Skill | O que gerou | Aplicado | Recusado |
|---|---|---|---|---|
| 2026-12-19 | product-marketing | `.agents/product-marketing.md` v1 | aprovado e aplicado no código | dados sem fonte marcados "FALTA" |
| 2026-12-19 | seo-audit | diagnóstico técnico e local | aprovado e aplicado no código | promessa de posição |
| 2026-12-19 | schema | revisão do JSON-LD | aprovado e aplicado no código | `review`, `aggregateRating`, `FAQPage` |
| 2026-12-19 | site-architecture | recomendação: manter página única | aprovado e aplicado no código | páginas por cidade ou nicho |
| 2026-12-19 | cro | revisão da página | aprovado e aplicado no código | urgência, escassez, popup |
| 2026-12-19 | copywriting | alternativas de título, botão e mensagem | aprovado e aplicado no código | números e resultados não comprovados |
| 2026-12-19 | analytics | eventos conferidos no código e plano do que falta | aprovado e aplicado no código | rastreador novo |
| 2026-12-19 | ai-seo | recomendações de texto verificável | aprovado e aplicado no código | `llms.txt`, promessa de citação |

Relatório: `docs/skills-diagnostico.md` (não commitar; repositório público).

## Links para usar nas mensagens de abordagem
- WhatsApp: https://lrmorais.github.io/?utm_source=whatsapp&utm_medium=abordagem&utm_campaign=2026-12
- Instagram: https://lrmorais.github.io/?utm_source=instagram&utm_medium=abordagem&utm_campaign=2026-12

Nunca pôr nome ou telefone do lead no endereço. Indicador: visitantes com `utm_medium=abordagem` que tocam em `whatsapp`. Conferir no painel do Umami se as origens aparecem.

## Lighthouse mobile após as mudanças de 2026-12-19 (localhost, ainda não publicado)
100 / 100 / 100 / 100, LCP 1,7 s, CLS 0,034.
