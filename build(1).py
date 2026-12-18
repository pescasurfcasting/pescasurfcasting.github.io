#!/usr/bin/env python3
"""Genera la web estática leyendo los artículos publicados de Supabase."""
import os,re,sys,json,html,shutil,urllib.request
SITE=os.environ.get('SITE_URL','https://TU-DOMINIO.com').rstrip('/')
YT='https://www.youtube.com/@pesca.surfcasting'
HERO_SLUG='donde-lanzar-surfcasting'
OUT=os.environ.get('OUT_DIR','_site')
MES='ene feb mar abr may jun jul ago sep oct nov dic'.split()
def load():
    f=os.environ.get('POSTS_JSON')
    if f:return json.load(open(f))
    u=os.environ['SUPABASE_URL'].rstrip('/');k=os.environ['SUPABASE_ANON_KEY']
    r=urllib.request.Request(u+'/rest/v1/posts?select=*&published=eq.true&order=published_at.desc,created_at.desc',headers=({'apikey':k} if k.startswith('sb_') else {'apikey':k,'Authorization':'Bearer '+k}))
    return json.load(urllib.request.urlopen(r,timeout=30))
def fdate(s):y,m,d=s[:10].split('-');return '%d %s %s'%(int(d),MES[int(m)-1],y)
posts=load()
if not posts:sys.exit('No hay artículos publicados: se cancela para no vaciar la web.')
for p in posts:
    p['date']=fdate(p['published_at']);p['min']='%s min de lectura'%(p.get('read_minutes') or 5)
    p['cover']=p.get('cover_url') or '';p['alt']=html.escape(p.get('cover_alt') or '')
KEEP=re.compile(r'^(sobre-mi|contacto|privacidad|404|admin|google[0-9a-f]+)\.html$')
def ign(d,names):return [n for n in names if (n.endswith('.html') and not KEEP.match(n)) or n in('.git','.github','_site','build.py','sitemap.xml') or n.endswith(('.sql','.md','.yml','.json'))]
shutil.rmtree(OUT,ignore_errors=True);shutil.copytree('.',OUT,ignore=ign)
for r,_,fs in os.walk(OUT):
    for fn in fs:
        if fn.endswith(('.html','.txt','.xml')):
            p=os.path.join(r,fn);t=open(p,encoding='utf-8').read()
            if 'https://TU-DOMINIO.com' in t:open(p,'w',encoding='utf-8').write(t.replace('https://TU-DOMINIO.com',SITE))
def write(n,t):open(os.path.join(OUT,n),'w',encoding='utf-8').write(t)
def absu(u):return u if u.startswith('http') else SITE+'/'+u.lstrip('/')
def head(title,desc,path,og,extra=''):
    t=html.escape(title);d=html.escape(desc);u=SITE+'/'+path
    return f'''<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{t}</title><meta name="description" content="{d}"><link rel="canonical" href="{u}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Pesca Surfcasting"><meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:url" content="{u}"><meta property="og:image" content="{og}"><meta property="og:locale" content="es_ES">
<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#07182b">
<link rel="icon" type="image/png" sizes="192x192" href="favicon.png"><link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,700&family=Manrope:wght@400;500;700&display=swap">
<link rel="stylesheet" href="style.css">{extra}</head><body><div id="pr"></div>
'''
NAV=[('index.html','Inicio'),('blog.html','Blog'),('sobre-mi.html','Sobre mí'),('contacto.html','Contacto')]
def top(cur):
    n=''.join('<a href="%s"%s>%s</a>'%(k,' class="on"' if k==cur else '',v) for k,v in NAV)
    return f'<header><div class="bar"><a class="logo" href="index.html" aria-label="Pesca Surfcasting, inicio"><img src="logo.webp" alt="Pesca Surfcasting" width="900" height="300"></a><nav aria-label="Principal">{n}<a class="btn" href="{YT}" target="_blank" rel="noopener">YouTube</a></nav></div></header>\n<main>'
FOOT=f'''</main>
<footer><div class="wrap"><div><img src="logo.webp" alt="Pesca Surfcasting" width="900" height="300"><p style="margin:10px 0 0">© 2026 Pesca Surfcasting. Algunas imágenes son ilustrativas y se han generado con IA.</p></div><div><a href="blog.html">Blog</a><a href="sobre-mi.html">Sobre mí</a><a href="contacto.html">Contacto</a><a href="privacidad.html">Privacidad y cookies</a><a href="{YT}" target="_blank" rel="noopener">YouTube</a></div></div></footer>
<script src="site.js" defer></script></body></html>'''
def card(p,lead=False):
    im=f'<img src="{p["cover"]}" alt="{p["alt"]}" loading="lazy" width="1000" height="667">' if p['cover'] else '<div class="ph"></div>'
    return f'<a class="pc{" lead" if lead else ""}" href="{p["slug"]}.html"><div class="im">{im}</div><div class="tx"><span class="tag">{html.escape(p["category"])}</span><h3>{html.escape(p["title"])}</h3><p>{html.escape(p["description"])}</p><span class="meta">{p["date"]}</span><span class="meta">{p["min"]}</span></div></a>'
def grid(l,lead=False):return '<div class="pg">'+''.join(card(p,lead and i==0) for i,p in enumerate(l))+'</div>'
byslug={p['slug']:p for p in posts};f=posts[0]
hp=byslug.get(HERO_SLUG) or next((p for p in posts if p['cover']),f)
hero=f'linear-gradient(100deg,#07182bf2 22%,#07182bb3 58%,#07182b55),url({hp["cover"]})' if hp['cover'] else 'linear-gradient(135deg,#1565a8,#07182b)'
rows=''.join(f'<a href="{s}.html"><h3>{t}</h3><p>{d}</p></a>' for s,t,d in [('montajes-surfcasting-invierno','Montajes y aparejos','Los cinco montajes para pescar con temporal.'),('leer-playa-surfcasting','Leer la playa','Barras, canales, corrientes y mareas.'),('doradas-surfcasting-septiembre-octubre','Especies y cebos','Doradas, lubinas, bailas y sus cebos.')] if s in byslug)
rowsh=f'<section><div class="sh"><h2>Explora por tema</h2></div><div class="rows">{rows}</div></section>' if rows else ''
write('index.html',head('Pesca Surfcasting: guías y tutoriales de pesca desde la playa','Guías de surfcasting escritas: montajes, cebos, mareas y cómo leer la playa. Los vídeos del canal @pesca.surfcasting, ahora en texto.','',SITE+'/og-default.jpg')+top('index.html')+f'''<div class="hero" style="background-image:{hero}"><div class="wrap"><div class="ht"><h1>Pesca desde la playa, explicada con calma</h1><p>Los vídeos del canal, ahora en texto: montajes, cebos y mareas para consultar cuando los necesites.</p><div class="acts"><a class="btn" href="blog.html">Leer el blog</a><a class="btn ghost" href="{YT}" target="_blank" rel="noopener">Ver el canal</a></div><a class="hf" href="{f['slug']}.html"><span>Último artículo</span><b>{html.escape(f['title'])}</b></a></div><img class="hl" src="logo-completo.webp" alt="Logotipo de Pesca Surfcasting" width="960" height="640"></div></div>
<div class="wrap"><section><div class="sh"><h2>Lo último</h2><a href="blog.html">Ver todo el blog</a></div>{grid(posts[:4],True)}</section><div class="ad-slot" data-slot="inicio"></div>{rowsh}
<div class="yt"><div><h2>Mejor con el vídeo</h2><p>Cada artículo tiene su vídeo en YouTube. Suscríbete para no perderte ninguno.</p></div><a class="btn" href="{YT}" target="_blank" rel="noopener">Suscribirme</a></div></div>'''+FOOT)
write('blog.html',head('Blog de surfcasting: guías y tutoriales | Pesca Surfcasting','Todos los artículos: montajes, cebos, mareas, corrientes y cómo leer la playa para pescar a surfcasting.','blog.html',SITE+'/og-default.jpg')+top('blog.html')+f'<div class="wrap"><section><h1 class="pt">Blog</h1><p class="lede">Guías largas y prácticas sobre surfcasting, basadas en los vídeos del canal.</p>{grid(posts)}</section><div class="ad-slot" data-slot="blog"></div></div>'+FOOT)
strip=lambda t:re.sub('<[^>]+>','',t).strip()
for p in posts:
    s=p['slug'];body=p['body_html']
    hs=[m.start() for m in re.finditer(r'<h3>',body)]
    if len(hs)>=4:i=hs[len(hs)//3];body=body[:i]+'<div class="ad-slot" data-slot="articulo-medio"></div>'+body[i:]
    m=re.search(r'<h3>\s*Preguntas frecuentes\s*</h3>(.*?)(?=<h3>\s*Conclusi|$)',body,re.S|re.I)
    qa=re.findall(r'<h3>([^<]*)</h3>\s*<p>((?:[^<]|<(?!/p>))*)</p>',m.group(1)) if m else []
    og=absu(p['cover']) if p['cover'] else SITE+'/og-default.jpg'
    ld=[{"@context":"https://schema.org","@type":"Article","headline":p['title'],"description":p['description'],"image":[og],"datePublished":p['published_at'][:10],"dateModified":(p.get('updated_at') or p['published_at'])[:10],"inLanguage":"es","author":{"@type":"Organization","name":"Pesca Surfcasting"},"publisher":{"@type":"Organization","name":"Pesca Surfcasting","logo":{"@type":"ImageObject","url":SITE+"/favicon.png"}},"mainEntityOfPage":SITE+'/'+s+'.html'}]
    if qa:ld.append({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":strip(q),"acceptedAnswer":{"@type":"Answer","text":strip(a)}} for q,a in qa]})
    ex=''.join('<script type="application/ld+json">%s</script>'%json.dumps(x,ensure_ascii=False).replace('</','<\\/') for x in ld)
    rel=[x for x in posts if x is not p and x['category']==p['category']][:3];rel+=[x for x in posts if x is not p and x not in rel][:3-len(rel)]
    bg=f' style="background-image:linear-gradient(180deg,#07182b99,#07182bf5),url({p["cover"]})"' if p['cover'] else ''
    pg=head(p['title']+' | Pesca Surfcasting',p['description'],s+'.html',og,ex).replace('og:type" content="website"','og:type" content="article"',1)+top('blog.html')+f'<div class="ahead"{bg}><div class="in"><span class="tag">{html.escape(p["category"])}</span><h1>{html.escape(p["title"])}</h1><div class="meta"><span>{p["date"]}</span><span>{p["min"]}</span></div></div></div><article class="read">{body}<p><a class="btn" href="{YT}" target="_blank" rel="noopener">Ver el vídeo en YouTube</a></p><div class="author"><img src="logo-completo.webp" alt="" width="960" height="640"><p><b>Pesca Surfcasting</b><br>Pesca desde la playa, explicada con calma.</p></div></article><div class="wrap"><section><div class="sh"><h2>Sigue leyendo</h2></div>{grid(rel)}</section></div>'+FOOT
    write(s+'.html',pg)
urls=[('',None),('blog.html',None),('sobre-mi.html',None),('contacto.html',None),('privacidad.html',None)]+[(p['slug']+'.html',(p.get('updated_at') or p['published_at'])[:10]) for p in posts]
write('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('<url><loc>%s/%s</loc>%s</url>\n'%(SITE,u,'<lastmod>%s</lastmod>'%d if d else '') for u,d in urls)+'</urlset>\n')
print('Generados',len(posts),'artículos en',OUT)
