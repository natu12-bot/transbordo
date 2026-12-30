import asyncio
from playwright.async_api import async_playwright
S='''<body style="margin:0"><svg width="512" height="512" viewBox="0 0 512 512"><rect width="512" height="512" fill="#d1206a"/><g fill="none" stroke-width="46" stroke-linecap="round" stroke-linejoin="round"><path d="M130 134V256H382V378" stroke="#fff"/></g><circle cx="130" cy="134" r="50" fill="#fff"/><circle cx="130" cy="134" r="22" fill="#d1206a"/><circle cx="382" cy="378" r="50" fill="#ffc61a"/><circle cx="382" cy="378" r="22" fill="#1c1726"/></svg>'''
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for s in(180,192,512):
      g=await b.new_page(viewport=dict(width=s,height=s));await g.set_content(S.replace('width="512" height="512" v',f'width="{s}" height="{s}" v').replace('<svg','<svg style="display:block"'));await g.screenshot(path=f'pwa/icon-{s}.png')
    await b.close()
import os;os.makedirs('pwa',exist_ok=True);asyncio.run(m())
