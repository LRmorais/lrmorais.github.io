# Site de Lucas Morais (lrmorais.github.io)

Site estático que vende sites para negócios locais de Florianópolis e Balneário Camboriú. HTML, CSS e um JavaScript de poucas linhas, sem etapa de montagem.

- `site/`: o que vai ao ar (GitHub Pages publica esta pasta).
- `tools/imagens.py`: gera as imagens de `site/img` (precisa de Pillow e Google Chrome). Fotos e logos de origem em `tools/fontes/`.
- `tests/`: `python3 -m unittest discover tests`.
- `docs/superpowers/`: design e plano. `docs/creditos.md`: créditos das fotos.

## Ver no computador
`cd site && python3 -m http.server 8000` e abrir http://localhost:8000

## Acrescentar um exemplo (site do Roberto, fisioterapia)
Só depois de o site estar no ar e o dono autorizar. Gere a captura (500×900), acrescente um `<li>` em `#exemplos` em `site/index.html` com link para o site e rode `python3 -m unittest discover tests`.

## Medição
Umami Cloud (sem cookies). Ver `docs/entrega.md`.
