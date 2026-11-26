import base64
import html
import re
from pathlib import Path

import markdown
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[2]
qa = root / 'qa'

CSS = r'''
@page { size: letter; margin: 18mm 17mm 19mm 17mm; }
* { box-sizing: border-box; }
body { font-family: Arial, sans-serif; color: #172b27; font-size: 10.5pt; line-height: 1.42; }
h1 { font-size: 22pt; color: #164735; margin: 0 0 16pt; line-height: 1.2; }
h2 { font-size: 15pt; color: #164735; border-bottom: 1px solid #b5c9c0; padding-bottom: 3pt; margin: 18pt 0 8pt; break-after: avoid; }
h3 { font-size: 11.5pt; color: #245c46; margin: 14pt 0 5pt; break-after: avoid; }
p { margin: 0 0 8pt; break-inside: avoid; }
ul, ol { padding-left: 18pt; margin: 5pt 0 10pt; }
li { margin: 0 0 3pt; }
table { border-collapse: collapse; width: 100%; table-layout: fixed; margin: 8pt 0 12pt; font-size: 8.4pt; }
th, td { border: 1px solid #b7c5be; padding: 5pt 6pt; vertical-align: top; overflow-wrap: anywhere; }
th { background: #e8f1ec; color: #143c2f; font-weight: 700; }
tr { break-inside: avoid; }
code { font-family: Consolas, monospace; font-size: 8.5pt; overflow-wrap: anywhere; }
pre { white-space: pre-wrap; border: 1px solid #d4ded8; background: #f5f8f5; padding: 8pt; }
a { color: #164735; text-decoration: none; }
hr { border: 0; border-top: 1px solid #c4d3cb; margin: 18pt 0; }
.section-break { break-before: page; }
.cover { height: 230mm; display: flex; flex-direction: column; justify-content: center; text-align: center; break-after: page; }
.cover h1 { font-size: 27pt; margin: 26pt 0; }
.cover .institution { font-size: 14pt; font-weight: bold; color: #164735; }
.cover .people { margin-top: 32pt; font-size: 11pt; line-height: 1.7; }
.evidence { break-before: page; text-align: center; }
.evidence img { max-width: 100%; max-height: 210mm; object-fit: contain; border: 1px solid #d4ded8; }
.caption { font-size: 9pt; color: #4d625a; margin: 5pt 0 12pt; }
'''


def render_md(path):
    source = path.read_text(encoding='utf-8')
    return markdown.markdown(source, extensions=['tables', 'fenced_code', 'toc'])


def image_block(path, label):
    encoded = base64.b64encode(path.read_bytes()).decode('ascii')
    return f'<div class="evidence"><h2>{html.escape(label)}</h2><img src="data:image/png;base64,{encoded}"><p class="caption">{html.escape(path.name)}</p></div>'


def html_doc(title, body):
    return f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>{html.escape(title)}</title><style>{CSS}</style></head><body>{body}</body></html>'

def add_cover(body):
    match = re.match(r'\s*(<h1[^>]*>.*?</h1>)\s*(<p>.*?</p>)', body, flags=re.S)
    if match is None:
        raise ValueError('No se encontró título y metadatos para portada')
    cover = (
        '<div class="cover"><p class="institution">Universidad Técnica Nacional<br>'
        'Ingeniería en Software · ISW-622 Pruebas de Software</p>'
        + match.group(1)
        + '<p>Proyecto de curso · Grupo SC02<br>Profesor: Andrés Joseph Jiménez Leandro</p>'
        + '<p class="people">Jefry Sebastián Hernández González<br>Laura Martínez Pérez<br>'
        '25 de noviembre de 2026</p></div>'
    )
    return cover + body[match.end():]

jobs = [
    ('Plan de pruebas', add_cover(render_md(qa / 'plan_pruebas.md')), qa / 'Plan_de_pruebas_RoomSearch.pdf'),
    ('Informe de pruebas', add_cover(render_md(qa / 'informe_pruebas.md')), qa / 'Informe_de_pruebas_RoomSearch.pdf'),
]
annex = ''.join('<div class="section-break">' + render_md(qa / name) + '</div>' for name in ['casos_prueba.md', 'defectos.md', 'listas_chequeo.md'])
for name, label in [
    ('01_busqueda_movil.png', 'Evidencia: búsqueda móvil'),
    ('02_lista_movil.png', 'Evidencia: lista móvil'),
    ('03_detalle_movil.png', 'Evidencia: detalle tras corrección'),
    ('04_ingreso_desktop.png', 'Evidencia: ingreso tras corrección'),
]:
    annex += image_block(qa / 'evidencia' / name, label)
jobs.append(('Anexos', annex, qa / 'Anexos_RoomSearch.pdf'))

with sync_playwright() as p:
    browser = p.chromium.launch(channel='chrome', headless=True)
    page = browser.new_page()
    for title, body, destination in jobs:
        page.set_content(html_doc(title, body), wait_until='load')
        page.pdf(
            path=str(destination),
            format='Letter',
            print_background=True,
            display_header_footer=True,
            header_template='<div></div>',
            footer_template='<div style="width:100%;text-align:center;font:8px Arial;color:#5b6b61">Página <span class="pageNumber"></span> de <span class="totalPages"></span></div>',
            margin={'top': '18mm', 'bottom': '19mm', 'left': '17mm', 'right': '17mm'},
        )
        print(destination.name, destination.stat().st_size)
    browser.close()

