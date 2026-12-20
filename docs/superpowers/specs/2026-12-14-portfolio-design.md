# Design: portfólio que vende sites para negócios locais

Aprovado por Lucas em 2026-12-14. Referência visual: `docs/rascunho/site/index.html` (gerado por `docs/rascunho/build.py`). O rascunho é descartável; o site final é escrito à mão.

## Intenção
O dono de um negócio local, sem conhecimento técnico, abre o link pelo celular a partir de uma mensagem do Lucas. Em 5 segundos entende quem é, que faz sites para negócios como o dele e como falar. O próprio site é a amostra do serviço.

## Metas e limites
- Meta: a pessoa chama no WhatsApp.
- Fora do escopo: blog, portfólio de sistemas, depoimentos, números de carreira, formulário, rastreadores com cookies.
- Fracasso: promessa de posição no Google ou de mais clientes; qualquer informação não comprovada; efeito que não seria entregue a um cliente pelo preço da oferta.

## Construção
Escolhido: **HTML e CSS puros**, uma página, JavaScript mínimo (só para mostrar o botão flutuante; o conteúdo existe sem ele). Descartados: Astro (dependências sem ganho para uma página) e React/Vite com pré-renderização (leva o React sem necessidade). O código React atual é removido. GitHub Pages, mesmo endereço; o workflow passa a publicar só a pasta do site.

## Página, em ordem
1. **Abertura:** logo, "Lucas Morais", título "Mostre o valor do seu negócio com um site à altura" (com grifo animado em "valor"), "Faço sites para negócios locais que passam confiança e levam o cliente direto ao seu WhatsApp." (mudou em 2026-12-15, pedido do Lucas: mensagem mais impactante, para negócios em geral), notebook e celular com modelos (legenda "Modelos demonstrativos"), botão de WhatsApp. No computador, duas colunas e menu.
2. **O que o seu negócio ganha:** Google, dúvidas respondidas, WhatsApp, cada um com uma telinha; frase dizendo que este site também é um exemplo.
3. **Veja como pode ficar:** Rosi Morais (site real, com link) e três modelos rotulados "Modelo demonstrativo".
4. **Como funciona:** prévia, ajustes, publicação.
5. **Sobre mim:** foto de Varsóvia; "Sou desenvolvedor desde 2020, de Florianópolis, e faço sites para negócios locais. Também desenvolvo aplicativos."; resposta em até 24h.
6. **Perguntas frequentes:** textos do rascunho. Preço: a partir de R$ 900; manutenção opcional a partir de R$ 80/mês; domínio à parte, no nome do cliente.
7. **Chamada final e rodapé:** logo, e-mail, LinkedIn, "Esta página não usa cookies", link para a política de privacidade.

Página separada **`privacidade.html`** (texto no rascunho), pedida pelo Lucas: responsável, visita, contato, origem dos dados de prospecção, direitos (LGPD). Não é aconselhamento jurídico. Atualizar se entrar formulário ou medição.

## Marca e visual
- Logos de `src/images/brand/`, ícone de `src/images/logo_marca/Favicon.png`.
- Cores: #0F4C81, #2F80ED, #2D3748, #F7FAFC, branco. Botão em #1667D1 (contraste com branco).
- Fonte Bricolage Grotesque hospedada no site. Tema claro e escuro conforme o aparelho.
- Fotos de terceiros: só CC0 ou domínio público, registradas em `docs/creditos.md`.

## Contato
WhatsApp +55 48 99163-8846, confirmado, com mensagem pré-preenchida.

## Requisitos de entrega
- Lighthouse mobile >= 90 nas quatro categorias (ainda não medido); funciona em 360 px.
- Título e descrição, canonical, Open Graph com imagem 1200×630, JSON-LD LocalBusiness, sitemap.xml, robots.txt, página 404, `noindex` removido.
- Imagens sem metadados de localização.
- `docs/entrega.md` com objetivos, linha de base, checklist e resultados.
- Nada é publicado (nem `push`) sem aprovação do Lucas.

## Depois
- Site do Roberto: entra quando estiver no ar e com autorização. Site de fisioterapia: idem.

## Decisões do construtor (conferir)
- `docs/rascunho/` e `docs/direcoes/` não entram no git.

## Contato por e-mail e cookies
- E-mail: lucasmorais18ti@gmail.com (substitui o do site antigo).
- Sem aviso de cookies: a página não usa cookies. Se entrar medição ou outro recurso com cookies, rever.

## Medição
- Umami Cloud (plano gratuito), sem cookies e sem popup. Conta criada pelo Lucas; o "Website ID" é público.
- Medir visitas, origem e o evento "clique no WhatsApp", por posição do botão.
- A política de privacidade passa a citar o Umami (substitui "não usa ferramentas de medição") e o rodapé mantém "Esta página não usa cookies".
- Sem o ID, o site é construído sem o script; ele entra antes da publicação.

## Efeitos (pedido do Lucas em 2026-12-15: "mais moderno, alguns efeitos")
Princípio: efeito só com CSS (ou JavaScript de poucas linhas), só em `transform` e `opacity`, sem biblioteca, e o conteúdo fica visível sem eles. Tudo desligado com `prefers-reduced-motion`. Se algum efeito derrubar o Lighthouse abaixo de 90, ele sai.
- Abertura: fundo em movimento lento, textos entrando em sequência, notebook e celular subindo com leve inclinação, celular flutuando devagar, brilho que acompanha o ponteiro (só computador), pulso de 3 vezes no botão de WhatsApp.
- Rolagem: blocos que aparecem conforme entram na tela (CSS `animation-timeline: view()`), com alternativa visível em navegadores sem suporte; celular da abertura com parallax leve.
- Telinhas de ganhos: a busca, as mensagens e a conversa aparecem em sequência.
- Detalhes: cartões que sobem ao passar o mouse, brilho no botão, símbolo dos títulos que se desenha, perguntas que abrem com animação suave, transição suave entre a página inicial e a de privacidade.
- ID do Umami: 685d062d-b216-403b-beb0-0a527f770005 (script `https://cloud.umami.is/script.js`, `defer`).

## Decisão sobre "sem custo" (2026-12-15)
O site mantém "prévia sem custo", mesmo sendo aberto por advogados. O Lucas decidiu não aplicar ao pé da letra a regra de evitar "grátis" na advocacia, por considerar o risco baixo.

## Revisão de 2026-12-19 (aprovada pelo Lucas)
- Título: "Veja como ficaria o site do seu negócio antes de pagar"; botão "Pedir minha prévia no WhatsApp".
- Abertura com os sites reais (Roberto Ribeiro e Rosi Morais) no lugar dos modelos.
- Ordem: abertura, exemplos, avaliações, como funciona, preço, ganhos, sobre, perguntas, chamada final.
- Preço (substitui o anterior): R$ 999,90; domínio e hospedagem R$ 150/ano; 3 meses de ajustes sem custo; depois R$ 59,90/mês ou R$ 199,90 por pedido avulso. O plano mensal é opcional: sem ele o site continua no ar. O primeiro ano de domínio e hospedagem é cobrado junto com o site (R$ 1.149,90).
