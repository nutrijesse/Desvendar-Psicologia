#!/usr/bin/env python3
"""Gera as páginas internas do site (Abordagens, Blog e artigos).

Uso (na raiz do repositório):  python3 tools/build_pages.py

- Textos dos artigos: conteudo/posts/<slug>.html
- Metadados (título, data, resumo): lista POSTS abaixo
- Saída: abordagens/index.html, blog/index.html e <slug>/index.html
  (os artigos mantêm as mesmas URLs do WordPress antigo: /<slug>/)
"""
import html, os, re, unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://desvendarpsicologia.com.br"
WA = "https://wa.me/5531998517396?text=Ol%C3%A1,%20Janete!%20Gostaria%20de%20saber%20mais%20sobre%20sua%20consulta!"

POSTS = [
    dict(slug="morrer-de-amor-pode-nao-ser-so-poesia", date="2024-09-10",
         title="Morrer de amor pode não ser só poesia",
         resumo="Suas emoções podem te fazer adoecer: muitas doenças têm um fator emocional associado, numa ligação direta entre a saúde emocional e a física."),
    dict(slug="gerenciamento-do-tempo-onipotencia-e-competitividadeouse-voce-acredita-que-e-possivel-gerenciar-o-tempo", date="2024-09-03",
         title="Gerenciamento do tempo, onipotência e competitividade",
         subtitulo="…ou, se você acredita que é possível gerenciar o tempo…",
         resumo="O marketing do “gerenciamento do tempo” promete sucesso em tudo ao mesmo tempo. O que isso faz com quem chega à terapia se sentindo inadequado?"),
    dict(slug="como-e-a-consulta-e-o-tratamento-comigo", date="2024-09-03",
         title="Como é a consulta em psicoterapia e o tratamento comigo",
         resumo="Como funcionam as primeiras sessões, o histórico de vida, a duração do processo e as bases do trabalho: Gestalt-terapia, Fenomenologia e EMDR."),
    dict(slug="sobre-a-orientacao-vocacional-profissional", date="2024-09-03",
         title="Sobre a orientação vocacional/profissional",
         resumo="O que é a orientação vocacional, para quem serve, como acontecem os encontros e por que a escolha de uma profissão importa tanto."),
    dict(slug="angustia-e-psicoterapia", date="2024-09-03",
         title="Angústia e psicoterapia",
         resumo="A angústia como percurso de autoconhecimento, e a psicoterapia como espaço para acolhê-la em vez de fugir dela."),
]
MESES = ["janeiro","fevereiro","março","abril","maio","junho","julho","agosto","setembro","outubro","novembro","dezembro"]

def data_br(iso):
    y, m, d = iso.split("-")
    return f"{int(d)} de {MESES[int(m)-1]} de {y}"

def slugify(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

def e(s):
    return html.escape(s, quote=True)

BRAND_SVG = '''<svg class="brand-mark" viewBox="0 0 44 44" fill="none">
        <circle cx="20" cy="20" r="16" fill="#B9852F" opacity="0.35"/>
        <circle cx="26" cy="24" r="16" fill="#2F4A43"/>
        <path d="M20 15c4 0 7 3.5 7 9s-3 9-7 9" stroke="#E4C98A" stroke-width="1.6" fill="none" stroke-linecap="round"/>
      </svg>'''
FOOT_SVG = '''<svg width="32" height="32" viewBox="0 0 44 44" fill="none"><circle cx="20" cy="20" r="16" fill="#B9852F" opacity="0.35"/><circle cx="26" cy="24" r="16" fill="#E4C98A"/><path d="M20 15c4 0 7 3.5 7 9s-3 9-7 9" stroke="#1D2F2A" stroke-width="1.6" fill="none" stroke-linecap="round"/></svg>'''
WA_SVG = '<svg width="26" height="26" viewBox="0 0 24 24" fill="none"><path d="M17.5 14.4c-.3-.2-1.8-.9-2.1-1-.3-.1-.5-.2-.7.2-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.2-1.3-.5-2.4-1.5-.9-.8-1.5-1.8-1.6-2.1-.2-.3 0-.5.1-.6.1-.1.3-.3.4-.5.1-.1.2-.3.3-.5.1-.2 0-.4 0-.5-.1-.2-.7-1.6-.9-2.2-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5 2.5 1 3 .8 3.6.8.6-.1 1.8-.7 2-1.4.3-.7.3-1.3.2-1.4-.1-.1-.3-.2-.6-.4z" fill="currentColor"/></svg>'

NAV = [
    ("Currículo", "/#curriculo"), ("Sobre mim", "/#sobremim"), ("Abordagens", "/abordagens/"),
    ("Serviços", "/#servicos"), ("Tratamentos", "/#tratamentos"), ("Depoimentos", "/#depoimentos"),
    ("Blog", "/blog/"), ("Contato", "#contato"),
]

def page(title, desc, body, canonical, active=None, og_type="website"):
    cur = ' aria-current="page"'
    nav = "\n".join(
        f'      <li><a href="{h}"{cur if n == active else ""}>{n}</a></li>' for n, h in NAV)
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}{canonical}">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}{canonical}">
<meta property="og:locale" content="pt_BR">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,600;0,700;0,800;0,900;1,500;1,600;1,700;1,800;1,900&family=Cormorant+Garamond:ital,wght@1,600;1,700&family=Public+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css">
<link rel="stylesheet" href="/assets/pages.css">
</head>
<body class="subpage">

<header>
  <nav class="nav">
    <a href="/" class="brand" aria-label="Desvendar Psicologia — início">
      <img class="brand-logo" src="/assets/logo-desvendar.png" alt="Desvendar Psicologia">
    </a>
    <ul class="nav-links" id="navLinks">
{nav}
    </ul>
    <a class="nav-cta btn-pulse" href="{WA}">Agende sua consulta</a>
    <button class="menu-toggle" id="menuToggle" aria-label="Abrir menu"><span></span><span></span><span></span></button>
  </nav>
</header>

{body}

<footer id="contato">
  <div class="wrap">
    <div class="footer-grid">
      <div>
        <div class="footer-brand">
          {FOOT_SVG}
          <h3>Desvendar Psicologia</h3>
        </div>
        <p class="brand-tag">Psicoterapia clínica com Janete de Paiva Borges — online para todo o Brasil e presencial em Lagoa Santa – MG.</p>
      </div>
      <div>
        <h4>Contato</h4>
        <div class="contact-line">📱 <a class="link" href="https://wa.me/5531998517396">(31) 9 9851-7396</a></div>
        <div class="contact-line">✉️ <a class="link" href="mailto:psicjan@yahoo.com.br">psicjan@yahoo.com.br</a></div>
        <div class="contact-line">📍 Presencial em Lagoa Santa – MG<br>Online para todo o Brasil</div>
      </div>
      <div>
        <h4>Navegação</h4>
        <div class="contact-line"><a class="link" href="/#curriculo">Currículo</a></div>
        <div class="contact-line"><a class="link" href="/#sobremim">Sobre mim</a></div>
        <div class="contact-line"><a class="link" href="/abordagens/">Abordagens</a></div>
        <div class="contact-line"><a class="link" href="/#tratamentos">Tratamentos</a></div>
        <div class="contact-line"><a class="link" href="/#depoimentos">Depoimentos</a></div>
        <div class="contact-line"><a class="link" href="/blog/">Blog</a></div>
      </div>
    </div>
    <div class="footer-bottom">
      <span>Psicóloga Responsável: Janete de Paiva Borges — CRP 04-20965</span>
      <span>© 2026 Desvendar Psicologia</span>
    </div>
  </div>
</footer>

<a class="float-wa show" id="floatWa" href="{WA}" aria-label="Falar no WhatsApp">
  {WA_SVG}
</a>

<script>
  const toggle = document.getElementById('menuToggle');
  const links = document.getElementById('navLinks');
  toggle.addEventListener('click', () => links.classList.toggle('open'));
  links.querySelectorAll('a').forEach(a => a.addEventListener('click', () => links.classList.remove('open')));
  const io = new IntersectionObserver((es) => es.forEach(x => {{ if (x.isIntersecting) x.target.classList.add('in'); }}), {{ threshold: 0.12 }});
  document.querySelectorAll('.reveal').forEach(el => io.observe(el));
</script>
</body>
</html>
'''

CTA = f'''<section class="cta-section">
  <div class="wrap">
    <div class="cta-banner reveal">
      <h2>Pronta para começar essa jornada?</h2>
      <p>Marque uma conversa inicial e entenda como a terapia pode te ajudar a se desvendar.</p>
      <a class="btn btn-pulse" href="{WA}">Agende pelo WhatsApp</a>
    </div>
  </div>
</section>'''

# ----------------------------------------------------------------- ABORDAGENS
ABORDAGENS = [
    ("Gestalt-Terapia", "A base do meu trabalho",
     ["Considera o contexto total de vida da pessoa e vai além da cognição e da racionalidade: valoriza o contato e o reconhecimento de todos os sentimentos e sensações experimentados, e busca o que há de singular e positivo em cada um.",
      "Defende a integração entre pensamentos e corpo, para ampliar a consciência de si e do modo como vivemos e nos relacionamos, abrindo possibilidades e escolhas mais acertadas. Sentimentos, pensamentos e comportamentos são olhados no presente, sem desconsiderar o passado.",
      "A relação com o terapeuta é horizontal, ao mesmo tempo apoiadora e confrontativa. O propósito é ajudar você, ao longo do tempo, a desenvolver autorregulação, autoaceitação e autoconfiança, usando os seus próprios recursos para superar impasses."]),
    ("Fenomenologia Existencial", "Uma das bases da Gestalt-terapia",
     ["Aqui, a atitude do terapeuta é oferecer um espaço de cuidado e atenção plena, sem interpretações teóricas rígidas e prévias, para que você possa desvelar as muitas possibilidades de existir no mundo, para além das imposições externas do cotidiano.",
      "O espaço terapêutico se torna um abrigo de franca interlocução e sem direcionamentos, em que você pode expressar limites, medos e expectativas, atribuir às suas experiências os seus próprios significados e conduzir as escolhas mais condizentes com o seu modo próprio de existir."]),
    ("TCC", "Terapia Cognitivo-Comportamental",
     ["Parte da relação entre pensamentos, emoções e comportamentos. O trabalho é identificar padrões de pensamento e de ação que mantêm o sofrimento e construir, passo a passo, formas mais flexíveis e funcionais de lidar com as situações.",
      "É uma abordagem mais estruturada, com objetivos definidos em conjunto e estratégias práticas, que podem incluir atividades para fazer entre as sessões."]),
    ("EMDR", "Terapia do Trauma",
     ["Abordagem reconhecida pela OMS, com intervenções eficientes baseadas em evidências. Surgiu das descobertas da neurociência e se baseia na estimulação bilateral do cérebro, por meio de movimentos oculares, para o reprocessamento de memórias traumáticas e de eventos adversos.",
      "Faço uso do EMDR em situações específicas: quando as questões trazidas ao consultório se relacionam a eventos traumáticos ou muito estressores, presentes ou passados, que não foram adequadamente processados e podem estar na base dos sintomas atuais."]),
    ("Psicoterapia Baseada em Evidências", "Formação mais recente (InPBE)",
     ["Reúne o que a pesquisa científica já mostrou funcionar para cada tipo de demanda, a experiência clínica da terapeuta e as características, valores e preferências de cada pessoa.",
      "Na prática, significa escolher caminhos com respaldo científico e acompanhar o progresso ao longo do processo, ajustando o trabalho quando necessário."]),
    ("Psicossomática", "Quando corpo e emoção se encontram",
     ["Muitas doenças têm um fator emocional associado ao seu surgimento e à sua manutenção. Na abordagem psicossomática, olhamos para a ligação direta entre a saúde emocional e a física, em um cuidado que dialoga com outras áreas da saúde.",
      "É um campo de especialização da minha formação, que se soma às demais abordagens quando as queixas do corpo e as emoções caminham juntas."]),
]

def build_abordagens():
    blocks = []
    for i, (nome, sub, paras) in enumerate(ABORDAGENS, 1):
        tone = "alt" if i % 2 == 0 else "light"
        ps = "\n".join(f"          <p>{e(p)}</p>" for p in paras)
        blocks.append(f'''<section class="abordagem abordagem-{tone}" id="{slugify(nome)}">
  <div class="wrap abordagem-grid reveal">
    <div class="abordagem-head">
      <span class="abordagem-num">{i:02d}</span>
      <h2>{e(nome)}</h2>
      <p class="abordagem-sub">{e(sub)}</p>
    </div>
    <div class="abordagem-body">
{ps}
    </div>
  </div>
</section>''')
    chips = "".join(f'<a href="#{slugify(n)}">{e(n)}</a>' for n, _, _ in ABORDAGENS)
    body = f'''<section class="page-hero">
  <div class="wrap">
    <p class="page-kicker">Como eu trabalho</p>
    <h1>Abordagens</h1>
    <p class="page-lead">Cada pessoa é única, e o trabalho também. Meu trabalho se apoia em abordagens que conversam entre si, e a combinação é pensada a partir do que você traz e do que faz sentido para o seu momento.</p>
    <div class="page-chips">
      {chips}
    </div>
  </div>
</section>

{chr(10).join(blocks)}

<section class="abordagem-nota">
  <div class="wrap reveal">
    <p>Quer entender melhor como é uma sessão, o histórico de vida e a duração do processo? Leia <a class="link-gold" href="/como-e-a-consulta-e-o-tratamento-comigo/">como é a consulta e o tratamento comigo</a>.</p>
  </div>
</section>

{CTA}'''
    return page("Abordagens — Desvendar Psicologia | Janete de Paiva Borges",
                "Gestalt-Terapia, Fenomenologia Existencial, TCC, EMDR, Psicoterapia Baseada em Evidências e Psicossomática: as abordagens do trabalho de Janete de Paiva Borges.",
                body, "/abordagens/", active="Abordagens")

# ----------------------------------------------------------------------- BLOG
def minutos(fragmento):
    palavras = len(re.sub(r"<[^>]+>", " ", fragmento).split())
    return max(1, round(palavras / 200))

def build_blog():
    cards = []
    for i, p in enumerate(sorted(POSTS, key=lambda x: x["date"], reverse=True)):
        frag = (ROOT / "conteudo/posts" / f'{p["slug"]}.html').read_text(encoding="utf-8")
        cover = ROOT / "assets" / f'capa-{p["slug"]}.jpg'
        if cover.exists():
            art = f'<img class="post-cover" src="/assets/{cover.name}" alt="" loading="lazy">'
        else:
            art = f'<div class="post-art" aria-hidden="true"><span>{["✦","❝","✧","❖","✦"][i % 5]}</span></div>'
        cards.append(f'''    <a class="post-card reveal" href="/{p["slug"]}/">
      {art}
      <div class="post-info">
        <p class="post-meta">{data_br(p["date"])} · {minutos(frag)} min de leitura</p>
        <h2>{e(p["title"])}</h2>
        <p class="post-resumo">{e(p["resumo"])}</p>
        <span class="post-link">Ler artigo →</span>
      </div>
    </a>''')
    body = f'''<section class="page-hero">
  <div class="wrap">
    <p class="page-kicker">Textos</p>
    <h1>Blog</h1>
    <p class="page-lead">Reflexões sobre saúde emocional, psicoterapia e os desafios de viver hoje.</p>
  </div>
</section>

<section class="blog-list">
  <div class="wrap">
    <div class="post-grid">
{chr(10).join(cards)}
    </div>
  </div>
</section>

{CTA}'''
    return page("Blog — Desvendar Psicologia | Janete de Paiva Borges",
                "Artigos sobre psicoterapia, angústia, saúde emocional, orientação vocacional e mais, por Janete de Paiva Borges.",
                body, "/blog/", active="Blog")

def build_post(p):
    frag = (ROOT / "conteudo/posts" / f'{p["slug"]}.html').read_text(encoding="utf-8")
    outros = [q for q in sorted(POSTS, key=lambda x: x["date"], reverse=True) if q["slug"] != p["slug"]][:3]
    mais = "\n".join(f'      <li><a href="/{q["slug"]}/">{e(q["title"])}</a></li>' for q in outros)
    sub = f'<p class="artigo-sub">{e(p["subtitulo"])}</p>' if p.get("subtitulo") else ""
    body = f'''<section class="page-hero page-hero-artigo">
  <div class="wrap">
    <a class="voltar" href="/blog/">← Blog</a>
    <h1>{e(p["title"])}</h1>
    {sub}
    <p class="artigo-meta">Janete de Paiva Borges · {data_br(p["date"])} · {minutos(frag)} min de leitura</p>
  </div>
</section>

<article class="artigo">
  <div class="artigo-corpo">
{frag}
  </div>
  <div class="artigo-assinatura">
    <strong>Janete de Paiva Borges</strong>
    <span>Psicóloga clínica · CRP 04/20965</span>
  </div>
</article>

<section class="mais-artigos">
  <div class="wrap">
    <h3>Continue lendo</h3>
    <ul>
{mais}
    </ul>
  </div>
</section>

{CTA}'''
    return page(f'{p["title"]} — Desvendar Psicologia', p["resumo"], body, f'/{p["slug"]}/', active="Blog", og_type="article")

def write(rel, content):
    out = ROOT / rel
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(content, encoding="utf-8")
    print("ok", rel)

if __name__ == "__main__":
    write("abordagens/index.html", build_abordagens())
    write("blog/index.html", build_blog())
    for p in POSTS:
        write(f'{p["slug"]}/index.html', build_post(p))
