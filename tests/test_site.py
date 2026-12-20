import json, os, re, unittest
from html.parser import HTMLParser
from PIL import Image

SITE = os.path.join(os.path.dirname(__file__), '..', 'site')
def lê(n): return open(os.path.join(SITE, n), encoding='utf-8').read()

IMAGENS = ['logo.webp','logo-escuro.webp','icone-32.png','icone-180.png','notebook.webp','celular.webp','rosi.webp','roberto.webp',
           'clinica.webp','contabil.webp','social.webp','og.jpg']

class Imagens(unittest.TestCase):
    def test_imagens(self):
        for n in IMAGENS:
            p = os.path.join(SITE, 'img', n)
            self.assertTrue(os.path.exists(p), n)
            self.assertLess(os.path.getsize(p), 150_000, n)
            im = Image.open(p)
            self.assertFalse(im.getexif(), f'{n} tem EXIF')
        self.assertEqual(Image.open(os.path.join(SITE, 'img', 'og.jpg')).size, (1200, 630))
        for n in ('bric400.woff2', 'bric800.woff2'):
            self.assertTrue(os.path.exists(os.path.join(SITE, 'fontes', n)))

class Coleta(HTMLParser):
    def __init__(self):
        super().__init__(); self.tags = []
    def handle_starttag(self, tag, attrs): self.tags.append((tag, dict(attrs)))

def tags(arq):
    c = Coleta(); c.feed(lê(arq)); return c.tags

PAGINAS = ['index.html', 'privacidade.html', '404.html']
WA = '5548991638846'

class Paginas(unittest.TestCase):
    def test_textos(self):
        h = lê('index.html')
        self.assertEqual(len(re.findall(r'<h1[ >]', h)), 1)
        self.assertIn('Veja como ficaria o site do seu negócio <span class="grifo">antes de pagar</span></h1>', h)
        h = h.replace('&nbsp;', ' ')
        self.assertIn('No primeiro ano, o total é R$ 1.149,90', h)
        self.assertIn('O primeiro ano é cobrado junto com o site.', h)
        self.assertIn('Você só manda o nome do seu negócio. Respondo em até 24h.', h)
        self.assertEqual(h.count('seu site continua no ar'), 2)
        for preco in ('R$ 999,90', 'R$ 150', 'R$ 59,90', 'R$ 199,90'): self.assertIn(preco, h)
        self.assertEqual(h.lower().count('cada pedido avulso de mudança ou ajuste custa r$ 199,90'), 2)
        for velho in ('R$ 900', 'R$ 80'): self.assertNotIn(velho, h)
        self.assertEqual(h.count('<p>Modelo demonstrativo</p>'), 2)
        for n in PAGINAS: self.assertNotIn('morais23ti', lê(n))
        self.assertIn('lucasmorais18ti@gmail.com', h)
        for proibido in ('grátis', 'garantimos', 'mais clientes', 'primeiro lugar'): self.assertNotIn(proibido, h.lower())

    def test_seo(self):
        h = lê('index.html')
        t = re.search(r'<title>(.*?)</title>', h).group(1); d = re.search(r'name="description" content="(.*?)"', h).group(1)
        self.assertLessEqual(len(t), 60); self.assertLessEqual(len(d), 155)
        self.assertIn('<html lang="pt-BR"', h)
        self.assertIn('rel="canonical" href="https://lrmorais.github.io/"', h)
        self.assertRegex(h, r'property="og:image" content="https://lrmorais\.github\.io/img/og\.jpg"')
        ld = json.loads(re.search(r'application/ld\+json">(.*?)</script>', h, re.S).group(1))
        emp = next(x for x in ld['@graph'] if x['@type'] == 'LocalBusiness')
        self.assertEqual(emp['name'], 'Morais Soluções Digitais')
        self.assertNotIn('review', emp)
        self.assertNotIn('noindex', h); self.assertNotIn('noindex', lê('privacidade.html'))
        self.assertIn('noindex', lê('404.html'))
        self.assertIn('Sitemap: https://lrmorais.github.io/sitemap.xml', lê('robots.txt'))

    def test_links_e_imagens(self):
        for arq in PAGINAS:
            for tag, a in tags(arq):
                for k in ('src', 'href'):
                    v = a.get(k)
                    if not v or v.startswith(('http', 'mailto:', '#')): continue
                    alvo = v.split('#')[0].split('?')[0]
                    if arq == '404.html': self.assertTrue(alvo.startswith('/'), f'{arq}: {v}')
                    self.assertTrue(os.path.exists(os.path.join(SITE, alvo.lstrip('/'))), f'{arq}: {v}')
                if tag == 'img':
                    for k in ('alt', 'width', 'height'): self.assertIn(k, a, f'{arq}: img sem {k}')
                if a.get('href', '').startswith('https://wa.me'): self.assertIn(WA, a['href'])
        self.assertTrue(os.path.exists(os.path.join(SITE, 'sitemap.xml')))

class Avaliacoes(unittest.TestCase):
    def test_link_google(self):
        h = lê('index.html')
        self.assertEqual(h.count('https://maps.app.goo.gl/zxfmFvGeKbgjf8XX8'), 4)  # sameAs, 2 depoimentos e rodapé
        self.assertIn('Rosi Morais</b>, cliente. Avaliação no Google', h)
        self.assertIn('Recomendo pelo excelente trabalho, comprometimento e disponibilidade em oferecer soluções.', h)
        self.assertNotIn('aggregateRating', h)
        self.assertIn('Roberto Ribeiro</b>, advogado e cliente. Avaliação no Google', h)
        self.assertIn('Recomendo de olhos fechados', h)
        self.assertIn('https://robertomorais.adv.br/', h)

class Medicao(unittest.TestCase):
    def test_sem_js_e_umami(self):
        h = lê('index.html')
        zaps = [a for t, a in tags('index.html') if 'zap' in a.get('class', '').split()]
        self.assertGreaterEqual(len(zaps), 4)
        for a in zaps:
            self.assertIn('pr%C3%A9via', a['href'])
            self.assertIn(WA, a['href']); self.assertEqual(a.get('data-umami-event'), 'whatsapp'); self.assertIn('data-umami-event-onde', a)
        self.assertIn('fixo fora', h)
        m = re.search(r'<script defer src="https://cloud.umami.is/script.js" data-website-id="([0-9a-f-]{36})"></script>', h)
        self.assertTrue(m); self.assertEqual(m.group(1), '685d062d-b216-403b-beb0-0a527f770005')
        self.assertIn('Umami', lê('privacidade.html'))

class Efeitos(unittest.TestCase):
    def test_efeitos(self):
        css = lê('styles.css')
        self.assertIn('prefers-reduced-motion', css)
        achou = 0
        for linha in css.splitlines():
            m = re.match(r'@keyframes\s+([\w-]+)\s*\{(.*)\}\s*$', linha)
            if not m: continue
            achou += 1
            props = set(re.findall(r'([a-z-]+)\s*:', m.group(2)))
            self.assertLessEqual(props - {'transform', 'opacity', 'clip-path', 'background-position'}, set(), m.group(1))
        self.assertGreaterEqual(achou, 8)
        self.assertLess(os.path.getsize(os.path.join(SITE, 'script.js')), 2048)

if __name__ == '__main__':
    unittest.main()
