"""Semana 24-30 nov 2026 (tarea automática del lunes 23/11). Estilo "foto completa" predominante (Fran, 10-nov-2026).
Genera historias, post del viernes 27, carrusel de sucursales del lunes 30 y los dos reels (25 y 29).
Uso: python3 -I plantillas/generar_semana_2026-11-24.py  y después render.py / render_video.py en cada carpeta."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import estilo_foto as EF
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "publicaciones")
V = "vertical/"
IN = 0.62


def cta(tel, label="Llamadas y WhatsApp"):
    return f'<div class="cta"><small>{label}</small>{tel}</div>'


piezas = {
 "2026-11-24-historia-foto": [
  EF.foto("story", V + "entrega-de-caja-en-la-puerta-del-hogar.jpg", "Te lo llevamos<br>a la puerta", "Entregamos en destino",
          "Retiros y entregas a domicilio", top=1180, h1_size=104, box_size=42, shade=0.0,
          extra='<div style="position:absolute;left:0;right:0;bottom:0;height:1000px;background:linear-gradient(0deg,rgba(0,0,0,.72),rgba(0,0,0,.45) 55%,transparent);z-index:0"></div><style>.c,.cta{z-index:2}</style>'),
 ],
 "2026-11-25-historias-foto": [
  EF.foto("story", "camion-scania-lancarg-en-el-playon-unerquicklich.jpg", "Comprá en<br>Buenos Aires", "recibilo en San Juan",
          "Camiones todos los días", top=60, h1_size=104, h2_size=50, box_size=40),
  EF.foto("story", "deposito-industrial-amplio-y-ordenado.jpg", "La confianza<br>empieza en el<br>compromiso", box="Cumplir lo acordado",
          top=200, h1_size=112, shade=IN),
 ],
 "2026-11-26-historia-foto": [
  EF.foto("story", V + "camion-en-deposito-bsas.jpg", "Viaja en<br>nuestra<br>moderna flota", "Eficiencia en cada kilómetro",
          top=170, h1_size=124, shade=0.5),
 ],
 "2026-11-27-historias-foto": [
  EF.foto("story", "muchas-cajas-en-el-deposito.jpg", "Sin sorpresas<br>al cotizar", "Tarifas claras y transparentes",
          "Un solo paquete también viaja", top=200, h1_size=116, box_size=42, shade=0.72),
  EF.foto("story", V + "3-camiones-lancarg-bajo-cielo-azul.jpg", "Desde Córdoba<br>y Rosario", "también llegamos<br>a San Juan y Mendoza",
          "Camiones todos los días", top=170, h1_size=116, box_size=44),
 ],
 "2026-11-28-historia-foto": [
  EF.foto("story", "planchada-deposito-san-juan.jpg", "Los sábados<br>también<br>atendemos", "San Juan, Mendoza y Córdoba",
          "Sábados de 8 a 12:30 h", top=170, h1_size=124, box_size=46, shade=IN),
 ],
 "2026-11-29-historias-foto": [
  EF.foto("story", V + "scania-cruzando-el-desierto.jpg", "Feliz<br>domingo", "Gracias por confiarnos<br>tus envíos", "Desde 1957",
          top=200, h1_size=150),
  EF.foto("story", "interior-de-deposito-san-juan-con-autoelevador-toyota.jpg", "En cada<br>kilómetro,", "tu envío es nuestra prioridad",
          "De inicio a destino", top=200, h1_size=130, shade=IN),
 ],
 "2026-11-30-historias-foto": [
  EF.foto("story", V + "camion-frente-izquierdo.jpg", "Empezá<br>la semana con<br>tu envío resuelto", box="Lo dejás en la sucursal o lo retiramos",
          top=100, h1_size=100, box_size=36, shade=0.5),
  EF.foto("story", "deposito-interior-vista-desde-arriba.jpg", "Logística<br>que impulsa<br>tus ventas", "para comercios y emprendedores",
          "Tarifas pensadas para tu volumen", top=200, h1_size=124, box_size=40, shade=IN),
 ],
 # ---- post del viernes 27 ----
 "2026-11-27-post-trayectoria": [
  EF.foto("feed", V + "camion-scania-lancarg-bajo-un-cielo-azul.jpg", "Trayectoria<br>que inspira<br>confianza", "Empresa familiar sanjuanina",
          "Desde 1957", top=80, h1_size=108, box_size=48, pos="50% 30%"),
 ],
 # ---- carrusel del lunes 30: sucursales ----
 "2026-11-30-carrusel-sucursales": [
  EF.foto("feed", "camion-scania-al-atardecer-entre-montanas.jpg", "Nuestras<br>sucursales", "Estamos cerca de tu envío",
          "San Juan · Mendoza · Buenos Aires · Córdoba · Rosario", top=55, h1_size=108, h2_size=50, box_size=30, pos="50% 40%", shade=0.5, cta=False),
  EF.foto("feed", "deposito-bsas.jpg", "San Juan", "Ruta 40 545 Norte, Chimbas",
          "Lun a vie 8 a 16 h · Sáb 8 a 12:30 h", top=300, h1_size=120, box_size=36, pos="50% 40%", shade=0.7, cta=False,
          extra=cta("264 454-3612", "WhatsApp")),
  EF.foto("feed", V + "autoelevador-descargando-camion-con-empleados.jpg", "Mendoza", "Mitre 2671, Guaymallén",
          "Lun a vie 8 a 16 h · Sáb 8 a 12:30 h", top=90, h1_size=120, box_size=36, pos="50% 20%", shade=0.45, cta=False,
          extra=cta("261 240-6204")),
  EF.foto("feed", "deposito-buenos-aires-ordenado.jpg", "Buenos Aires", "Pergamino 3751, C.T.C. Villa Soldati<br>Nave C, Módulo 75",
          "Lun a vie 8 a 17 h", top=90, h1_size=112, h2_size=46, box_size=38, pos="50% 55%", shade=0.6, cta=False,
          extra=cta("11 3779-5919")),
  EF.foto("feed", "deposito-interior-completo.jpg", "Córdoba<br>y Rosario",
          "<b>Córdoba:</b> La Cordillera 3774<br>351 311-2698<br><br><b>Rosario:</b> Río de Janeiro 2510<br>341 364-0498",
          "Cotizá tu envío por WhatsApp", top=90, h1_size=112, h2_size=44, box_size=38, pos="50% 50%", shade=0.75, cta=False),
 ],
}

for carpeta, slides in piezas.items():
    d = os.path.join(R, carpeta); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "diseno.html"), "w").write(EF.page(slides))
    print(carpeta)

# ---------------- Reels (estilo foto completa animado, igual al reel del 22/11) ----------------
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


# Reel miércoles 25: Mito o realidad
T = 3.8
s = [
 fscene(0, 0.0, 3.2, "camion-scania-lancarg-bajo-cielo-azul.jpg", "¿Mito o<br>realidad?", "Lo que escuchamos<br>sobre los envíos", top=130, h1_size=112, pos="50% 0%"),
 fscene(1, 3.2, 3.2 + T, "caja-de-carton-con-logo-de-transporte-lancarg.jpg", "“Un solo<br>paquete<br>no viaja”", "Un solo paquete también viaja",
        top=200, tag="MITO", h1_size=112, shade=0.3, full=1180),
 fscene(2, 3.2 + T, 3.2 + 2 * T, V + "camion-scania-lancarg-en-muelle-logistico.jpg", "“Hay que<br>llevarlo a la<br>sucursal”", "Lo dejás en la sucursal<br>o lo retiramos",
        top=200, tag="MITO", h1_size=112),
 fscene(3, 3.2 + 2 * T, 3.2 + 3 * T, "scania-blanca-cruzando-el-desierto-al-atardecer.jpg", "“Salen<br>camiones todos<br>los días”", "Buenos Aires ↔ San Juan<br>y Mendoza",
        top=200, tag="REALIDAD", h1_size=104, shade=0.3, full=1250),
 fscene(4, 3.2 + 3 * T, 3.2 + 4 * T, "planchada-descarga-deposito-sj.jpg", "“Entregan<br>en destino”", "A domicilio o lo retirás<br>en la sucursal",
        top=200, tag="REALIDAD", h1_size=112, shade=IN, pos="50% 50%"),
]
d = os.path.join(R, "2026-11-25-reel-mito-o-realidad"); os.makedirs(d, exist_ok=True)
open(os.path.join(d, "diseno.html"), "w").write(CSS_F + "\n".join(s) + "\n" + fin(3.2 + 4 * T, "¿Te quedó <em>alguna duda</em>?"))
print("2026-11-25-reel-mito-o-realidad")

# Reel domingo 29: El transporte lo hacen las personas
T = 3.3
s = [
 fscene(0, 0.0, T, "operario-de-montacargas-en-deposito-industrial.jpg", "El transporte<br>lo hacen<br>las personas", top=220, h1_size=112, shade=0.55, pos="50% 50%"),
 fscene(1, T, 2 * T, "interior-deposito-sj-con-mercaderia-y-operario-manejando-forklif-camion-afuera.jpg", "Quien lo<br>recibe", "y lo prepara para viajar",
        top=220, shade=IN, pos="50% 50%"),
 fscene(2, 2 * T, 3 * T, "camion-de-frente-izquierdo.jpg", "Quien<br>maneja", "cada kilómetro de la ruta", top=220, shade=0.3, full=1050),
 fscene(3, 3 * T, 4 * T, "chica-respondiendo-whatsapp.jpg", "Quien te<br>responde", "cada consulta por WhatsApp", top=220, shade=0.55, pos="50% 50%"),
 fscene(4, 4 * T, 5 * T, "hombre-entregando-caja-con-logo-de-lancarg-a-mujer.jpg", "Quien lo<br>entrega", "en tu puerta", top=220, shade=0.3, full=1080),
 fscene(5, 5 * T, 6 * T, "empleados-descargando-un-camion.jpg", "Un buen<br>transporte no son<br>solo camiones", box="Gracias a nuestro equipo",
        top=200, h1_size=104, shade=0.55, pos="50% 50%"),
]
d = os.path.join(R, "2026-11-29-reel-las-personas"); os.makedirs(d, exist_ok=True)
open(os.path.join(d, "diseno.html"), "w").write(CSS_F + "\n".join(s) + "\n" + fin(6 * T, "Un equipo que <em>cuida</em>"))
print("2026-11-29-reel-las-personas")
