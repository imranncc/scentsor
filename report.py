"""Render a self-contained report from the same frames as the command line."""
from reader import replay
from traces import cases
from sweep import sweep


def chart(rows):
    parts = ['<svg role="img" aria-label="Channel scores and consecutive overlap by tick" viewBox="0 0 800 304">']
    for i, row in enumerate(rows):
        x = 89 + 44 * i
        if row.confirmed or row.state == "gap":
            parts.append(f'<rect x="{x-20}" y="12" width="40" height="247" fill="{"#c5efdc" if row.confirmed else "#ffdec9"}"/>')
        parts.append(f'<text x="{x}" y="291">{i}</text>')
        parts.append(f'<text x="{x}" y="248">{"×" if row.state == "gap" else row.run}</text>')
    for score in [100, 70, 50, 0]:
        y = 214 - 2 * score
        parts.append(f'<text x="38" y="{y+5}">{score}</text><path d="M67 {y}h704" stroke="#9eacb5" stroke-dasharray="4 5"/>')
    for key, color in [('a', '#145692'), ('b', '#b24321')]:
        prev = None
        for i, row in enumerate(rows):
            value = getattr(row.frame, key)
            if value is None:
                prev = None
                continue
            x, y = 89 + 44 * i, 214 - 2 * value
            if prev is not None:
                parts.append(f'<path d="M{x-44} {prev}h22V{y}h22" fill="none" stroke="{color}" stroke-width="3" stroke-dasharray="{"6 4" if key=="b" else "none"}"/>')
            size = 7 if key == 'a' else 4
            parts.append(f'<circle cx="{x}" cy="{y}" r="{size}" fill="{color}"><title>{key.upper()} at {i} = {value}</title></circle>')
            prev = y
    return ''.join(parts) + '<text x="38" y="248">Run</text><text x="38" y="291">Tick</text></svg>'


def panel(name, frames, opened):
    rows = replay(frames)
    ticks = [r.frame.tick for r in rows if r.confirmed]
    ever = all(any((getattr(f, k) or 0) >= 70 for f in frames) for k in 'ab')
    start = f'First confirmation at tick {ticks[0]}' if ticks else 'No confirmation'
    cells = ''.join(f'<tr><td>{r.frame.tick}</td><td>{r.frame.a if r.frame.a is not None else "—"}</td>'
                    f'<td>{r.frame.b if r.frame.b is not None else "—"}</td><td>{r.raw}</td>'
                    f'<td>{r.state}</td><td>{r.run}</td><td>{"Yes" if r.confirmed else "·"}</td></tr>' for r in rows)
    return f"""<details {'open' if opened else ''}><summary>{name} <small>{start}</small></summary>
    <p>Both crossed 70 at some point <b>{'Yes' if ever else 'No'}</b> · Longest overlap <b>{max(r.run for r in rows)}</b> · Confirmed ticks <b>{len(ticks)}</b></p>
    <div>{chart(rows)}</div><details><summary>Inspect all 16 samples</summary><div>
    <table><tr><th>Tick<th>A<th>B<th>Raw<th>Held<th>Run<th>Confirmed</tr>{cells}</table></div></details></details>"""


def render():
    panels = ''.join(panel(n, f, i in (4, 5)) for i, (n, f) in enumerate(cases()))
    counts = {(d, offset): n for d, offset, n, _ in sweep()}
    matrix = '<tr><th>Dwell' + ''.join(f'<th>{i}' for i in range(-7, 8)) + '</tr>'
    for d in range(1, 7):
        matrix += f'<tr><th>{d}</th>'
        for i in range(-7, 8):
            n = counts[d, i]
            matrix += f'<td style="background:rgba(30,181,127,{n/10:.1f})">{n}</td>'
        matrix += '</tr>'
    return """<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Scentsor | Signal timing</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#f4f5ef;color:#142f3b;font:16px/1.55 system-ui}
main{max-width:1000px;margin:auto;padding:4vw}header{background:#133844;color:white;padding:4vw;border-radius:18px}
h1{font:normal clamp(32px,5vw,60px)/1.08 Georgia;margin:22px 0}header p{max-width:620px}
strong{font:700 13px monospace;letter-spacing:2px;color:#9fe8ce}
details,article{background:white;padding:14px 18px;border-radius:12px;margin:10px 0;border:1px solid #d7dfdd}
summary{cursor:pointer;font-weight:650}small{float:right;color:#385766;font-weight:500}
svg,table{min-width:610px;width:100%}div{overflow:auto}text{font:15px monospace;text-anchor:middle;fill:#234}
table{border-collapse:collapse;text-align:center;font:14px monospace}td,th{padding:8px;border-bottom:1px solid #dde6e6}
@media(max-width:600px){small{display:block;float:none}details{padding:10px}}
</style><main><header><strong>SCENTSOR / SYNTHETIC REPLAY</strong>
<h1>One tick changes the call.</h1><p>Both channels reach 85 in the two open traces.
Move B one tick later and the overlap drops from three ticks to two.
The peak values alone hide that difference.</p></header>
<h2>01 &nbsp; Compare the traces</h2>
<p><b style="color:#145692">A · solid</b> &nbsp; <b style="color:#b24321">B · dashed</b> &nbsp; Mint marks confirmation. Peach marks missing data.</p>
<p>Enter at 70 or above. Stay active until 50 or below. Count consecutive ticks with both active.
A gap clears both channels. Expand a row to inspect its values.</p>""" + panels + """
<article><h2>02 &nbsp; How much delay fits?</h2><p>Each pulse lasts six ticks. Columns shift B relative to A.
Cells count confirmed ticks. At dwell three, offsets from −3 through +3 still qualify.</p>
<div><table>""" + matrix + """</table></div><p>Longer waits exclude short coincidences.
They also delay the first confirmation and discard brief overlaps.</p></article>
<p>Invented scores and ticks only. No biological model, physical measurements or clinical interpretation.</p></main></html>"""


if __name__ == "__main__":
    print(render())
