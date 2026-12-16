"""Собирает PDF-инструкции для франчайзи из INSTALL.md (укр.) и INSTALL.ru.md (рус.) в dist/."""
import pathlib, subprocess, markdown

ROOT = pathlib.Path(__file__).resolve().parent.parent
BRAND = (ROOT / "designer/brand").as_uri()
LOGO = (ROOT / "designer/assets/logos/mbc-horizontal-color.png").as_uri()
CSS = """
@page { size: A4; margin: 18mm 18mm 20mm; }
body { font-family: Montserrat, Arial, sans-serif; font-weight: 500; font-size: 10.5pt; line-height: 1.55; color: #111; }
.logo { height: 34px; margin-bottom: 10mm; }
h1 { font-weight: 900; font-size: 22pt; line-height: 1.15; margin: 0 0 6mm; }
h2 { font-weight: 800; font-size: 13pt; margin: 8mm 0 3mm; padding-left: 10px; border-left: 4px solid #F80026; }
h2, h2 + p { break-after: avoid; } p.example { break-inside: avoid; }
strong { font-weight: 700; }
code { font-family: Montserrat, Arial, sans-serif; font-weight: 700; background: #f3f3f3; padding: 1px 5px; border-radius: 4px; }
ul, ol { padding-left: 18px; } li { margin: 1.5mm 0; }
p.example { background: #fff1f3; border-radius: 8px; padding: 4mm 5mm; }
"""
FILES = {"INSTALL.md": "mbc-franchise-instrukciya-ua.pdf", "INSTALL.ru.md": "mbc-franchise-instrukciya-ru.pdf"}

out = ROOT / "dist"; out.mkdir(exist_ok=True)
JS = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const [h,o] of JSON.parse(process.argv[1])){await p.goto(h,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:o,format:'A4',printBackground:true});console.log(o)}await b.close()})()"""
jobs = []
for src, dst in FILES.items():
    body = markdown.markdown((ROOT / src).read_text(encoding="utf-8"))
    body = body.replace("<p>Анонс:", '<p class="example">Анонс:')
    html = f'<html><head><meta charset="utf-8"><base href="{BRAND}/"><link rel="stylesheet" href="fonts.css"><style>{CSS}</style></head><body><img class="logo" src="{LOGO}">{body}</body></html>'
    tmp = out / (dst + ".html"); tmp.write_text(html, encoding="utf-8")
    jobs.append([tmp.as_uri(), str(out / dst)])
import json, os
npm_root = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
subprocess.run(["node", "-e", JS, json.dumps(jobs)], check=True, env={**os.environ, "NODE_PATH": npm_root})
for h, _ in jobs: pathlib.Path(h[7:]).unlink()
