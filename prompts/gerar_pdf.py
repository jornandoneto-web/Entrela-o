"""Gera o PDF do repositório de prompts: capa, como o projeto foi conduzido (README), matriz e cada prompt.
Uso (na raiz do projeto):  python3 prompts/gerar_pdf.py
Precisa do Google Chrome instalado. Saída: prompts/Repositorio_de_prompts_Entrelaco.pdf"""
import glob, html, os, re, subprocess, tempfile

PASTA = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(PASTA, 'Repositorio_de_prompts_Entrelaco.pdf')
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'


def inline(t):
    t = html.escape(t.replace('\\*', '*'), quote=False)
    t = re.sub(r'`([^`]+)`', r'<code>\1</code>', t)
    t = re.sub(r'\*\*([^*]+)\*\*', r'<b>\1</b>', t)

    def link(m):
        txt, url = m.group(1), m.group(2)
        mm = re.match(r'(P\d\d)-.*\.md$', url)
        if mm:
            return f'<a href="#{mm.group(1)}">{txt}</a>'
        if url == 'RASTREABILIDADE.md':
            return f'<a href="#matriz">{txt}</a>'
        return f'<a href="{url}">{txt}</a>'
    return re.sub(r'\[([^\]]+)\]\(([^)]+)\)', link, t)


def md(texto, ancora=None):
    out, linhas, i = [], texto.split('\n'), 0
    while i < len(linhas):
        l = linhas[i]
        if l.startswith('```'):
            j, bloco = i + 1, []
            while j < len(linhas) and not linhas[j].startswith('```'):
                bloco.append(linhas[j]); j += 1
            out.append(f'<pre>{html.escape(chr(10).join(bloco))}</pre>'); i = j + 1; continue
        m = re.match(r'(#{1,3}) (.*)', l)
        if m:
            n = len(m.group(1)); a = f' id="{ancora}"' if n == 1 and ancora else ''
            out.append(f'<h{n}{a}>{inline(m.group(2))}</h{n}>'); i += 1; continue
        if l.startswith('|'):
            rows = []
            while i < len(linhas) and linhas[i].startswith('|'):
                cells = [c.strip() for c in linhas[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r'-+', c) for c in cells):
                    rows.append(cells)
                i += 1
            out.append('<table><thead><tr>' + ''.join(f'<th>{inline(c)}</th>' for c in rows[0]) + '</tr></thead><tbody>' +
                       ''.join('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>' for r in rows[1:]) + '</tbody></table>')
            continue
        if re.match(r'\s*(- |\d+\. )', l):
            itens = []
            while i < len(linhas) and re.match(r'\s*(- |\d+\. )', linhas[i]):
                ind = len(linhas[i]) - len(linhas[i].lstrip())
                itens.append((ind, re.sub(r'^\s*(- |\d+\. )', '', linhas[i]))); i += 1
            tag = 'ol' if re.match(r'\s*\d+\.', l) else 'ul'
            out.append(f'<{tag}>' + ''.join(f'<li class="n{min(ind // 2, 2)}">{inline(t)}</li>' for ind, t in itens) + f'</{tag}>')
            continue
        if l.strip():
            par = [l]; i += 1
            while i < len(linhas) and linhas[i].strip() and not re.match(r'(#|\||```|\s*- |\s*\d+\. )', linhas[i]):
                par.append(linhas[i]); i += 1
            out.append(f'<p>{inline(" ".join(par))}</p>'); continue
        i += 1
    return '\n'.join(out)


arquivos = sorted(glob.glob(os.path.join(PASTA, 'P[0-9][0-9]-*.md')))
ler = lambda n: open(os.path.join(PASTA, n), encoding='utf-8').read()
logo = os.path.join(os.path.dirname(PASTA), 'assets', 'logo-entrelaco.png')
corpo = [f'<section class="capa"><img class="logo" src="file://{logo}" alt=""><p class="sobre">Projeto final · Rede estadual de Sergipe</p><h1 class="titulo">Repositório de prompts</h1>'
         f'<p class="sub">Entrelaço, portal escolar da rede pública. Como a equipe conduziu o desenvolvimento com a IA como assistente: as {len(arquivos)} instruções dadas, com a versão, o commit e os arquivos que cada uma mudou.</p>'
         f'<p class="meta">github.com/jornandoneto-web/Entrela-o · portal-entrelaco.vercel.app</p></section>',
         '<section class="sec">' + md(ler('README.md').replace('# Repositório de prompts', '# Como o projeto foi conduzido', 1)) + '</section>',
         '<section class="sec">' + md(ler('RASTREABILIDADE.md'), 'matriz') + '</section>']
corpo += [f'<section class="sec prompt">' + md(open(f, encoding='utf-8').read(), os.path.basename(f)[:3]) + '</section>' for f in arquivos]

css = """
@page { size: A4; margin: 18mm 16mm 20mm; @bottom-right { content: "Página " counter(page); font: 9pt 'Inter', Arial, sans-serif; color: #6B6680; } @bottom-left { content: "Entrelaço · Repositório de prompts"; font: 9pt 'Inter', Arial, sans-serif; color: #6B6680; } }
@page :first { @bottom-right { content: none; } @bottom-left { content: none; } }
body { font: 10pt/1.5 'Inter', Arial, sans-serif; color: #1E1B2E; margin: 0; }
h1, h2, h3 { font-family: 'DM Sans', Arial, sans-serif; color: #1E1B2E; line-height: 1.2; break-after: avoid; }
h1 { font-size: 20pt; color: #5B21B6; margin: 0 0 10pt; }
h2 { font-size: 13pt; margin: 16pt 0 6pt; padding-bottom: 3pt; border-bottom: 1px solid #DDD3FB; }
h3 { font-size: 11pt; margin: 12pt 0 4pt; }
p { margin: 0 0 7pt; } a { color: #5B21B6; text-decoration: none; }
code { font: 8.5pt 'JetBrains Mono', Menlo, monospace; background: #F1ECFB; padding: 0 2pt; border-radius: 2pt; }
pre { font: 8.5pt/1.45 'JetBrains Mono', Menlo, monospace; white-space: pre-wrap; overflow-wrap: anywhere; background: #F7F5FB; border-left: 3px solid #7C3AED; padding: 8pt 10pt; margin: 0 0 10pt; border-radius: 0 4pt 4pt 0; }
table { width: 100%; border-collapse: collapse; margin: 4pt 0 12pt; font-size: 8.8pt; }
th { text-align: left; background: #F1ECFB; font-weight: 600; white-space: nowrap; }
th, td { border-bottom: 1px solid #E7E2F2; padding: 4pt 6pt; vertical-align: top; overflow-wrap: anywhere; }
#matriz ~ table { font-size: 8.3pt; } #matriz ~ table td:not(:nth-child(3)) { white-space: nowrap; overflow-wrap: normal; }
tr { break-inside: avoid; }
ul, ol { margin: 0 0 8pt; padding-left: 16pt; } li { margin: 0 0 2pt; } li.n1 { margin-left: 14pt; } li.n2 { margin-left: 28pt; }
.sec { break-before: page; }
.capa { height: 250mm; display: flex; flex-direction: column; justify-content: center; }
.capa .logo { width: 30mm; height: 30mm; border-radius: 6mm; margin-bottom: 10mm; }
.capa .sobre { color: #5B21B6; font-weight: 600; font-size: 11pt; }
.capa .titulo { font-size: 40pt; color: #1E1B2E; margin: 8pt 0 14pt; }
.capa .sub { font-size: 14pt; color: #4A4560; max-width: 150mm; line-height: 1.4; }
.capa .meta { margin-top: 30pt; font-size: 10pt; color: #6B6680; }
"""
doc = ('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Entrelaço — Repositório de prompts</title>'
       '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@500;700&family=Inter:wght@400;600&family=JetBrains+Mono:wght@400&display=swap">'
       f'<style>{css}</style></head><body>{"".join(corpo)}</body></html>')
with tempfile.TemporaryDirectory() as tmp:
    pagina = os.path.join(tmp, 'repo.html')
    open(pagina, 'w', encoding='utf-8').write(doc)
    subprocess.run([CHROME, '--headless', '--disable-gpu', '--allow-file-access-from-files', f'--user-data-dir={tmp}/perfil', '--no-pdf-header-footer',
                    '--virtual-time-budget=10000', f'--print-to-pdf={SAIDA}', f'file://{pagina}'], check=True, capture_output=True)
print('PDF gerado:', SAIDA, f'({len(arquivos)} prompts)')
