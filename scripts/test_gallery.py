"""Validate the built static site in a temporary server, without posting to other sites."""
import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
from threading import Thread
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[1]
PROJECTS = json.loads((ROOT / "portfolio/projects.json").read_text(encoding="utf-8"))


class Handler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def run(browser, path):
    errors = []
    page = browser.new_page(viewport={"width": 1360, "height": 900}, reduced_motion="reduce")
    page.set_default_timeout(12000)
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("response", lambda r: errors.append(str(r.status) + r.url) if r.status >= 400 else None)
    page.goto(BASE)
    page.evaluate("document.fonts.ready")
    button = lambda name: page.get_by_role("button", name=name, exact=True)
    def snapshot(name):
        if path:
            page.screenshot(path=path / (name + ".png"), full_page=True)
    def fits():
        assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth"), page.url
    snapshot("Portfolio-desktop")
    expect(page.locator(".index a")).to_have_count(7)
    for width in [1360,390,320,768]:
        page.set_viewport_size({"width":width, "height":850})
        for i, project in enumerate(PROJECTS):
            page.locator(".index a").nth(i).click()
            expect(page.locator("h1")).to_have_text(project["name"])
            expect(page.get_by_role("link",name="Abrir site")).to_have_attribute("href",project["url"])
            fits()
            if width == 390 and i == 0:
                snapshot("Portfolio-mobile")
            if width == 1360:
                button("Ver prévia").click()
                page.wait_for_function("document.querySelector('video').currentTime > 0.04")
                button("Pausar vídeo").click()
    print("OK · catálogo, 7 vídeos e 4 larguras",flush=True)
    page.set_viewport_size({"width":1280, "height":840})
    page.get_by_text("Bastidores", exact=True).click()
    page.locator(".graph img").evaluate("img=>img.decode()")
    page.locator("video").evaluate("v=>v.play()")
    snapshot("Bastidores")
    page.get_by_text("Estúdio",exact=True).click()
    page.locator("video").evaluate("v=>v.play()")
    button("Aurora").click()
    button("Iniciar aurora").click()
    button("Paleta dourada").click()
    page.wait_for_timeout(700)
    snapshot("Aurora")
    assert page.locator(".simulation canvas").evaluate("c=>new Set(new Uint32Array(c.getContext('2d').getImageData(0,0,320,180).data.buffer)).size>12")
    button("Encerrar").click()
    button("Sete peças").click()
    button("Iniciar cena 3D").click()
    button("Impulsionar peça").click(timeout=25000)
    page.wait_for_timeout(2100)
    snapshot("Fisica")
    assert page.locator(".simulation canvas").count()==1
    button("Reiniciar").click()
    button("Encerrar").click()
    print("OK · Gource, Git-Sim, gráfico, PixelFX e Rapier",flush=True)
    page.set_viewport_size({"width":390,"height":844})
    fits()
    page.get_by_text("Bastidores",exact=True).click()
    fits()
    page.set_viewport_size({"width":1360,"height":900})
    page.get_by_text("Explorar dados", exact=True).click()
    page.wait_for_timeout(3200)
    snapshot("Dados")
    explorer = page.frame_locator("iframe").first
    expect(explorer.get_by_text("Pasta",exact=True).first).to_be_visible()
    expect(explorer.get_by_text("Alterações",exact=True).first).to_be_visible()
    assert not errors, errors
    print("OK · PyGWalker")
    page.close()


if __name__ == "__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("--screens", type=Path)
    args=cli.parse_args()
    if args.screens:
        args.screens.mkdir(parents=True,exist_ok=True)
    handler=partial(Handler,directory=str(ROOT/"portfolio/dist"))
    with ThreadingHTTPServer(("127.0.0.1",0),handler) as server, sync_playwright() as pw:
        BASE="http://127.0.0.1:"+str(server.server_port)+"/"
        Thread(target=server.serve_forever,daemon=True).start()
        browser=pw.chromium.launch(args=["--enable-unsafe-swiftshader"])
        try:
            run(browser,args.screens)
        finally:
            browser.close()
            server.shutdown()
