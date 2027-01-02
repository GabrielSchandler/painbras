# Monta o index.html a partir dos dados abaixo. Uso: py -3.11 gera.py
import os;os.chdir(os.path.dirname(os.path.abspath(__file__)))
W='https://wa.me/5511964807702'
def ico(n):return f'<svg class="ico" aria-hidden="true"><use href="#i-{n}"/></svg>'
def zap(t,msg='',cls=''):
    m=f' data-wa="{msg}"' if msg else ' data-wa'
    return f'<a class="bt bt--zap {cls}"{m} href="{W}"><span class="bt__zap">{ico("wa")}</span><span>{t}</span></a>'
# id, nome, foto, alt, título, frase, rótulo, itens, painel(w,h,alt), nome técnico, mensagem
U=[
('bomba','Bomba de água','Duas bombas de água azuis','Painel para bomba de água','Liga e desliga as bombas. Reveza as bombas, para nenhuma ficar muito tempo parada e travar. Protege contra falta de fase e sobrecarga.','Serve para',['Prédio','Poço','Cisterna'],('painel-bomba-aberto',1100,797),'comando de motobombas com revezamento automático.','Olá! Vim pelo site. Preciso de um painel para bomba de água.'),
('maquina','Máquina da fábrica','Máquina de plástico com funil de grãos','Painel para máquina','Liga o motor aos poucos. Isso poupa a máquina e a rede elétrica. Também pode controlar a velocidade.','Toque na sua máquina',['Extrusora','Aglutinador','Picotador','Moinho','Misturador','Prensa','Esteira','Compressor','Ventilador','Exaustor','Outra'],('painel-inversor',1100,747),'partida estrela-triângulo ou inversor de frequência.','Olá! Vim pelo site. Preciso de um painel para máquina.'),
('incendio','Bomba de incêndio','Bomba de incêndio vermelha com tubos vermelhos','Painel para bomba de incêndio','Liga a bomba de incêndio na hora da emergência. Funciona no automático e no manual.','Serve para',['Prédio','Fábrica','Sistema antigo'],('painel-incendio',798,1100),'comando de bomba de incêndio, com bomba jockey auxiliar.','Olá! Vim pelo site. Preciso de um painel para bomba de incêndio.'),
('irrigacao','Irrigação','Irrigação jogando água na plantação','Painel para irrigação','Liga a bomba que leva água para a plantação. Pode ser no automático ou no manual.','Serve para',['Bomba de irrigação','Poço'],('painel-estrela-triangulo',1100,859),'partida de motobomba, manual ou automática.','Olá! Vim pelo site. Preciso de um painel para irrigação.'),
('elevador','Elevador de carga','Elevador de carga com caixas e grade amarela','Painel para elevador de carga','Controla a subida e a descida da carga. Tem alarme e botão de emergência.','Serve para',['Fábrica','Depósito','Loja'],('painel-elevador',471,693),'comando de elevador de carga, com ou sem CLP.','Olá! Vim pelo site. Preciso de um painel para elevador de carga.'),
('predio','Quadro de luz','Prédio com as luzes acesas','Quadro de luz','Divide a energia do lugar com segurança e tudo organizado.','Serve para',['Casa','Comércio','Indústria'],('painel-distribuicao',552,710),'quadro de distribuição de energia.','Olá! Vim pelo site. Preciso de um quadro de luz.'),
]
mini=pal=''
for k,(i,n,alt,tit,fr,rot,its,(p,w,h),tec,msg) in enumerate(U):
    if i=='maquina': L='<div class="maq" role="group" aria-label="Toque na sua máquina">'+''.join(f'<button type="button" class="maq__b" aria-pressed="false">{x}</button>' for x in its)+'</div>'
    else: L='<ul class="serve">'+''.join(f'<li>{ico("ok")}{x}</li>' for x in its)+'</ul>'
    on=' on' if k==0 else ''
    mini+=f'''<button type="button" class="mini{on}" id="m-{i}" aria-pressed="{'true' if k==0 else 'false'}" aria-controls="c-{i}"><span class="mini__f"><img data-src="assets/img/uso-{i}.jpg" width="1200" height="900" alt="{alt}"></span><span class="mini__n">{n}</span></button>'''
    pal+=f'''
      <article class="cena{on}" id="c-{i}" aria-labelledby="t-{i}">
        <div class="cena__bg"><img data-src="assets/img/uso-{i}.jpg" width="1200" height="900" alt="" data-video="assets/video/uso-{i}.mp4"></div>
        <div class="cena__p" aria-hidden="true"><div class="peca"><img data-src="assets/img/{p}.webp" width="{w}" height="{h}" alt=""><img class="eco" data-src="assets/img/{p}.webp" width="{w}" height="{h}" alt=""></div></div>
        <div class="cena__t">
          <h3 id="t-{i}" tabindex="-1">{tit}</h3>
          <p class="cena__f">{fr}</p>
          <p class="cena__r">{rot}:</p>{L}
          {zap("Pedir orçamento",msg)}
          <p class="cena__tec">Nome técnico: {tec}</p>
        </div>
      </article>'''
serv=''.join(f'<li><a class="pe__k" data-wa="{u[9]}" href="{W}">{u[1]}</a></li>' for u in U)+f'<li><a class="pe__k" data-wa="Olá! Vim pelo site. Quero reformar um painel elétrico. Vou mandar uma foto." href="{W}">Reforma de painel</a></li>'
letras=''.join('<span aria-hidden="true"> </span>' if c==' ' else f'<span aria-hidden="true" style="--l:{k}">{c}</span>' for k,c in enumerate('Pain Bras'))
F=[('visor',64.4,14.3,'Visor','Mostra a tensão que chega no painel.'),
('amarela',36,23.3,'Luz amarela','Atenção: a bomba fez força demais e teve sobrecarga.'),
('verde',56.6,36.5,'Luz verde','A bomba está ligada e trabalhando.'),
('chave',88.9,45.4,'Chave preta','Escolhe entre automático, desligado e manual.'),
('vermelho',68.8,71.3,'Botão vermelho','Emergência. Aperte para parar.')]
D=[('disj',21,24.5,'Disjuntores','Desligam a energia quando há um problema.'),
('cont',13.4,46,'Contatores','Ligam e desligam cada bomba.'),
('rele',41.6,52.3,'Relés de proteção','Evitam que o motor queime por sobrecarga.'),
('borne',29,76,'Ligação dos fios','Tudo no lugar certo, fácil de conferir.')]
def pts(v,lado):return ''.join(f'<button type="button" class="pt" style="left:{x}%;top:{y}%" data-t="{t}" data-d="{d}" data-c="{i}" aria-label="{t}"><i></i></button>' for i,x,y,t,d in v)
def leg(v):return ''.join(f'<li><button type="button" class="lg" data-c="{i}"><i class="cor cor--{i}"></i><span><b>{t}</b>{d}</span></button></li>' for i,x,y,t,d in v)
M=[('weg','WEG',174,160),('metaltex','Metaltex',360,107),('clamper','Clamper',346,82),('coel','Coel',228,160),('digimec','Digimec',206,135),('ascael','Ascael',360,129),('salomao','Salomão Eletronic',193,47)]
marcas=''.join(f'<li><img src="assets/img/marcas/{a}.png" alt="{b}" width="{w}" height="{h}" loading="lazy"></li>' for a,b,w,h in M)
luzes=''.join(f'<i style="left:{x/8.89:.1f}%;top:{y/13:.1f}%;--a:{k*.16+.5:.2f}s"></i>' for k,(x,y) in enumerate([(330,478),(503,474),(652,465),(782,461)]))
html=f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<link rel="canonical" href="https://www.painbras.com/">
<meta property="og:url" content="https://www.painbras.com/">
<meta property="og:title" content="Pain Bras | Montagem e reforma de painéis elétricos">
<meta property="og:description" content="Painel para bomba de água, máquina, incêndio e irrigação. Peça seu orçamento pelo WhatsApp.">
<meta property="og:type" content="website">
<meta property="og:image" content="https://www.painbras.com/assets/img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="pt_BR">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"LocalBusiness","name":"Pain Bras - Painéis Elétricos","description":"Montagem e reforma de painéis elétricos.","url":"https://www.painbras.com/","image":"https://www.painbras.com/assets/img/og.jpg","telephone":"+55-11-96480-7702","email":"painbras@gmail.com","address":{{"@type":"PostalAddress","streetAddress":"R. Irmã Clotilde, 195 - Vila Formosa","addressLocality":"São Paulo","addressRegion":"SP","postalCode":"03365-060","addressCountry":"BR"}},"sameAs":["https://www.instagram.com/pain.bras"]}}
</script>
<title>Pain Bras | Montagem e reforma de painéis elétricos em São Paulo</title>
<meta name="description" content="Montamos e reformamos painéis elétricos para bomba de água, máquina, incêndio, irrigação e elevador de carga. Peça seu orçamento pelo WhatsApp.">
<meta name="theme-color" content="#04111b">
<link rel="icon" href="assets/img/favicon.png">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="preload" as="font" type="font/woff2" href="assets/fontes/archivo.woff2" crossorigin>
<link rel="stylesheet" href="assets/css/estilo.css">
<script>document.documentElement.classList.add('js')</script>
</head>
<body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<symbol id="i-wa" viewBox="0 0 24 24"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.600 15L2 22l5.100-1.300A10 10 0 1 0 12 2zm0 18.200c-1.500 0-3-.4-4.300-1.200l-.3-.2-3 .8.800-2.900-.2-.3A8.200 8.200 0 1 1 12 20.200zm4.500-6.100c-.2-.1-1.500-.7-1.700-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.100-1.500-.7-2.500-1.300-3.500-3-.3-.4.300-.4.700-1.300.1-.2 0-.3 0-.5l-.8-1.800c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.300c-.2.300-.9.900-.9 2.200s.9 2.500 1.100 2.700c.1.2 1.800 2.800 4.500 3.900 1.700.7 2.300.8 3.100.7.5-.1 1.500-.6 1.700-1.200.2-.6.2-1.100.2-1.200-.1-.1-.3-.2-.6-.3z"/></symbol>
<symbol id="i-tel" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" d="M5 4h4l1.500 4.500-2 1.500a11 11 0 0 0 5.500 5.500l1.500-2L20 15v4a1.500 1.500 0 0 1-1.500 1.500C10.500 20.500 3.500 13.500 3.500 5.500A1.500 1.500 0 0 1 5 4z"/></symbol>
<symbol id="i-baixo" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="2.500" stroke-linecap="round" stroke-linejoin="round" d="m6 9 6 6 6-6"/></symbol>
<symbol id="i-ok" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="2.500" stroke-linecap="round" stroke-linejoin="round" d="m5 12.500 4.500 4.500L19 7.500"/></symbol>
<symbol id="i-foto" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" d="M4 7.500h3.500L9 5h6l1.500 2.500H20v11.500H4zM12 10a3.200 3.200 0 1 0 0 6.400 3.200 3.200 0 0 0 0-6.400z"/></symbol>
<symbol id="i-mic" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" d="M12 3a3 3 0 0 0-3 3v5a3 3 0 0 0 6 0V6a3 3 0 0 0-3-3zM5.500 11a6.500 6.500 0 0 0 13 0M12 17.500V21"/></symbol>
<symbol id="i-mapa" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" d="M12 21s7-6.200 7-11.500a7 7 0 0 0-14 0C5 14.800 12 21 12 21zM12 7a2.500 2.500 0 1 0 0 5 2.500 2.500 0 0 0 0-5z"/></symbol>
</defs></svg>

<a class="pular" href="#precisa">Ir para o conteúdo</a>
<header class="topo">
  <div class="caixa topo__in">
    <a class="marca" href="#inicio"><img src="assets/img/logo.webp" alt="" width="190" height="192"><span>Pain Bras</span></a>
    <nav class="menu" aria-label="Principal">
      <a href="#precisa">Painéis</a><a href="#reforma">Reforma</a><a href="#dentro">Por dentro</a><a href="#tecnico">Área técnica</a><a href="#contato">Contato</a>
    </nav>
    <a class="topo__tel" href="tel:+551123663815">{ico("tel")}<span>(11) 2366-3815</span></a>
  </div>
</header>

<main>
<section class="filme" id="inicio" aria-label="Apresentação">
  <div class="filme__tela">
    <picture><source media="(max-aspect-ratio: 95/100)" srcset="assets/filme/capa-cel.webp"><img class="filme__base" src="assets/filme/capa-pc.webp" width="1920" height="1080" alt="Painel elétrico da Pain Bras, com as luzes verdes acesas" fetchpriority="high"></picture>
    <video class="filme__v" muted loop playsinline autoplay preload="auto" disablepictureinpicture aria-hidden="true" tabindex="-1"></video>
    <script>(function(){{var v=document.querySelector('.filme__v');v.muted=true;if(matchMedia('(prefers-reduced-motion: reduce)').matches){{v.removeAttribute('autoplay');return}}v.src='assets/video/abertura-'+(innerWidth/innerHeight<.95?'cel':'pc')+'.mp4';var p=v.play();p&&p.catch(function(){{}})}})();
    /* as fotos da seção de baixo só disputam a conexão depois que o vídeo começa (ou se a pessoa descer antes) */
    (function(){{var f=0,v=document.querySelector('.filme__v');function m(){{if(f)return;if(document.readyState==='loading')return document.addEventListener('DOMContentLoaded',m);f=1;document.querySelectorAll('img[data-src]').forEach(function(i){{i.src=i.dataset.src;i.removeAttribute('data-src')}})}}v.addEventListener('playing',m);['scroll','touchstart','keydown'].forEach(function(n){{addEventListener(n,m,{{passive:true,once:true}})}});setTimeout(m,v.src?4000:0)}})()</script>
    <div class="filme__veu" aria-hidden="true"></div>
    <svg class="linha" aria-hidden="true"><path/><circle class="linha__a" r="26"/><circle class="linha__p" r="5"/></svg>
    <div class="fala">
      <h1>Montamos e reformamos painéis elétricos.</h1>
      <div class="fala__t">
        <p class="txt on" data-f="">Para bomba de água, máquina, incêndio e irrigação.</p>
        <p class="txt" data-f="disj" aria-hidden="true"><b>Disjuntor</b> Desliga a energia quando há um problema.</p>
        <p class="txt" data-f="cont" aria-hidden="true"><b>Contator</b> Liga e desliga cada bomba.</p>
        <p class="txt" data-f="rele" aria-hidden="true"><b>Relé de proteção</b> Evita que o motor queime.</p>
      </div>
      <div class="bts">{zap("<span class=so-pc>Falar no </span>WhatsApp")}<a class="bt bt--vidro" href="tel:+551123663815">{ico("tel")}<span>Ligar</span></a></div>
    </div>
    <div class="filme__pe"><button type="button" class="pausa" aria-pressed="false" aria-label="Pausar a animação"><i></i></button><a class="role" href="#precisa"><span>Escolha o seu painel</span>{ico("baixo")}</a></div>
  </div>
</section>

<section class="precisa" id="precisa">
  <div class="palco">
    <div class="escolha">
      <div class="cab"><h2 data-v>O que você precisa?</h2><p data-v><span class="so-toque">Toque na foto.</span><span class="so-mouse">Passe o mouse na foto.</span></p></div>
      <div class="minis">{mini}<a class="mini mini--foto" data-wa="Olá! Vim pelo site. Não sei qual painel eu preciso. Vou mandar uma foto." href="{W}">{ico("foto")}<span class="mini__n">Não sei. <br>Vou mandar foto</span></a></div>
    </div>
    <div class="palco__c">{pal}
    </div>
  </div>
</section>

<section class="ref" id="reforma">
  <div class="compara">
    <picture><source media="(max-width:900px)" srcset="assets/filme/novo-cel.webp"><img src="assets/filme/novo.webp" width="2560" height="1440" alt="Painel reformado: limpo, com os fios organizados" loading="lazy"></picture>
    <picture class="compara__v"><source media="(max-width:900px)" srcset="assets/filme/velho-cel.webp"><img src="assets/filme/velho.webp" width="2560" height="1440" alt="Painel antigo: com ferrugem e fios soltos" loading="lazy"></picture>
    <span class="puxa" aria-hidden="true"><i>{ico("baixo")}</i><i>{ico("baixo")}</i></span>
    <input type="range" min="0" max="100" value="64" aria-label="Comparar antes e depois da reforma">
    <span class="tag tag--a">Antes</span><span class="tag tag--d">Depois</span>
  </div>
  <div class="ref__t">
    <div><h2 data-v>Painel antigo? <br>Nós reformamos.</h2><p class="ref__p" data-v>Arraste a bolinha amarela.</p></div>
    <div class="ref__b"><p class="aviso" data-v><b>Não abra a porta do painel.</b> A foto de fora já ajuda.</p>
    <div data-v>{zap("Mandar foto do painel","Olá! Vim pelo site. Quero reformar um painel elétrico. Vou mandar uma foto.")}</div></div>
  </div>
  <p class="nota">Imagem ilustrativa, feita em 3D.</p>
</section>

<section class="como tela" id="como">
  <div class="caixa">
    <h2 data-v>Pedir é simples.</h2>
    <div class="trilho"><svg class="cabo" aria-hidden="true"><path class="cabo__f"/><path class="cabo__l"/><circle class="cabo__p" r="7"/></svg>
    <ol class="passos">
      <li class="passo"><span class="piloto"><i></i></span><div class="passo__f passo__f--zap luz" aria-hidden="true"><span class="passo__b"></span>
        <div class="bal bal--foto"><img src="assets/img/uso-bomba.jpg" width="1200" height="900" alt="" loading="lazy"></div>
        <div class="bal bal--voz">{ico("mic")}<span class="onda">{"".join(f'<i style="--h:{h/100};--n:{k}"></i>' for k,h in enumerate([30,55,80,45,95,60,35,75,50,90,40,65,30,55,25]))}</span></div></div>
        <div class="passo__t"><h3>1. Mande foto ou áudio</h3><p>Não precisa escrever.</p></div></li>
      <li class="passo"><span class="piloto"><i></i></span><div class="passo__f passo__f--dentro luz"><span class="passo__b"></span><img src="assets/img/painel-bomba-interno.webp" width="1100" height="737" alt="Peças dentro de um painel real" loading="lazy"></div>
        <div class="passo__t"><h3>2. Receba o orçamento</h3><p>Projeto feito para o seu caso. Sem compromisso.</p></div></li>
      <li class="passo"><span class="piloto"><i></i></span><div class="passo__f passo__f--pronto luz"><span class="passo__b"></span><span class="pronto"><img src="assets/img/painel-incendio.webp" width="798" height="1100" alt="Painel vermelho real, pronto e fechado" loading="lazy"><i class="aceso" style="--x:57.5%;--y:40.7%"></i><i class="aceso" style="--x:79%;--y:39%"></i></span></div>
        <div class="passo__t"><h3>3. Montamos e testamos</h3><p>Seu painel sai da oficina testado.</p></div></li>
    </ol><canvas class="faiscas" aria-hidden="true"></canvas></div>
  </div>
</section>

<section class="dentro tela" id="dentro">
  <div class="caixa">
    <div class="cab"><h2 data-v>Entenda o seu painel.</h2><p data-v>Toque nas luzes e nos botões.</p></div>
    <div class="vista" data-estado="fechado">
      <div class="vista__p">
        <div class="porta porta--f"><span class="sombra"></span><img src="assets/img/painel-bomba-condominio.webp" width="889" height="1300" alt="Painel fechado, com luzes, chaves e botão de emergência" loading="lazy">{pts(F,'f')}</div>
        <div class="porta porta--a"><img src="assets/img/painel-bomba-interno.webp" width="1100" height="737" alt="Painel aberto, com disjuntores, contatores e fios" loading="lazy">{pts(D,'a')}</div>
      </div>
      <div class="vista__t">
        <button type="button" class="bt bt--porta" aria-pressed="false"><span>Abrir a porta</span></button>
        <ul class="legs legs--f">{leg(F)}</ul>
        <ul class="legs legs--a">{leg(D)}</ul>
        <p class="nota">Este é um painel para bombas de água. Cada painel é feito para um uso.</p>
      </div>
    </div>
  </div>
</section>

<section class="tec tela" id="tecnico">
  <div class="caixa"><div class="tec__in">
    <div class="tec__t">
      <h2 data-v>Para engenheiros e compradores.</h2>
      <p data-v>Envie o diagrama, a lista de materiais ou a descrição do projeto. Montamos conforme a sua especificação.</p>
      <div class="bts" data-v><a class="bt bt--escuro" href="mailto:painbras@gmail.com?subject=Projeto%20de%20painel%20el%C3%A9trico&body=Ol%C3%A1!%20Segue%20o%20projeto%20para%20or%C3%A7amento.%0A%0AEmpresa%3A%0AAplica%C3%A7%C3%A3o%3A%0ATens%C3%A3o%20e%20pot%C3%AAncia%3A%0APrazo%20desejado%3A">Enviar projeto por e-mail</a><a class="link" href="assets/catalogo-painbras.pdf" target="_blank" rel="noopener">Abrir catálogo (PDF)</a></div>
    </div>
    <details class="fichad" data-v open><summary>Ver ficha técnica {ico("baixo")}</summary><dl class="ficha">
      <div><dt>Partida de motores</dt><dd>Estrela-triângulo e inversor de frequência</dd></div>
      <div><dt>Comando</dt><dd>Manual ou automático, com ou sem CLP</dd></div>
      <div><dt>Bombas</dt><dd>Recalque com revezamento automático</dd></div>
      <div><dt>Proteções</dt><dd>Sobrecarga, falta e falha de fase, sobretensão</dd></div>
      <div><dt>Incêndio</dt><dd>Sistema pressurizado com bomba jockey; botoeiras de 2 ou 3 fios, 24 V</dd></div>
      <div><dt>Distribuição</dt><dd>Quadros para indústria, comércio e residência</dd></div>
    </dl></details>
  </div>
  <div class="pecas"><h3 data-v>Usamos peças de marcas conhecidas.</h3><ul class="marcas" data-v>{marcas}</ul></div>
  </div>
</section>

<section class="aperte" id="contato">
  <picture class="aperte__f"><source media="(max-width:900px)" srcset="assets/filme/botao0-cel.webp"><img src="assets/filme/botao0.webp" width="1600" height="900" alt="" loading="lazy"></picture>
  <picture class="aperte__f aperte__on"><source media="(max-width:900px)" srcset="assets/filme/botao1-cel.webp"><img src="assets/filme/botao1.webp" width="1600" height="900" alt="" loading="lazy"></picture>
  <a class="aperte__b" data-wa href="{W}" aria-label="Falar com a Pain Bras no WhatsApp, (11) 96480-7702"><span>{ico("wa")}</span></a>
  <div class="caixa aperte__t"><h2 data-v>Aperte o verde e fale com a Pain Bras.</h2><p data-v>WhatsApp <b>(11) 96480-7702</b></p></div>
</section>
</main>

<footer class="pe tela">
  <div class="caixa pe__in">
    <div class="pe__g">
      <div class="pe__c" data-v><h3>Fale com a gente</h3>
        <a class="pe__z" data-wa href="{W}"><span class="pe__i pe__i--v">{ico("wa")}</span><span><small>WhatsApp</small><b>(11) 96480-7702</b></span></a>
        <a class="pe__z" href="tel:+551123663815"><span class="pe__i">{ico("tel")}</span><span><small>Telefone</small><b>(11) 2366-3815</b></span></a>
        <a class="pe__k" href="mailto:painbras@gmail.com">painbras@gmail.com</a>
      </div>
      <div class="pe__c" data-v><h3>O que fazemos</h3><ul>{serv}</ul></div>
      <div class="pe__c" data-v><h3>Onde estamos</h3>
        <address>Rua Irmã Clotilde, 195 <br>Vila Formosa, São Paulo</address>
        <div class="pe__m2"><a class="bt bt--vidro" href="https://www.google.com/maps/search/?api=1&query=Rua+Irm%C3%A3+Clotilde+195+Vila+Formosa+S%C3%A3o+Paulo" target="_blank" rel="noopener">{ico("mapa")}<span>Google Maps</span></a>
        <a class="bt bt--vidro" href="https://waze.com/ul?q=Rua%20Irm%C3%A3%20Clotilde%20195%20Vila%20Formosa%20S%C3%A3o%20Paulo&navigate=yes" target="_blank" rel="noopener">{ico("mapa")}<span>Waze</span></a></div>
      </div>
      <div class="pe__c pe__c--2" data-v><h3>Veja mais</h3><ul>
        <li><a class="pe__k" href="assets/catalogo-painbras.pdf" target="_blank" rel="noopener">Catálogo (PDF)</a></li>
        <li><a class="pe__k" href="https://www.instagram.com/pain.bras" target="_blank" rel="noopener">Instagram @pain.bras</a></li>
        <li><a class="pe__k" href="#tecnico">Área técnica</a></li>
        <li><a class="pe__k" href="#inicio">Voltar ao começo</a></li></ul>
      </div>
    </div>
    <p class="pe__s" data-v>Ao comprar da Pain Bras, você ajuda uma criança em situação de vulnerabilidade social.</p>
    <p class="letreiro" role="img" aria-label="Pain Bras">{letras}</p>
    <p class="pe__f">© 2026 Pain Bras. As fotos dos painéis são reais. O painel em 3D e as fotos dos locais e das máquinas são ilustrativos.</p>
  </div>
</footer>

<a class="flut" data-wa href="{W}" aria-label="Falar no WhatsApp">{ico("wa")}</a>
<script src="assets/js/filme.js" defer></script>
<script src="assets/js/site.js" defer></script>
</body>
</html>'''
open('index.html','w',encoding='utf-8',newline='\n').write(html)
