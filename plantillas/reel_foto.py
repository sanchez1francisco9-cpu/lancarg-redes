"""Reels en estilo "foto completa" animado (extraído de generar_semana_2026-11-24.py). fscene() = escena, fin() = cierre blanco con logo animado."""
CSS_F = """<!doctype html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="../../plantillas/motion.css">
<style>
.scene{isolation:isolate}
.fs{position:absolute;left:0;right:0;top:0;height:1100px}
.fc{position:absolute;left:50px;right:50px;text-align:center;color:#fff}
.fc h1{font-family:"Inter Display",Inter;font-weight:900;font-size:124px;line-height:.94;letter-spacing:-.035em;text-transform:uppercase;text-shadow:0 6px 30px rgba(0,0,0,.25)}
.fc h3{font-family:"Inter Display",Inter;font-weight:500;font-size:58px;line-height:1.12;margin-top:18px;text-shadow:0 4px 20px rgba(0,0,0,.3)}
.ln{width:300px;height:5px;background:#fff;margin:30px auto 26px;border-radius:3px}
.bx{display:inline-block;background:#E70A0F;color:#fff;font-weight:800;font-style:italic;font-size:48px;padding:6px 26px 10px;line-height:1.2}
.tag{display:inline-block;color:#fff;font-weight:900;font-size:96px;letter-spacing:.02em;padding:4px 40px 12px;margin:34px 0 6px;border-radius:10px;box-shadow:0 10px 30px rgba(0,0,0,.25)}
.mito{background:#E70A0F}.real{background:#02462D}
.blur{position:absolute;inset:-60px;width:calc(100% + 120px);height:calc(100% + 120px);object-fit:cover;filter:blur(38px) brightness(.7)}
.full{position:absolute;left:0;width:1080px;object-fit:contain;-webkit-mask-image:linear-gradient(180deg,transparent 0,#000 12%,#000 88%,transparent);mask-image:linear-gradient(180deg,transparent 0,#000 12%,#000 88%,transparent)}
.endq{position:absolute;left:0;right:0;text-align:center}
.endq .trae{font-size:58px;font-weight:800;color:#02462D}
</style></head><body>
<div id="stage">
"""


def fscene(i, a, b, photo, h1, h3=None, box=None, top=300, shade=0.42, pos="50% 0%", tag=None, h1_size=None, full=None):
    if full:  # foto horizontal completa sobre la misma foto desenfocada (no se recorta a nadie)
        bg = (f'<img class="blur" src="../../fotos/{photo}"><img class="full" src="../../fotos/{photo}" style="top:{full}px">')
    else:
        bg = f'<img class="bg" src="../../fotos/{photo}" style="object-position:{pos}">'
    hs = f' style="font-size:{h1_size}px"' if h1_size else ""
    out = (f'<div class="scene" id="s{i}" data-start="{a}" data-end="{b}" data-nologo>{bg}'
           f'<div class="fs" style="background:linear-gradient(180deg,rgba(10,30,50,{shade}),rgba(10,30,50,{shade*.45:.2f}) 60%,transparent)"></div>'
           f'<div class="fc" style="top:{top}px"><h1 data-in="0.15"{hs}>{h1}</h1>')
    if tag: out += f'<div data-in="0.9"><div class="tag {"mito" if tag == "MITO" else "real"}">{tag}</div></div>'
    if h3: out += f'<h3 data-in="{1.3 if tag else 0.45}">{h3}</h3>'
    if box: out += f'<div data-in="0.75"><div class="ln"></div><div class="bx">{box}</div></div>'
    return out + '</div></div>'


def fin(a, frase):
    return (f'<div class="scene end white" id="fin" data-start="{a}" data-end="{a + 5.35:.2f}" data-nologo>'
            f'<div class="endq" style="top:380px" data-in="0.15"><h2 style="margin:0">{frase}</h2></div>'
            f'<div class="endq" style="top:520px" data-in="0.55"><div class="trae">Transportá tu mercadería con</div></div>'
            f'<div class="endq" style="top:1110px" data-in="2.0"><div class="pill" style="margin:0"><span style="font-size:60px">📲</span>'
            f'<span>Cotizá por WhatsApp<small>264 454-3612</small></span></div></div></div></div>\n'
            f'<script>window.OVERLAY = [{{src: "../../marca/logo-lancarg-animado-horizontal.mp4", start: {a + 0.35:.2f}, x: 0, y: 715, w: 1080, crop: "1920:520:0:270"}}];</script>\n'
            '<script src="../../plantillas/motion.js"></script>\n</body></html>')


