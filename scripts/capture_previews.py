"""Record public project previews for the GitHub profile and a web portfolio.

Requires Python Playwright, its Chromium browser and FFmpeg on PATH.
Run: python scripts/capture_previews.py
"""
from pathlib import Path
import argparse
import subprocess
import tempfile
import time

from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeoutError

SITES = [
    ("concursopro", "https://concursopro.fincontrolx.com.br/"),
    ("zakanfit", "https://zakanfit.fincontrolx.com.br/"),
    ("cyber-security", "https://cyber-security.fincontrolx.com.br/"),
    ("estagiopro", "https://estagiopro.fincontrolx.com.br/"),
    ("prof-matematica", "https://prof-matematica.fincontrolx.com.br/"),
    ("teacherleticia", "https://teacherleticia.fincontrolx.com.br/"),
    ("fincontrolx", "https://fincontrolx.com.br/"),
]
ROOT = Path(__file__).resolve().parents[1]


def encode(source: Path, target: Path, *options: str) -> None:
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(source),
                    *options, str(target)], check=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "public" / "previews")
    parser.add_argument("--site", choices=[slug for slug, _ in SITES], help="Captura somente o projeto selecionado")
    parser.add_argument("--mobile", type=Path, help="Captura extra do ConcursoPro em 390 x 844")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    failures = []
    with tempfile.TemporaryDirectory(prefix="profile-previews-") as temp, sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        for slug, url in SITES:
            if args.site and slug != args.site:
                continue
            size = {"width": 1280, "height": 1000 if slug == "concursopro" else 800}
            context = browser.new_context(viewport=size, locale="pt-BR",
                                          record_video_dir=temp,
                                          record_video_size=size)
            try:
                page = context.new_page()
                video = page.video
                started = time.monotonic()
                page.goto(url, wait_until="domcontentloaded", timeout=45000)
                # Avoid a long blank browser screen while retaining the page entrance.
                skip = max(0.0, time.monotonic() - started - 0.5)
                try:
                    page.wait_for_load_state("networkidle", timeout=5000)
                except PlaywrightTimeoutError:
                    pass
                if slug == "concursopro":
                    page.locator("#resultados article").first.wait_for(state="visible", timeout=18000)
                    page.get_by_role("button", name="Apenas essenciais").click(timeout=8000)
                    page.evaluate("document.fonts.ready")
                    page.keyboard.press("Home")
                    page.wait_for_timeout(800)
                    skip = time.monotonic() - started
                    page.screenshot(path=args.output / f"{slug}.jpg", quality=91, type="jpeg")
                page.wait_for_timeout(1800)
                page.evaluate("""async () => {
                    const max = Math.max(0, document.documentElement.scrollHeight - innerHeight);
                    const distance = Math.min(max, innerHeight * 1.4);
                    await new Promise(resolve => {
                        const start = performance.now(), duration = 3500;
                        function tick(now) {
                            const t = Math.min((now - start) / duration, 1);
                            window.scrollTo(0, distance * (0.5 - 0.5 * Math.cos(Math.PI * t)));
                            if (t < 1) requestAnimationFrame(tick); else resolve();
                        }
                        requestAnimationFrame(tick);
                    });
                }""")
                page.wait_for_timeout(600)
                context.close()
                source = Path(video.path())
                encode(source, args.output / f"{slug}.mp4", "-ss", str(skip), "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "25", "-an", "-movflags", "+faststart")
                if slug != "concursopro":
                    encode(source, args.output / f"{slug}.webp", "-ss", str(skip), "-vf", "fps=12,scale=640:-2:flags=lanczos", "-c:v", "libwebp_anim", "-quality", "65", "-loop", "0", "-an")
                    encode(source, args.output / f"{slug}.jpg", "-ss", str(skip + 1), "-vf", "scale=640:-2:flags=lanczos", "-frames:v", "1", "-q:v", "3")
                if slug == "concursopro" and args.mobile:
                    mobile = browser.new_page(viewport={"width": 390, "height": 844},
                                              locale="pt-BR", device_scale_factor=2, reduced_motion="reduce")
                    mobile.goto(url, wait_until="domcontentloaded")
                    mobile.locator("#resultados article").first.wait_for(state="visible")
                    mobile.get_by_role("button", name="Apenas essenciais").click()
                    mobile.evaluate("document.fonts.ready")
                    mobile.evaluate("window.scrollTo({top: 0, behavior: 'instant'})")
                    mobile.wait_for_function("window.scrollY === 0")
                    mobile.wait_for_timeout(500)
                    mobile.screenshot(path=args.mobile, type="png")
                    mobile.close()
                print(f"OK {slug}", flush=True)
            except Exception as exc:
                failures.append(slug)
                print(f"FAILED {slug}: {exc}", flush=True)
                context.close()
        browser.close()
    if failures:
        raise SystemExit("Previews failed: " + ", ".join(failures))


if __name__ == "__main__":
    main()
