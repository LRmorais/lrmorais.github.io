"""Gera as imagens do site em site/img (rodar da raiz: python3 tools/imagens.py).
Precisa de Pillow e Google Chrome. As fontes (site/fontes) já estão no repositório."""
import os, subprocess, tempfile
from PIL import Image, ImageOps

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
SITE, FONTES, DEMOS = f'{ROOT}/site', f'{ROOT}/tools/fontes', f'{ROOT}/tools/demos'
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
TMP = tempfile.mkdtemp()
os.makedirs(f'{SITE}/img', exist_ok=True); os.makedirs(DEMOS, exist_ok=True)

def shot(html, out, w, h, transparente=False):
    args = [CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', f'--user-data-dir={TMP}/chr',
            f'--window-size={w},{h}', '--virtual-time-budget=6000', f'--screenshot={out}', 'file://' + html]
    if transparente: args.insert(2, '--default-background-color=00000000')
    subprocess.run(args, capture_output=True, timeout=90, check=True)

def salvar(im, nome, q=80):
    im.save(f'{SITE}/img/{nome}', quality=q, method=6) if nome.endswith('.webp') else im.convert('RGB').save(f'{SITE}/img/{nome}', quality=q)

def limpo(path, largura=None, corte=None):  # sem EXIF (localização)
    im = ImageOps.exif_transpose(Image.open(path)).convert('RGB')
    if corte: im = im.crop(corte)
    if largura and im.width > largura: im = im.resize((largura, round(im.height * largura / im.width)), Image.LANCZOS)
    return im

FACE = ''.join(f'@font-face{{font-family:B;src:url(file://{SITE}/fontes/bric{w}.woff2);font-weight:{r}}}' for w, r in ((400, '400 500'), (800, '600 800')))

# marca
for src, nome, w in (('logo-horizontal', 'logo.webp', 480), ('logo-horizontal-dark', 'logo-escuro.webp', 480)):
    im = Image.open(f'{FONTES}/brand/{src}.png').convert('RGBA'); im = im.crop(im.getchannel('A').getbbox()); im.thumbnail((w, w)); salvar(im, nome, 90)
for nome, px in (('icone-32.png', 32), ('icone-180.png', 180)):
    Image.open(f'{FONTES}/logo_marca/Favicon.png').convert('RGBA').resize((px, px), Image.LANCZOS).save(f'{SITE}/img/{nome}')

# modelos demonstrativos (nomes fictícios; fotos CC0 em docs/creditos.md)
def demo(nome, bg, ink, accent, soft, marca, sub, titulo, botao, itens):
    lis = ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in itens)
    html = f'{DEMOS}/{nome}.html'
    open(html, 'w').write(f'''<!doctype html><meta charset="utf-8"><style>{FACE}*{{margin:0;padding:0;box-sizing:border-box}}body{{width:500px;height:900px;overflow:hidden;background:{bg};color:{ink};font-family:B,sans-serif}}
nav{{display:flex;justify-content:space-between;padding:26px 30px;font-size:22px;font-weight:800}}nav i{{width:30px;height:16px;border-top:3px solid;border-bottom:3px solid}}
.art{{height:300px;margin:0 20px;border-radius:28px;overflow:hidden}}.art img{{width:100%;height:100%;object-fit:cover}}
h1{{font-size:46px;line-height:1.05;padding:28px 30px 12px;font-weight:800}}p{{padding:0 30px;font-size:21px;opacity:.75}}
a{{display:block;margin:24px 30px;background:{accent};color:#fff;text-align:center;padding:19px;border-radius:99px;font-size:22px;font-weight:700}}
ul{{list-style:none;padding:0 20px}}li{{background:{soft};border-radius:20px;padding:18px 22px;margin-bottom:12px}}li b{{display:block;font-size:23px}}li span{{font-size:18px;opacity:.75}}</style>
<nav>{marca}<i></i></nav><div class="art"><img src="{FONTES}/foto-{nome}.jpg"></div><h1>{titulo}</h1><p>{sub}</p><a>{botao}</a><ul>{lis}</ul>''')
    shot(html, f'{TMP}/{nome}.png', 500, 900); salvar(Image.open(f'{TMP}/{nome}.png').convert('RGB'), f'{nome}.webp')
demo('clinica', '#fff', '#0e3b3a', '#0f766e', '#e8f5f2', 'Clínica Exemplo', 'Fisioterapia no Centro, com hora marcada.', 'Volte a se mexer sem dor', 'Agendar pelo WhatsApp', [('Coluna e postura', 'Avaliação individual'), ('Pós-cirúrgico', 'Acompanhamento')])
demo('contabil', '#f6f7fb', '#111c3d', '#1f3a8a', '#fff', 'Escritório Exemplo', 'Contabilidade para pequenas empresas.', 'Contas em dia, decisões com calma', 'Entrar em contato', [('Abertura de empresa', 'Do registro à primeira nota'), ('Rotina fiscal', 'Impostos e folha')])
demo('pousada', '#fffaf3', '#3a2113', '#c2571f', '#fdeedd', 'Pousada Exemplo', 'Quartos simples e café da manhã, perto da praia.', 'Acorde a poucos passos do mar', 'Consultar datas', [('Quartos', 'Casal e família'), ('Como chegar', 'Mapa e estacionamento')])

# notebook e celular, separados (para o efeito de profundidade) com fundo transparente
CSS_AP = f"""{FACE}*{{margin:0;padding:0;box-sizing:border-box}}html,body{{background:transparent;overflow:hidden;font-family:B,sans-serif}}
.note{{position:absolute;left:40px;top:0;width:720px;height:470px;background:#111827;border-radius:26px 26px 6px 6px;padding:16px 16px 22px}}.base{{position:absolute;left:0;top:470px;width:800px;height:26px;background:linear-gradient(#e5e9f0,#9aa5b4);border-radius:4px 4px 26px 26px}}
.tela{{height:100%;background:#fff;border-radius:8px;overflow:hidden;color:#0e3b3a}}nav{{display:flex;justify-content:space-between;padding:20px 30px;font-size:18px;font-weight:800}}nav span{{font-weight:400;font-size:15px;word-spacing:14px}}
.corpo{{display:flex;gap:26px;padding:8px 30px}}.corpo div{{width:300px;padding-top:30px}}h1{{font-size:44px;line-height:1.05}}p{{font-size:18px;margin:14px 0 22px;opacity:.75}}a{{display:inline-block;background:#0f766e;color:#fff;border-radius:99px;padding:14px 26px;font-weight:800}}.corpo img{{width:330px;height:340px;object-fit:cover;border-radius:22px}}
.cel{{position:absolute;left:50px;top:30px;width:240px;height:460px;border:10px solid #111827;border-radius:40px;overflow:hidden;background:#fff;box-shadow:0 24px 50px #0008}}.cel img{{width:100%;height:100%;object-fit:cover;object-position:top}}"""
html = f'{DEMOS}/notebook.html'
open(html, 'w').write(f'<!doctype html><meta charset="utf-8"><style>{CSS_AP}html,body{{width:800px;height:500px}}</style><div class="note"><div class="tela"><nav>Clínica Exemplo<span>Atendimentos Contato</span></nav><div class="corpo"><div><h1>Volte a se mexer sem dor</h1><p>Fisioterapia no Centro, com hora marcada.</p><a>Agendar pelo WhatsApp</a></div><img src="{FONTES}/foto-clinica.jpg"></div></div></div><div class="base"></div>')
shot(html, f'{TMP}/nb.png', 800, 500, True); salvar(Image.open(f'{TMP}/nb.png').convert('RGBA'), 'notebook.webp', 86)
html = f'{DEMOS}/celular.html'
open(html, 'w').write(f'<!doctype html><meta charset="utf-8"><style>{CSS_AP}html,body{{width:340px;height:580px}}</style><div class="cel"><img src="{TMP}/pousada.png"></div>')
shot(html, f'{TMP}/cel.png', 340, 580, True); salvar(Image.open(f'{TMP}/cel.png').convert('RGBA'), 'celular.webp', 86)

# fotos
salvar(limpo(f'{FONTES}/rosi-captura.jpg'), 'rosi.webp')
salvar(limpo(f'{FONTES}/roberto-captura.jpg'), 'roberto.webp')
salvar(limpo(f'{FONTES}/social.jpeg', 640, (0, 250, 756, 1344)), 'social.webp')

# imagem do link (WhatsApp, 1200x630)
html = f'{DEMOS}/og.html'
open(html, 'w').write(f'''<!doctype html><meta charset="utf-8"><style>{FACE}body{{margin:0;width:1200px;height:630px;overflow:hidden;background:linear-gradient(135deg,#0b3a63,#0F4C81 55%,#2F80ED);color:#fff;font-family:B;display:flex}}
div{{flex:1;padding:50px 60px}}h1{{font-size:64px;line-height:1.05;margin:0 0 30px}}p{{font-size:34px;margin:0;color:#cfe6fb}}.ap{{position:relative;width:520px;height:370px;align-self:center;margin-right:20px}}.ap img{{position:absolute}}.ap .nb{{left:0;top:0;width:89%}}.ap .cl{{left:62%;top:10.9%;width:37.8%}}
span{{display:inline-block;background:#fff;border-radius:18px;padding:14px 20px;margin-bottom:36px}}span img{{width:300px;display:block}}</style>
<div><span><img src="{SITE}/img/logo.webp"></span><h1>Mostre o valor do seu negócio com um site à altura</h1><p>Lucas Morais</p></div><div class="ap"><img class="nb" src="{SITE}/img/notebook.webp"><img class="cl" src="{SITE}/img/celular.webp"></div>''')
shot(html, f'{TMP}/og.png', 1200, 630); salvar(Image.open(f'{TMP}/og.png'), 'og.jpg', 85)
print('imagens geradas em', f'{SITE}/img')
