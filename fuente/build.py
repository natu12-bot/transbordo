import sys,io,json,re,contextlib,copy
import content as c,content2 as c2,content3 as c3,content4 as c4,sqlite3,subprocess,base64
def ex(code):
    f=io.StringIO()
    with contextlib.redirect_stdout(f): exec(compile(code,'<l>','exec'),{'__name__':'__main__'})
    return f.getvalue()
def rp(z): return f"{type(z).__name__}({', '.join(f'{a}={b!r}' for a,b in vars(z).items())})" if type(z).__module__=='m' else repr(z)
def sql(q,db):
    x=sqlite3.connect(':memory:');x.executescript(db);ps=[s for s in q.split(';') if s.strip()]
    for s in ps: cu=x.execute(s)
    return dict(c=[d[0] for d in cu.description],r=[list(f) for f in cu.fetchall()],ord='ORDER BY' in q.upper().split(')')[-1])
def trace(code):
    out=io.StringIO();ev=[]
    def snap(fr):
        st=[];x=fr
        while x and x.f_code.co_filename=='<l>': st.append(x);x=x.f_back
        v=[]
        for x in reversed(st):
            n='' if x.f_code.co_name=='<module>' else x.f_code.co_name
            v+=[[n,k,rp(z)] for k,z in x.f_locals.items() if not k.startswith('__') and not callable(z)]
        return v
    def t(fr,e,a):
        if fr.f_code.co_filename!='<l>' or (fr.f_code.co_name!='<module>' and not fr.f_code.co_flags&2): return None
        if e in('line','return'): ev.append((e,fr.f_lineno,snap(fr),out.getvalue(),fr.f_code.co_name,repr(a) if e=='return' else None,fr.f_back.f_lineno))
        return t
    co=compile(code,'<l>','exec')
    with contextlib.redirect_stdout(out):
        sys.settrace(t)
        try: exec(co,{'__name__':'m'})
        finally: sys.settrace(None)
    st=[]
    for i,(e,l,v,o,f,a,bl) in enumerate(ev[:-1]):
        n=ev[i+1]
        if e=='line': 
            s=dict(l=l,v=n[2],o=n[3])
            if n[0]=='return' and n[4]!='<module>': s['n']='La función devuelve '+n[5]
            elif n[4]!=f: s['n']='Entra a la función '+n[4]
        else: s=dict(l=bl,v=n[2],o=n[3],n='De vuelta en el programa, con '+a)
        st.append(s)
    return st
def nd(code):
    pre='const __l=console.log;console.log=(...a)=>__l(a.map(x=>typeof x==="string"?x:JSON.stringify(x)??String(x)).join(" "));'
    r=subprocess.run(['node','-e',pre+code],capture_output=True,text=True);assert not r.returncode,(code,r.stderr);return r.stdout
L=[]
for m,s in (('m1',c.L),('m2',c2.M2),('m3',c2.M3),('m4',c3.M4),('m5',c3.M5),('m6',c2.M6),('m7',c4.M7),('m10',c4.M10)): L+=[dict(copy.deepcopy(l),ln=m) for l in s]
for l in L:
    for p in l['pasos']:
        if p['k']=='txt': p['out']=ex(p['code']) if p['code'] else ''
        if p['k']=='js': p['out']=nd(p['code'])
        if p['k']=='rjs':
            p['out']=nd(p['sol'])
            for v in p['vary']: assert v[0] in p['sol'] and v[0] in p['start'],v; v.append(nd(p['sol'].replace(v[0],v[1],1)))
            for q,_ in p['must']: assert re.search(q,p['sol']),q
        if p['k']=='sql': p['x']=sql(p['code'],c2.DB_A)
        if p['k']=='rsql': p['x']=[sql(p['sol'],d) for d in (c2.DB_A,c2.DB_B)]
        if p['k']=='ver': p['trace']=trace(p['code']); p['out']=ex(p['code'])
        if p['k']=='reto':
            p['out']=ex(p['sol'])
            for v in p['vary']:
                assert v[0] in p['sol'] and v[0] in p['start'],(l['id'],v); v.append(ex(p['sol'].replace(v[0],v[1],1)))
            for r,_ in p['must']: assert re.search(r,p['sol']),r
KA=copy.deepcopy(c2.KATAS+c4.K4)
for k in KA:
    ns={};exec(k['py'],ns);py=[];js=[]
    for t in k.pop('tests'):
        g=lambda x:isinstance(x,dict)
        real=[[(i*x['$r'][1])%x['$r'][2] for i in range(x['$r'][0])] if g(x) else x for x in t]
        e=ns[k['id']](*real)
        a=[('[(_i * %d) %% %d for _i in range(%d)]'%(x['$r'][1],x['$r'][2],x['$r'][0]),'Array.from({length: %d}, (_, i) => (i * %d) %% %d)'%tuple(x['$r'])) if g(x) else (repr(x),json.dumps(x,ensure_ascii=False)) for x in t]
        py.append([', '.join(x[0] for x in a),repr(e)]);js.append([', '.join(x[1] for x in a),json.dumps(e,ensure_ascii=False)])
    k['pyt']=py;k['jst']=js
SK=[dict(k,x=[sql(k['sol'],d) for d in (c2.DB_A,c2.DB_B)]) for k in c2.SQLK]
RAD=[['Kubernetes se volvió el estándar: 82% de quienes usan contenedores ya lo corre en producción, contra 66% en 2023.','CNCF, encuesta anual, enero de 2026','https://www.cncf.io/announcements/2026/01/20/kubernetes-established-as-the-de-facto-operating-system-for-ai-as-production-use-hits-82-in-2025-cncf-annual-cloud-native-survey/'],
['Dos de cada tres desarrolladores encuestados usan asistentes o agentes de IA para programar en su trabajo. Verificar código ya es parte del oficio.','Stack Overflow, encuesta 2026, resumen de DEVOPSdigest','https://devopsdigest.com/developers-positive-about-ai-trust-remains-conditional'],
['La certificación profesional de arquitecto de AWS cambió en noviembre de 2026 a la versión SAP-C03. Si estudias con material anterior, revisa la guía vigente.','AWS, septiembre de 2026','https://aws.amazon.com/blogs/training-and-certification/september-2026-new-offerings/']]
RAD+=c4.RADAR4
D=json.dumps(dict(lec=L,ex=c.EX,extra={**c2.EXTRA,**c3.EXTRA3,**c4.EXTRA4},dg=c.DG,mods=c2.MODS,lines=c2.LINES,pro=c2.PRO,radar=RAD,katas=KA,sqlk=SK,db=[c2.DB_A,c2.DB_B]),ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
d='node_modules/skulpt/dist/'
sk=open(d+'skulpt.min.js').read(); assert sk.count('Sk.global.eval(e)')==1
sk=sk.replace('Sk.global.eval(e)','__skEval(e)')
s=open(d+'skulpt-stdlib.js').read(); f=json.loads(s[s.index('{'):s.rindex('}')+1])['files']
keep=re.compile(r'src/(builtin/|lib/(math|random|time|datetime|collections|itertools|re|operator|functools|copy|string|json|types|_strptime|calendar|keyword)(\.|/))')
f={k:v for k,v in f.items() if keep.match(k)}
print(len(f),[k for k in f])
ev='''/* Skulpt 1.2 (skulpt.org), licencia MIT/PSF: intérprete de Python en el navegador */
function __skEval(c){try{return(0,eval)(c)}catch(e){if(!(e instanceof EvalError))throw e;var i=c.trimEnd().lastIndexOf("\\n"),s=document.createElement("script");s.textContent=c.slice(0,i)+"\\nwindow.__skr="+c.slice(i+1);document.head.append(s);s.remove();return window.__skr}}
'''
js=ev+sk+'\nSk.builtinFiles='+json.dumps(dict(files=f),ensure_ascii=False)+';'
js=js.replace('</script','<\\/script').replace('<!--','<\\!--')
FT=''.join(f"@font-face{{font-family:'{n}';font-weight:{w};font-display:swap;src:url(data:font/woff2;base64,{base64.b64encode(open(f'node_modules/@fontsource/{p}/files/{p}-latin-{w}-normal.woff2','rb').read()).decode()}) format('woff2')}}\n" for n,p,ws in (('Overpass','overpass',(400,600,800)),('Overpass Mono','overpass-mono',(400,600))) for w in ws)
h=open('tpl.html').read().replace('/*FONTS*/',FT).replace('/*SKULPT*/',js).replace('/*DATA*/',D).replace('/*SQLJS*/',open('node_modules/sql.js/dist/sql-asm.js').read())
import os;os.makedirs('dist',exist_ok=True)
open('dist/transbordo.html','w').write(h);print(len(h)//1024,'KB')

HEAD="""<meta name="description" content="Aprende programación, bases de datos, web y nube desde tu celular">
<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="icon-180.png">
<link rel="icon" type="image/png" href="icon-192.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Transbordo">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="theme-color" content="#d1206a">"""
INST="""${navigator.standalone||matchMedia('(display-mode:standalone)').matches?'':`<div class="w"><p class="mi" style="margin-top:20px"><b>Instálala en tu iPhone</b><br>En Safari toca Compartir y luego «Agregar a inicio». Después ábrela siempre desde el ícono: ahí se guarda tu avance y funciona sin internet.</p></div>`}"""
SW="""<script>if('serviceWorker'in navigator)addEventListener('load',()=>navigator.serviceWorker.register('sw.js'));navigator.storage?.persist?.();</script>\n</body>"""
p=h.replace('<!--PWA-->',HEAD).replace('<!--INST-->',INST).replace('width=device-width,initial-scale=1"','width=device-width,initial-scale=1,viewport-fit=cover"')
i=p.rindex('</body>');p=p[:i]+SW+p[i+7:]
open('pwa/index.html','w').write(p)
open('dist/transbordo.html','w').write(h.replace('<!--PWA-->','').replace('<!--INST-->',''))
open('pwa/.nojekyll','w').close()
json.dump(dict(name='Transbordo: aprende a programar',short_name='Transbordo',description='Programación, bases de datos, web y nube, con retos y repaso',lang='es',start_url='./',scope='./',id='./',display='standalone',orientation='portrait',background_color='#d1206a',theme_color='#d1206a',icons=[dict(src='icon-192.png',sizes='192x192',type='image/png'),dict(src='icon-512.png',sizes='512x512',type='image/png'),dict(src='icon-512.png',sizes='512x512',type='image/png',purpose='maskable')]),open('pwa/manifest.webmanifest','w'),ensure_ascii=False,indent=2)
open('pwa/README.md','w').write("""# Transbordo

Curso interactivo en español para aprender programación, bases de datos, web, Git, nube, contenedores e IA desde el celular. Incluye diagnóstico, simuladores, retos por nivel, repaso espaciado y exámenes.

## Instalar en iPhone

Abre la página en Safari, toca Compartir y luego Agregar a inicio. Funciona sin conexión.

## Avance

Se guarda solo en el dispositivo. En Progreso puedes copiar un respaldo y restaurarlo en otra copia.

## Bibliotecas incluidas

[Skulpt](https://skulpt.org) (Python en el navegador), [sql.js](https://sql.js.org) (SQLite) y la tipografía Overpass.
""")
open('pwa/sw.js','w').write("""// Transbordo: funciona sin conexión. Cambia VERSION en cada entrega.
const VERSION = "transbordo-v4";
const CORE = ["./", "manifest.webmanifest", "icon-180.png", "icon-192.png", "icon-512.png"];

self.addEventListener("install", e => {
  e.waitUntil(caches.open(VERSION).then(c => c.addAll(CORE)).then(() => self.skipWaiting()));
});

// Solo borra cachés propias: otras apps comparten este dominio.
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys()
    .then(ks => Promise.all(ks.filter(k => k.startsWith("transbordo-") && k !== VERSION).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});

// Red primero para recibir mejoras; copia guardada si no hay señal o tarda más de 3 segundos.
self.addEventListener("fetch", e => {
  const r = e.request;
  if (r.method !== "GET" || new URL(r.url).origin !== location.origin) return;
  const key = r.mode === "navigate" ? "./" : r;
  const net = fetch(r.url, { cache: "no-cache" }).then(res => {
    if (res.ok) { const copy = res.clone(); e.waitUntil(caches.open(VERSION).then(c => c.put(key, copy))); }
    return res;
  });
  const saved = () => caches.match(key);
  const late = new Promise(ok => setTimeout(() => saved().then(m => m && ok(m)), 3000));
  e.respondWith(Promise.race([net.catch(async () => (await saved()) || Response.error()), late]));
});
""")
