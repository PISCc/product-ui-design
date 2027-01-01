"""Render a trusted, self-contained HTML sample in fresh, offline Chromium contexts.
No server or saved browser profile. Output contains screenshots; use non-sensitive fixtures.
"""
import argparse
import json
from pathlib import Path
import re

SCAN = r"""() => {
 const root=document.documentElement, width=root.clientWidth;
 const mark=(e,i)=>({element:e.tagName.toLowerCase(),ordinal:i+1});
 const visible=e=>e.getClientRects().length && getComputedStyle(e).visibility==='visible';
 const box=r=>[r.x,r.y,r.width,r.height].map(x=>+x.toFixed(2));
 const elems=[...document.body.querySelectorAll('*')];
 const targets=[],edges=[],clipped=[];
 const selector='a[href],button,select,textarea,input:not([type="hidden"]),[role="button"],[role="link"],[tabindex]';
 for (const [i,e] of elems.entries()) {
   if(!visible(e)) continue;
   const b=e.getBoundingClientRect(), style=getComputedStyle(e);
   if(b.width<=0 || b.height<=0) continue;
   const data={...mark(e,i),bounds:box(b)};
   // One full-bleed illustration may have hundreds of paths. Report its root
   // and any interactive descendants without burying other edge candidates.
   if((b.left< -1 || b.right>width+1) && (!e.ownerSVGElement || e.matches(selector)))edges.push(data);
   if(e.matches(selector) && !e.matches(':disabled,[aria-disabled="true"]') &&
      (b.width<24 || b.height<24)) targets.push(data);
   if(e.matches('input,textarea,select,svg,svg *')) continue;
   const clip=v=>['clip','hidden'].includes(v);
   if([...e.childNodes].some(n=>n.nodeType===3 && n.textContent.trim()) &&
       ((clip(style.overflowX) && e.scrollWidth>e.clientWidth+1) ||
        (clip(style.overflowY) && e.scrollHeight>e.clientHeight+1)))
     clipped.push(data);
 }
 return {viewport:width,scrollWidth:root.scrollWidth,overflow:root.scrollWidth>width+1,
  bodyHeight:root.scrollHeight,under24:targets.slice(0,40),offscreen:edges.slice(0,40),
  textClipping:clipped.slice(0,40),capped:Math.max(targets.length,edges.length,clipped.length)>40};
}"""


def size(raw):
    if not re.fullmatch(r"\d{2,4}x\d{2,4}", raw):
        raise argparse.ArgumentTypeError("Use WIDTHxHEIGHT, for example 360x800")
    w, h = map(int, raw.split("x"))
    if min(w, h) < 100 or max(w, h) > 4096:
        raise argparse.ArgumentTypeError("Expected dimensions from 100 to 4096 CSS px")
    return w, h


def probe(browser, content, out, dimensions, scheme="light"):
    w, h = dimensions
    ctx = browser.new_context(viewport={"width": w, "height": h}, locale="zh-CN",
                              color_scheme=scheme, service_workers="block", offline=True,
                              reduced_motion="reduce", accept_downloads=False)
    try:
        page = ctx.new_page()
        page.set_default_timeout(8000)
        blocked, errors = [], []
        origin = "https://ui-probe.invalid/"
        def offline(route):
            request = route.request
            if request.url == origin and request.is_navigation_request() and request.frame == page.main_frame:
                route.fulfill(status=200, content_type="text/html; charset=utf-8", body=content)
            else:
                blocked.append(request.resource_type)
                route.abort()
        ctx.route("**/*", offline)
        page.on("pageerror", lambda _: errors.append(1))
        page.goto(origin, wait_until="load")
        page.evaluate("() => document.fonts.ready.then(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>r(true)))))")
        result = page.evaluate(SCAN)
        name = f"{w}x{h}-{scheme}.png"
        page.screenshot(path=str(out / name), animations="disabled", full_page=False)
        result.update(screenshot=name, blockedRequests=len(blocked), scriptErrors=len(errors))
        return result
    finally:
        ctx.close()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("html", type=Path)
    p.add_argument("--out", type=Path, required=True, help="New folder, never overwritten")
    p.add_argument("--size", action="append", type=size, dest="sizes")
    p.add_argument("--scheme", choices=["light", "dark", "both"], default="light")
    browser = p.add_mutually_exclusive_group()
    browser.add_argument("--channel", choices=["msedge", "chrome", "chromium"])
    browser.add_argument("--executable", type=Path, help="Trusted local Chromium executable")
    args = p.parse_args()
    try:
        from playwright.sync_api import sync_playwright, Error
    except ImportError:
        p.error("Python Playwright missing. Use an existing test harness or inspect manually.")
    if not args.html.is_file() or args.html.suffix.lower() not in (".html", ".htm"):
        p.error("Pass a local, self-contained HTML file")
    if args.out.exists():
        p.error("Choose an unused --out folder")
    if args.executable and not args.executable.is_file():
        p.error("Chromium path does not exist")
    kw = (dict(channel=args.channel) if args.channel else
          dict(executable_path=str(args.executable.resolve())) if args.executable else {})
    sizes = list(dict.fromkeys(args.sizes or [(320, 720), (390, 844), (1280, 800)]))
    schemes = ["light", "dark"] if args.scheme == "both" else [args.scheme]
    try:
        content = args.html.read_text(encoding="utf-8-sig")
        with sync_playwright() as pw:
            b = pw.chromium.launch(**kw)
            try:
                args.out.mkdir(parents=True)
                result = dict(chromium=b.version,
                    scope="Fresh desktop Chromium viewports, zh-CN, reduced motion, initial state only. "
                          "Bounding boxes are hints. Check spacing exceptions, hidden panels, labels, keyboard and dynamic states manually.",
                    views=[probe(b, content, args.out, dims, mode) for dims in sizes for mode in schemes])
                (args.out / "report.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
                print("Written", args.out / "report.json")
            finally:
                b.close()
    except (Error, OSError, UnicodeError) as exc:
        p.error(str(exc).splitlines()[0] + ". Check browser availability; try --channel msedge or --channel chrome, or test manually.")


if __name__ == "__main__":
    main()
