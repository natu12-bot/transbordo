import asyncio,re,json,sys
from playwright.async_api import async_playwright
import content as c, content2 as c2, content3 as c3, content4 as c4
EXT={**c2.EXTRA,**c3.EXTRA3,**c4.EXTRA4}
ALL=[('m1',c.L),('m2',c2.M2),('m3',c2.M3),('m4',c3.M4),('m5',c3.M5),('m6',c2.M6),('m7',c4.M7),('m10',c4.M10)]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    x=await b.new_context(viewport=dict(width=375,height=740),device_scale_factor=2,has_touch=True,is_mobile=True)
    g=await x.new_page();errs=[];g.on('pageerror',lambda e:errs.append(str(e)));g.on('console',lambda m:errs.append(m.text) if m.type=='error' and 'ERR_' not in m.text else 0)
    U='file:///home/claude/app/dist/transbordo.html'
    # datos de la version 1
    await g.add_init_script("if(!localStorage['transbordo-v1'])localStorage['transbordo-v1']=JSON.stringify({v:1,done:{'m1-1':20000},pos:{'m1-2':3},srs:{'m1-1:5':{b:1,due:1},'ex:3':{b:2,due:1}},days:[20000],diag:{lv:{fund:1,py:1,sql:0,web:0,nube:0,ia:0},at:1},start:0,exam:null,code:{}})")
    await g.goto(U);print('migracion:',await g.inner_text('.hero'));await g.screenshot(path='t1.png')
    r=await g.evaluate('''async()=>{const{run,runJS,runSQL,cmpS,ktest,C,norm}=__t,B=[];let n=0;
     for(const l of C.lec)for(const p of l.pasos){const t=[];if((p.k=='txt'||p.k=='ver')&&p.code)t.push([p.code,p.out]);if(p.k=='reto'){t.push([p.sol,p.out]);for(const v of p.vary)t.push([p.sol.replace(v[0],v[1]),v[2]])}for(const[c,o]of t){n++;const r=await run(c);if(r.err||norm(r.out)!=norm(o))B.push([l.id,c,r,o])}
      if(p.k=='js'){n++;const r=await runJS(p.code);if(r.err||norm(r.out)!=norm(p.out))B.push([l.id,p.code,r,p.out])}if(p.k=='rjs'){for(const[c,o]of[[p.sol,p.out],...p.vary.map(v=>[p.sol.replace(v[0],v[1]),v[2]])]){n++;const r=await runJS(c);if(r.err||norm(r.out)!=norm(o))B.push([l.id,c,r,o])}}
      if(p.k=='sql'){n++;const r=await runSQL(p.code);if(r.err||(!/EXPLAIN/.test(p.code)&&cmpS(r.x,p.x)))B.push([l.id,p.code,r,p.x])}
      if(p.k=='rsql')for(const i of[0,1]){n++;const r=await runSQL(p.sol,C.db[i]);if(r.err||cmpS(r.x,p.x[i]))B.push([l.id,p.sol,r,p.x[i]])}}
     const tm=[];for(const k of C.katas)for(const lg of['py','js']){n++;const t0=performance.now(),r=await ktest(k,lg,k[lg]);tm.push([k.id+lg,Math.round(performance.now()-t0)]);if(!r.res||r.res.length!=k.pyt.length||r.res.some(x=>!x[0]))B.push([k.id,lg,r])}
     for(const k of C.sqlk)for(const i of[0,1]){n++;const r=await runSQL(k.sol,C.db[i]);if(r.err||cmpS(r.x,k.x[i]))B.push([k.id,r,k.x[i]])}
     return[n,B,tm.sort((a,b)=>b[1]-a[1]).slice(0,6)]}''')
    print('codigos',r[0],'fallas',json.dumps(r[1],ensure_ascii=False)[:3000],'lentos',r[2])
    print('lento n2:',await g.evaluate('''async()=>{const k=__t.C.katas.find(k=>k.id=='dos_suman');const r=await __t.ktest(k,'py','def dos_suman(v, meta):\\n    for i in range(len(v)):\\n        for j in range(i):\\n            if v[i]+v[j]==meta: return True\\n    return False');return[r.err,r.res&&r.res.length]}'''))
    print('js:',await g.evaluate('''async()=>[await __t.runJS('let a = ;'),await __t.runJS('while(true){}'),await __t.runJS('x.y'),await __t.runSQL('SELECT nope FROM clientes')]'''))
    ov=[]
    async def chk(n):
      if await g.evaluate('document.documentElement.scrollWidth>innerWidth'): ov.append(n)
    async def h(v): await g.evaluate(f"location.hash='{v}'");await g.wait_for_timeout(50)
    async def go(): await g.click('#go')
    await g.evaluate("()=>{}")
    shots={('m3-1',0),('m3-3',1),('m3-3',3),('m6-2',0),('m6-3',1),('m6-6',1),('m6-4',3),('m2-6',1),('m3-5',5),('m6-7',4)}
    for m,LS in ALL[1:]:
      for l in LS:
        await h(l['id'])
        for j,s in enumerate(l['pasos']):
          await chk(f"{l['id']}:{j}")
          k=s['k'];pic=(l['id'],j) in shots;fn=f"u_{l['id']}_{j}.png"
          if k in('ver','dia','join'):
            if k=='join': await g.click('[data-j="1"]')
            n=0
            while await g.inner_text('#go')=='Siguiente paso':
              await go();n+=1
              if pic and n==3: await g.screenshot(path=fn)
            await go()
          elif k=='ord':
            for ln in s['code'].split('\n'): await g.locator('[data-v]').filter(has_text=ln.strip()).first.click()
            await go();assert 'Correcto' in await g.inner_text('.res');await go()
          elif k in('reto','rjs'):
            await g.fill('#cd',s['sol']);await go();await g.wait_for_selector('.res b.g');await chk('r');await go()
          elif k=='rsql':
            await g.fill('#cd',s['sol']);await go();await g.wait_for_selector('.res b.g');await chk('rs');
            if pic: await g.screenshot(path=fn)
            await go()
          elif k=='web':
            await go();assert 'Todavía no' in await g.inner_text('.res'),l['id']
            await g.fill('#cd',s['sol']);await go();await g.wait_for_selector('.res b.g');await chk('web')
            if j==3: await g.screenshot(path='v_web.png')
            await go()
          elif k=='api':
            async def req(m_,u,body=None,tok=None):
              await g.click(f'[data-m={m_}]');await g.fill('#ur',u)
              if body: await g.fill('#bd',body)
              if tok: await g.check('#tk')
              await go()
            await req('GET','/sensores');await req('GET','/sensores/2');await req('GET','/sensores/99');await req('POST','/sensores');assert '401' in await g.inner_text('#rs')
            await req('POST','/sensores','{nombre:1}',True);assert '400' in await g.inner_text('#rs');await req('POST','/sensores','{"nombre":"X"}');assert '422' in await g.inner_text('#rs')
            await req('POST','/sensores','{"nombre":"X","temp":4}');await g.screenshot(path='v_api.png');await req('PATCH','/sensores/1','{"temp":70}');await req('DELETE','/sensores/3');await chk('api')
            assert 'completas' in await g.inner_text('#ms');await go()
          elif k=='term':
            CM=dict(shell=['pwd','ls','cat nada','cd logs','cat app.log'],shell2=['grep ERROR app.log','grep ERROR app.log | wc -l','grep ERROR app.log > errores.txt','cat app.log | sort | uniq -c | head -2'],
              git1=['git status','git init','git status','git commit -m "x"','git add .','git commit -m "Primer commit"','echo "print(2)" >> app.py','git diff','git add .','git commit -m "Segundo"','git log'],
              git2=['git switch -c mejora','echo "salto = 2" >> juego.py','git switch main','git add .','git commit -m "Agrega salto"','git switch main','cat juego.py','git merge mejora'],
              git3=['git merge facil','cat config.py','git commit -m "x"','echo "vidas = 4" > config.py','git status','git add .','git commit -m "Acuerda 4 vidas"','git log'])[s['cfg']]
            for x_ in CM: await g.fill('#ci',x_);await g.press('#ci','Enter')
            t_=await g.inner_text('#ms');assert 'completas' in t_,(s['cfg'],t_,await g.inner_text('#sc'))
            print('---',s['cfg']);print(await g.inner_text('#sc'));await chk('term')
            await g.locator('.mi').scroll_into_view_if_needed();await g.screenshot(path=f"v_{s['cfg']}.png",full_page=True);await go()
          elif k=='multi':
            for o in s['o']:
              if o[1]: await g.locator('.op').filter(has_text=o[0]).click()
            await go();assert f"{len(s['o'])} de {len(s['o'])}" in await g.inner_text('#st')
            if pic: await g.screenshot(path=fn)
            await go()
          elif k=='linea':
            await g.locator(f'.op[data-i="{s["bad"]}"]').click();await go();assert 'Correcto' in await g.inner_text('.res')
            if pic: await g.screenshot(path=fn)
            await go()
          elif k=='q':
            await g.locator('.op',has_text=re.compile('^'+re.escape(s['o'][0])+'$')).click();await go();await go()
          elif k=='sim':
            for r_ in await g.locator('input[type=range]').all(): await r_.press('End');await r_.press('ArrowLeft')
            await chk('sim')
            if s['sim'] in('k8s','tf','tok','temp','rag','agente'):
              Z=s['sim']
              if Z=='k8s':
                await g.click('#kb');await g.wait_for_timeout(3500)
              if Z=='tf':
                await g.click('#tp');await g.click('#ta');await g.click('#tr [data-v=sur]');await g.click('#tp')
              if Z=='temp': await g.click('#ge')
              if Z=='rag': await g.click('[data-q="1"]')
              if Z=='agente': await g.check('#mi')
              await chk(Z);await g.evaluate('scrollTo(0,0)');await g.screenshot(path=f'w_{Z}.png',full_page=True)
            if pic: await g.screenshot(path=fn)
            await go()
          else:
            if pic: await g.screenshot(path=fn)
            await go()
        await go();await g.wait_for_timeout(40)
      await h('examen-'+m);await go()
      Q=[q for l in LS for q in l['pasos'] if q['k']=='q']+EXT[m]
      for i in range(10):
        t=await g.inner_text('#st h3');cd=await g.locator('#st pre').all_inner_texts()
        q=[e for e in Q if e['q']==t and (not e['code'] or e['code'].strip()==cd[0].strip())][0]
        await g.locator('.op',has_text=re.compile('^'+re.escape(q['o'][0])+'$')).click();await go()
      print(m,await g.inner_text('#st'));await go()
    await h('dojo');await chk('dojo');await g.screenshot(path='t2.png')
    for i,k in enumerate(c2.KATAS+c4.K4+c2.SQLK):
      await h('k-'+k['id']);await chk(k['id'])
      if k['id']=='limitar':
        await go();await g.wait_for_selector('.res .fb');await g.screenshot(path='t3.png')
      if 'py' in k and i%2: await g.click('[data-l=js]')
      elif 'py' in k: await g.click('[data-l=py]')
      await g.fill('#cd',k['sol'] if 'sol' in k else k['js'] if i%2 else k['py']);await go();await g.wait_for_selector('#ex .fb',timeout=20000);await chk(k['id']+'w')
      if k['id']=='balanceado': await g.screenshot(path='t4.png')
      await go()
    await g.wait_for_timeout(60);print(await g.inner_text('.hero'))
    await h('laboratorio')
    for l_ in('js','sql','py'):
      await g.click(f'[data-l={l_}]');await g.click('#rn');await g.wait_for_function("!document.querySelector('.res').innerText.includes('Ejecutando')");print(l_,repr((await g.inner_text('.res'))[:70]));await chk('lab'+l_)
    await h('ruta');await chk('ruta');await g.screenshot(path='t5.png',full_page=True)
    await h('progreso');await chk('prog');await h('repaso');await chk('rep')
    # CSP
    y=await b.new_context();q=await y.new_page();H=open('dist/transbordo.html').read()
    await q.route('**/csp',lambda r:r.fulfill(body=H,headers={'content-type':'text/html;charset=utf-8','content-security-policy':"script-src 'unsafe-inline' blob:; worker-src blob:"}))
    await q.goto('http://x.test/csp');print('CSP',await q.evaluate('''async()=>[(await __t.run("print(1)")).out,(await __t.runSQL("select 1 a")),(await __t.runJS("console.log(2)"))]'''))
    print('desborde',ov,'errores',errs);await b.close()
asyncio.run(main())
