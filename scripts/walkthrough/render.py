"""Draw and assemble the walkthrough video from scenes.html and the timings made by narration.py.

    python scripts/walkthrough/render.py <work_dir> stills            # one picture per caption, for checking
    python scripts/walkthrough/render.py <work_dir> video <out.mp4>   # full video
    python scripts/walkthrough/render.py <work_dir> video <out.mp4> <audio> "<credit>"   # that audio instead of the voice
    python scripts/walkthrough/render.py <work_dir> encode <out.mp4>  # join frames already drawn

Needs playwright (Chromium) and ffmpeg. Areas, colours and bar lengths come from data/derived/; the first page of the
paper is docs/figures/paper_page1.png. Frames that do not change are drawn once and held.
"""
import base64, csv, json, math, pathlib, subprocess, sys, wave
from concurrent.futures import ProcessPoolExecutor
FPS, HERE, D, G = 30, pathlib.Path(__file__).parent, pathlib.Path("data/derived"), pathlib.Path("data/public/boundaries")
PAL, CUT = ["#FFF7D6", "#FED98E", "#FE9929", "#D95F0E", "#7F2704"], [.1, .2, .35, .5]

def page_html(work):
    T = json.loads((work / "timeline.json").read_text(encoding="utf8"))
    rows = lambda f: list(csv.DictReader(open(D / f, encoding="utf8")))
    est, st = {r["lga_id"]: r for r in rows("lga_estimates.csv")}, {r["group"]: r for r in rows("fs_profile_state.csv")}
    fill = lambda v: PAL[sum(v > c for c in CUT)]
    k = 1000 / 12.2                                   # svg units per degree of longitude
    xy = lambda p: (round((p[0] - 2.6) * k, 1), round((13.95 - p[1]) * k / math.cos(math.radians(9)), 1))
    def path(g):
        out = []
        for poly in (g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]):
            for ring in poly:
                q = []
                for p in map(xy, ring):
                    if not q or abs(p[0] - q[-1][0]) + abs(p[1] - q[-1][1]) > .8: q.append(p)
                if len(q) > 2: out.append("M" + "L".join(f"{a} {b}" for a, b in q) + "Z")
        return "".join(out)
    load = lambda n: json.loads((G / f"geoBoundaries-NGA-ADM{n}_simplified.geojson").read_text(encoding="utf8"))["features"]
    names, lga, state = {}, [], []
    for f in load(1):
        i = f["properties"]["shapeISO"]; names[i] = f["properties"]["shapeName"]
        state.append(dict(d=path(f["geometry"]), fill=fill(float(st[i]["state_direct"]))))
    for f in load(2):
        r = est[f["properties"]["shapeID"]]
        lga.append(dict(d=path(f["geometry"]), fill=fill(float(r["posterior_mean"])), un=r["n_clusters"] == "0",
                        north=st[r["state_iso"]]["zone"] in ("North East", "North West"),
                        ne=st[r["state_iso"]]["zone"] == "North East"))
    assert len(lga) == 774 and len(state) == 37 and sum(a["un"] for a in lga) == 120
    top = sorted(st, key=lambda s: -float(st[s]["state_direct"]))[:10]
    assert set(top[:5]) == set(T["facts"]["five"]) and "NG-BA" in top
    T["states"] = [dict(name=names[s], avg=float(st[s]["state_direct"]),
                        lga=[float(r["posterior_mean"]) for r in est.values() if r["state_iso"] == s]) for s in top]
    T["map"] = dict(lga=lga, state=state, pal=PAL)
    T["sound"] = sys.argv[5] if len(sys.argv) > 5 else "Narration: computer-generated voice."
    T["page"] = "data:image/png;base64," + base64.b64encode(pathlib.Path("docs/figures/paper_page1.png").read_bytes()).decode()
    html = (HERE / "scenes.html").read_text(encoding="utf8")
    out = work / "scenes_filled.html"
    out.write_text(html.replace("<script>", "<script>window.DATA=" + json.dumps(T) + ";</script>\n<script>", 1), encoding="utf8")
    return out, T

def open_page(p, html):
    b = p.chromium.launch(); g = b.new_page(viewport=dict(width=1920, height=1080)); err = []
    g.on("pageerror", lambda e: err.append(str(e))); g.goto(html.resolve().as_uri()); g.evaluate("document.fonts.ready.then(()=>1)")
    assert not err, err
    return b, g

def chunk(a):
    html, frames, out, n = a
    from playwright.sync_api import sync_playwright
    res, last, name = [], None, None
    with sync_playwright() as p:
        b, g = open_page(p, html)
        for f in frames:
            s = g.evaluate("t=>seek(t)", f / FPS)
            if s != last:
                last, name = s, f"f{f:05d}.png"; g.screenshot(path=str(out / name))
            res.append(name)
        b.close()
    return res

def main():
    work, mode = pathlib.Path(sys.argv[1]), sys.argv[2]; html, T = page_html(work)
    if mode == "stills":
        from playwright.sync_api import sync_playwright
        (work / "stills").mkdir(exist_ok=True)
        with sync_playwright() as p:
            b, g = open_page(p, html)
            for s in T["scenes"]:
                for i, c in enumerate(s["caps"]):
                    end = s["caps"][i + 1][0] if i + 1 < len(s["caps"]) else s["end"]
                    g.evaluate("t=>seek(t)", end - .1); g.screenshot(path=str(work / "stills" / f"{T['scenes'].index(s):02d}_{s['name']}_{i}.png"))
            print("overflow:", g.evaluate("""()=>[...document.querySelectorAll('.scene *')].filter(e=>!e.closest('svg')&&e.children.length==0&&e.textContent.trim()).map(e=>[e.closest('.scene').dataset.n,e.textContent.trim().slice(0,40),e.getBoundingClientRect()]).filter(([n,t,r])=>r.right>1900||r.bottom>930||r.left<0||r.top<0).map(([n,t,r])=>[n,t,Math.round(r.right),Math.round(r.bottom)])"""))
            b.close()
        return
    if mode == "encode": return encode(work, math.ceil(T["total"] * FPS), sys.argv[3])
    fr = work / "frames"; fr.mkdir(exist_ok=True)
    for f in fr.glob("f*.png"): f.unlink()
    n = math.ceil(T["total"] * FPS); W = 4; cut = [round(n * i / W) for i in range(W + 1)]
    with ProcessPoolExecutor(W) as ex:
        seq = sum(ex.map(chunk, [(html, range(cut[i], cut[i + 1]), fr, n) for i in range(W)]), [])
    assert len(seq) == n; lines, i = [], 0
    while i < n:
        j = i
        while j < n and seq[j] == seq[i]: j += 1
        lines.append(f"file 'frames/{seq[i]}'\nduration {(j - i) / FPS:.6f}"); i = j
    (work / "frames.txt").write_text("\n".join(lines + [f"file 'frames/{seq[-1]}'"]))
    with wave.open(str(work / "voice.wav"), "wb") as o:
        for s in T["scenes"]:
            with wave.open(str(work / f"{s['name']}.wav")) as w:
                if o.getnframes() == 0 and s is T["scenes"][0]: o.setparams(w.getparams())
                at = round(s["audio"] * w.getframerate()); o.writeframes(b"\0\0" * (at - o.getnframes())); o.writeframes(w.readframes(w.getnframes()))
        o.writeframes(b"\0\0" * (round(T["total"] * o.getframerate()) - o.getnframes()))
    print(n, "frames,", len(lines), "distinct"); encode(work, n, sys.argv[3])

def encode(work, n, out):
    alt = len(sys.argv) > 4; sound = sys.argv[4] if alt else str(work / "voice.wav")
    fade = f",afade=t=out:st={n / FPS - 3:.2f}:d=3" if alt else ""
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(work / "frames.txt"), "-i", sound, "-map", "0:v", "-map", "1:a",
        "-vf", f"fps={FPS},scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "slow", "-crf", "28", "-tune", "animation",
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11" + fade, "-ar", "48000", "-ac", "2" if alt else "1", "-c:a", "aac", "-b:a", "160k" if alt else "80k",
        "-metadata", "title=Severe food insecurity in Nigeria: what do state averages hide?", "-t", f"{n / FPS:.3f}", "-movflags", "+faststart", out], check=True)

if __name__ == "__main__": main()
