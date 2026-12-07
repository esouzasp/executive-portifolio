"""Build the downloadable portfolio PDFs (one per language) from the site in print mode.

Usage: python3 tools/build_pdf.py   (needs Playwright + Chrome; serves the repo on a local port)
Output: pdf/Everton-Teixeira-de-Souza-Portfolio-{EN,PT,ES}.pdf
"""
import functools, http.server, os, threading
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "pdf")
FOOT = {"en": "Page", "pt": "Página", "es": "Página"}

def main():
    os.makedirs(OUT, exist_ok=True)
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    handler = functools.partial(Quiet, directory=ROOT)
    httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    port = httpd.server_address[1]
    exe = "/usr/bin/google-chrome" if os.path.exists("/usr/bin/google-chrome") else None
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=exe) if exe else p.chromium.launch()
        pg = b.new_page(viewport={"width": 1100, "height": 1400})
        for lang in ("en", "pt", "es"):
            pg.goto(f"http://127.0.0.1:{port}/?print=1&lang={lang}", wait_until="networkidle")
            pg.evaluate("document.fonts.ready")
            pg.wait_for_timeout(400)
            path = os.path.join(OUT, f"Everton-Teixeira-de-Souza-Portfolio-{lang.upper()}.pdf")
            pg.pdf(path=path, format="A4", print_background=True, scale=0.8,
                   margin={"top": "10mm", "bottom": "14mm", "left": "8mm", "right": "8mm"},
                   display_header_footer=True, header_template="<span></span>",
                   footer_template=f'<div style="width:100%;font:8px Arial;color:#8a8f98;text-align:center">Everton Teixeira de Souza · {FOOT[lang]} <span class="pageNumber"></span>/<span class="totalPages"></span></div>')
            print(path, os.path.getsize(path) // 1024, "KB")
        b.close()
    httpd.shutdown()

if __name__ == "__main__":
    main()
