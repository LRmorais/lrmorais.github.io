# Portfólio para negócios locais: plano de construção

> **Para agentes:** SUB-SKILL: superpowers:executing-plans ou superpowers:subagent-driven-development. Passos com `- [ ]`.

**Objetivo:** substituir o site React por um site estático que vende sites a negócios locais.

**Arquitetura:** páginas escritas à mão em `site/`, um `styles.css`, imagens geradas uma vez por `tools/imagens.py` e versionadas. GitHub Actions publica só `site/`.

**Tecnologia:** HTML, CSS, JavaScript mínimo; Python 3 com Pillow e Google Chrome só para gerar imagens; testes com `unittest`.

**Spec:** `docs/superpowers/specs/2026-12-14-portfolio-design.md`. Referência visual e de textos: `docs/rascunho/build.py` e `docs/rascunho/site/`.

## Regras para todas as tarefas
- Textos iguais aos do rascunho; nada inventado, sem promessa de posição no Google ou de mais clientes.
- WhatsApp `5548991638846`; e-mail `lucasmorais18ti@gmail.com`; URL `https://lrmorais.github.io/`.
- Cores `#0F4C81 #2F80ED #2D3748 #F7FAFC #FFFFFF`; botão `#1667D1`.
- Fonte Bricolage Grotesque (400 e 800) hospedada no site. Sem bibliotecas, sem cookies, sem popup.
- Conteúdo completo sem JavaScript. Funciona em 360 px, claro e escuro.
- Commits locais pequenos. **Nunca `git push` sem aprovação do Lucas.** `docs/rascunho/` e `docs/direcoes/` fora do git.

## O que mais pode quebrar (cada item tem verificação)
1. Tela de 360 px com rolagem lateral (Tarefa 3).
2. JavaScript desligado ou Umami bloqueado: os links de WhatsApp continuam funcionando (Tarefa 4).
3. Endereço inexistente em subpasta: a 404 carrega com estilo, por usar caminhos absolutos (Tarefa 2).
4. Modo escuro: logo e textos legíveis (Tarefa 3).
5. Fotos com localização nos metadados (Tarefa 1).

---

### Tarefa 1: imagens
**Arquivos:** criar `tools/imagens.py`, `tools/fontes/` (mover para lá, com `git mv`, `src/images/brand/`, `logo_marca/Favicon.png`, `social.jpeg`; copiar as três `foto-*.jpg` e a captura `docs/direcoes/img/rosi.jpg`), `tools/demos/*.html`, `tests/test_site.py`, `site/img/`, `site/fontes/`.
**Produz:** em `site/img/`: `logo.webp`, `logo-escuro.webp`, `icone-32.png`, `icone-180.png`, `aparelhos.webp`, `rosi.webp`, `clinica.webp`, `contabil.webp`, `pousada.webp`, `social.webp`, `og.jpg`; `site/fontes/bric400.woff2`, `bric800.woff2`.

- [ ] Teste `test_imagens`: todos os arquivos acima existem; `og.jpg` mede 1200×630; nenhum `.webp`/`.jpg` tem EXIF; cada um pesa menos de 150 KB.
- [ ] Rodar `python3 -m unittest discover tests` → falha.
- [ ] Escrever `tools/imagens.py` a partir das partes de imagem de `build.py` (sem a foto da praia) e rodar.
- [ ] Teste passa. Commit `feat: imagens e fontes do novo site`.

### Tarefa 2: páginas
**Arquivos:** criar `site/index.html`, `site/privacidade.html`, `site/404.html`, `site/styles.css`, `site/robots.txt`, `site/sitemap.xml`.
**Consome:** arquivos da Tarefa 1. **Produz:** botões WhatsApp com classe `zap` e atributo `data-onde` = `abertura`, `sobre`, `fim` ou `flutuante`.

- [ ] Testes:
  - `test_textos`: um só `h1`, igual a "Sites para clínicas, escritórios e pousadas"; contém "a partir de R$ 80", "começa em R$ 900", "Modelo demonstrativo" (3 vezes); não contém "morais23ti".
  - `test_seo`: `lang="pt-BR"`, título ≤ 60 e descrição ≤ 155 caracteres, canonical, `og:image` absoluto, JSON-LD `LocalBusiness` que carrega com `json.loads`, sem `noindex` no index e na privacidade; `404.html` com `noindex`.
  - `test_links`: todo `src`/`href` local existe; na 404 todos começam com `/`; todo `wa.me` usa o número certo; toda `<img>` tem `alt`, `width` e `height`.
- [ ] Rodar → falham.
- [ ] Escrever as páginas, com link "Pular para o conteúdo". Privacidade: texto do rascunho, trocando a frase de medição por: "O site não usa cookies e não tem formulário. Para contar visitas e cliques no botão do WhatsApp, usa o Umami, que não usa cookies." (só vale junto com a Tarefa 4).
- [ ] Testes passam. Commit `feat: páginas do novo site`.

### Tarefa 3: conferência visual
**Arquivos:** ajustar `site/styles.css`.

- [ ] Capturar com o Chrome em 360, 390 e 1440 px, claro e escuro, com `--force-prefers-reduced-motion`.
- [ ] Conferir: `document.documentElement.scrollWidth <= 360`; botão flutuante não cobre o da abertura; logo legível; âncoras não escondem títulos.
- [ ] Commit `fix: ajustes de layout`.

### Tarefa 4: botão flutuante e medição
**Arquivos:** criar `site/script.js`; modificar `index.html`.
**Consome:** `.zap[data-onde]`.

- [ ] Teste `test_sem_js`: no HTML, o botão flutuante tem classe `fora` e os demais `zap` têm `href` completo. `test_umami`: se houver script do Umami, tem `defer` e `data-website-id` no formato UUID; cada `.zap` tem `data-umami-event="whatsapp"` e `data-umami-event-onde`.
- [ ] `script.js`: esconder o flutuante enquanto `.hero`, `#sobre .zap` ou `.fim` estiverem na tela (`IntersectionObserver`).
- [ ] Inserir o script do Umami com o Website ID do Lucas. Website ID: `685d062d-b216-403b-beb0-0a527f770005`; script `https://cloud.umami.is/script.js` com `defer`.
- [ ] Testes passam. Commit `feat: botão flutuante e medição sem cookies`.

### Tarefa 3b: efeitos
**Arquivos:** modificar `site/styles.css`, `site/script.js`. Efeitos da seção "Efeitos" da spec.

- [ ] Teste `test_efeitos`: `styles.css` contém `prefers-reduced-motion` e todo `@keyframes` só anima `transform`, `opacity`, `clip-path` ou `background-position`; `script.js` tem menos de 2 KB.
- [ ] Implementar; conferir por captura com e sem `--force-prefers-reduced-motion` que o conteúdo aparece nos dois casos.
- [ ] Commit `feat: efeitos`.

### Tarefa 5: trocar o projeto antigo
**Arquivos:** remover `src/`, `public/`, `index.html`, `package.json`, `package-lock.json`, `vite.config.ts`, `tailwind.config.cjs`, `postcss.config.cjs`; modificar `.github/workflows/deploy.yml`, `.gitignore`, `README.md`.

- [ ] Workflow: remover os passos de Node; rodar os testes; `upload-pages-artifact` com `path: ./site`.
- [ ] `.gitignore`: `docs/rascunho/`, `docs/direcoes/`. README: como rodar testes, gerar imagens, ver localmente e acrescentar um exemplo (site do Roberto, só no ar e autorizado).
- [ ] Testes passam. Commit `chore: remove o site React`.

### Tarefa 6: medição de qualidade e entrega
**Arquivos:** criar `docs/entrega.md`.

- [ ] Servir `site/` em `localhost` e rodar `npx lighthouse` (mobile; baixa o pacote do npm). Esperado: ≥ 90 nas quatro categorias. Corrigir e repetir se falhar.
- [ ] `docs/entrega.md`: objetivo (cliques no WhatsApp), linha de base (sem medição hoje), checklist de SEO, acessibilidade e privacidade, notas do Lighthouse, pendências (Search Console, foto, site do Roberto).
- [ ] Commit `docs: entrega`. Mostrar ao Lucas e **pedir aprovação para o `push`**.
