"""Собирает PDF-инструкции для франчайзи из INSTALL.md (укр.) и INSTALL.ru.md (рус.) в dist/."""
import pathlib, subprocess, markdown

ROOT = pathlib.Path(__file__).resolve().parent.parent
BRAND = (ROOT / "designer/brand").as_uri()
LOGO = (ROOT / "designer/assets/logos/mbc-horizontal-color.png").as_uri()
CSS = """
@page { size: A4; margin: 16mm 17mm 18mm; }
body { font-family: Montserrat, "Noto Color Emoji", Arial, sans-serif; font-weight: 500; font-size: 12pt; line-height: 1.6; color: #111; }
.logo { height: 34px; margin-bottom: 8mm; }
h1 { font-weight: 900; font-size: 24pt; line-height: 1.2; margin: 0 0 4mm; }
.lead { font-size: 12.5pt; color: #444; }
h2 { font-weight: 800; font-size: 16pt; margin: 9mm 0 3mm; padding-bottom: 2mm; border-bottom: 3px solid #F80026; }
h2, h2 + p { break-after: avoid; }
strong, b { font-weight: 800; }
ul, ol { padding-left: 22px; } li { margin: 2mm 0; }
.warn, .tip, .help, .sample { border-radius: 10px; padding: 4mm 5mm; margin: 4mm 0; break-inside: avoid; }
.warn { background: #fff1f3; border-left: 5px solid #F80026; }
.tip { background: #f4f6f8; border-left: 5px solid #9aa4ae; }
.help { background: #111; color: #fff; font-size: 13pt; margin-top: 8mm; }
.sample { background: #fffbe6; border: 2px dashed #e0b400; font-weight: 600; }
.shot { display: block; width: 62mm; margin: 4mm auto; border-radius: 12px; box-shadow: 0 2px 10px rgba(0,0,0,.25); }
"""
FILES = {"INSTALL.md": "mbc-franchise-yak-vstanovyty.pdf", "INSTALL.ru.md": "mbc-franchise-kak-ustanovit.pdf"}

out = ROOT / "dist"; out.mkdir(exist_ok=True)
JS = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const [h,o] of JSON.parse(process.argv[1])){await p.goto(h,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:o,format:'A4',printBackground:true});console.log(o)}await b.close()})()"""
jobs = []
for src, dst in FILES.items():
    body = markdown.markdown((ROOT / src).read_text(encoding="utf-8"), extensions=["md_in_html"])
    html = f'<html><head><meta charset="utf-8"><link rel="stylesheet" href="{BRAND}/fonts.css"><base href="{ROOT.as_uri()}/"><style>{CSS}</style></head><body><img class="logo" src="{LOGO}">{body}</body></html>'
    tmp = out / (dst + ".html"); tmp.write_text(html, encoding="utf-8")
    jobs.append([tmp.as_uri(), str(out / dst)])
import json, os
npm_root = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
subprocess.run(["node", "-e", JS, json.dumps(jobs)], check=True, env={**os.environ, "NODE_PATH": npm_root})
for h, _ in jobs: pathlib.Path(h[7:]).unlink()
