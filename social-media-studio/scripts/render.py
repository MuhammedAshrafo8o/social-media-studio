"""Render a trusted, self-contained static social post."""
import argparse
from pathlib import Path
from playwright.sync_api import sync_playwright

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("html", type=Path)
parser.add_argument("png", type=Path)
parser.add_argument("width", type=int)
parser.add_argument("height", type=int)
parser.add_argument("--channel")
a = parser.parse_args()
if a.png.suffix.lower() != ".png" or a.png.exists():
    parser.error("Use a new .png path")
with sync_playwright() as p:
    browser = p.chromium.launch(channel=a.channel)
    page = browser.new_page(viewport=dict(width=a.width, height=a.height), java_script_enabled=False)
    page.route("**/*", lambda r: r.continue_() if r.request.url.startswith("file:") else r.abort())
    page.goto(a.html.resolve().as_uri())
    page.evaluate("document.fonts.ready")
    board = page.locator("#artboard")
    problems = board.evaluate("""(b,[w,h])=>{
      const r=b.getBoundingClientRect(), errors=[];
      if(r.width!==w||r.height!==h) errors.push('Wrong canvas size');
      const nodes=b.querySelectorAll('[data-check]');
      if(!nodes.length) errors.push('Mark essential blocks with data-check');
      for(const n of nodes){
        const t=n.getBoundingClientRect();
        if(!t.width||!t.height||t.left<r.left||t.right>r.right||t.top<r.top||t.bottom>r.bottom||
           n.scrollWidth>n.clientWidth+1||n.scrollHeight>n.clientHeight+1)
          errors.push('Check bounds: '+n.outerHTML.slice(0,100));
      }
      if([...b.querySelectorAll('img')].some(i=>!i.naturalWidth)) errors.push('Missing image');
      return errors;
    }""", [a.width,a.height])
    if problems:
        raise SystemExit("\n".join(problems))
    board.screenshot(path=str(a.png), animations="disabled")
    browser.close()
