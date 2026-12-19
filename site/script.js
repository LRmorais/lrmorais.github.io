// Botão flutuante, pulso nos botões e brilho que segue o ponteiro. O site funciona sem este arquivo.
var f=document.querySelector('.fixo'),h=document.querySelector('.hero'),v=new Set(),
o=new IntersectionObserver(function(es){es.forEach(function(e){e.isIntersecting?v.add(e.target):v.delete(e.target);e.isIntersecting&&e.target.classList.contains('zap')&&e.target.classList.add('pulsa')});f.classList.toggle('fora',v.size>0)});
document.querySelectorAll('.hero,#preco .zap,#sobre .zap,.fim .zap,.hero>.zap').forEach(function(z){o.observe(z)});
if(matchMedia('(hover:hover)').matches&&!matchMedia('(prefers-reduced-motion:reduce)').matches)h.addEventListener('pointermove',function(e){var r=h.getBoundingClientRect();h.style.setProperty('--mx',e.clientX-r.left+'px');h.style.setProperty('--my',e.clientY-r.top+'px');h.classList.add('ativo')});
