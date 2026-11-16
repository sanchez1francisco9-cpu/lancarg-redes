"""Semana 17-23 nov 2026 (tarea automática del lunes 16/11). Estilo "foto completa" predominante (Fran, 10-nov-2026).
Genera historias, post del viernes 20, carrusel del lunes 23 y los dos reels (18 y 22).
Uso: python3 -I plantillas/generar_semana_2026-11-17.py  y después render.py / render_video.py en cada carpeta."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import estilo_foto as EF
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "publicaciones")
V = "vertical/"
IN = 0.62

def num(n, top=70):
    return (f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center;font-family:Inter Display,Inter;font-weight:300;font-size:96px;'
            f'color:transparent;-webkit-text-stroke:3px #fff;text-shadow:none">0{n}</div>')

piezas = {
 "2026-11-17-historia-foto": [
  EF.foto("story", V + "autoelevador-descargando-camion-con-empleados.jpg", "Un equipo<br>detrás de<br>cada viaje",
          "desde que lo recibimos<br>hasta que llega a destino", top=130, h1_size=124, h2_size=50),
 ],
 "2026-11-18-historias-foto": [
  EF.foto("story", V + "camion-scania-lancarg-bajo-un-cielo-azul.jpg", "Tu paquete.<br>Nuestra ruta.", "Un mismo objetivo", top=220, h1_size=128),
  EF.foto("story", V + "interior-deposito-bsas-con-mucha-mercaderia.jpg", "Reponé stock<br>sin viajar", box="Tu mercadería de Flores y Once,<br>en tu local",
          top=200, h1_size=124, box_size=42, shade=IN),
 ],
 "2026-11-19-historia-foto": [
  EF.foto("story", V + "camion-frente-izquierdo.jpg", "Rutas que<br>conocemos<br>de memoria", box="Buenos Aires ↔ San Juan y Mendoza",
          top=170, h1_size=124, box_size=40, shade=0.5),
 ],
 "2026-11-20-historias-foto": [
  EF.foto("story", V + "camion-scania-lancarg-en-muelle-logistico.jpg", "Lo retiramos<br>por vos", "Lo dejás en nuestras sucursales<br>o lo retiramos",
          "Un solo paquete también viaja", top=200, h1_size=124, h2_size=48, box_size=42),
  EF.foto("story", V + "caja-de-envio-lancarg-en-estudio-verde.jpg", "¿Qué querés<br>enviar?", "Paquetes, bultos,<br>mercadería y pallets",
          top=200, h1_size=130, shade=0.25),
 ],
 "2026-11-21-historia-foto": [
  EF.foto("story", V + "camion-en-deposito-bsas.jpg", "Seguimos<br>creciendo", "y brindando soluciones", "Desde 1957",
          top=170, h1_size=124, h2_size=52, box_size=44, shade=0.45),
 ],
 "2026-11-22-historias-foto": [
  EF.foto("story", V + "3-camiones-lancarg-bajo-cielo-azul.jpg", "Una<br>preocupación<br>menos", "eso es un buen transporte", "Feliz domingo",
          top=190, h1_size=122),
  EF.foto("story", V + "deposito-buenos-aires-ordenado.jpg", "Depósitos<br>propios", "en San Juan y Buenos Aires", "Tu mercadería, ordenada y cuidada",
          top=200, box_size=42, shade=IN),
 ],
 "2026-11-23-historias-foto": [
  EF.foto("story", V + "scania-cruzando-el-desierto.jpg", "¿Tu empresa<br>vende en<br>Mendoza?", "Llevamos tu mercadería", "Buenos Aires ↔ Mendoza",
          top=190, h1_size=124),
  EF.foto("story", V + "interior-deposito-bsas-con-cajas-a-la-izquierda-y-pallets-a-la-derecha.jpg", "Cumplimiento<br>de plazos",
          "Puntualidad de verdad", "Camiones todos los días", top=200, h1_size=116, shade=IN),
 ],
 # ---- post del viernes 20 ----
 "2026-11-20-post-tu-negocio": [
  EF.foto("feed", V + "camion-en-deposito-bsas.jpg", "¿Tu negocio<br>envía seguido?", "Tarifas pensadas para tu volumen",
          "Camiones todos los días", top=110, h1_size=112, pos="50% 0%"),
 ],
 # ---- carrusel del lunes 23 ----
 "2026-11-23-carrusel-preparar-paquete": [
  EF.foto("feed", "muchas-cajas-en-el-deposito.jpg", "¿Cómo preparar<br>tu paquete?", box="4 consejos para que viaje mejor →",
          top=150, h1_size=104, box_size=42, shade=0.7, cta=False, pos="50% 60%"),
  EF.foto("feed", "deposito-bsas-con-cajas.jpg", "Elegí un<br>paquete firme", "De cartón resistente<br>y del tamaño justo",
          top=200, h1_size=112, shade=0.55, pos="50% 40%", cta=False, extra=num(1)),
  EF.foto("feed", "almacen-deposito-ordenado-san-juan.jpg", "Protegé el<br>contenido", "Rellená los espacios<br>para que nada se mueva",
          top=200, h1_size=112, shade=IN, pos="50% 50%", cta=False, extra=num(2)),
  EF.foto("feed", "muestrario-de-cajas-con-el-logo-transportes-lancarg.jpg", "Cerrá con<br>cinta en H", "Arriba y abajo,<br>cubriendo todas las uniones",
          top=200, h1_size=112, shade=0.7, pos="50% 50%", cta=False, extra=num(3)),
  EF.foto("feed", "planchada-deposito-san-juan.jpg", "Rotulá con<br>datos claros", "Nombre, dirección y teléfono<br>de quien lo recibe",
          "¿Dudas? Te asesoramos", top=200, h1_size=112, shade=IN, pos="50% 50%", extra=num(4)),
 ],
}

for carpeta, slides in piezas.items():
    d = os.path.join(R, carpeta); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "diseno.html"), "w").write(EF.page(slides))
    print(carpeta)

# ---------------- Reel miércoles 18: comercios (estilo blanco con foto, igual que el reel del 15/11) ----------------
HEAD_W = open(os.path.join(R, "2026-11-15-reel-seguridad", "diseno.html")).read().split("<body>")[0]
DIAG = '<div class="d tr1"></div><div class="d tr2"></div><div class="d br1"></div><div class="d br2"></div><div class="d br3"></div>'
LG = '<img class="lg" src="../../marca/versiones/1-principal-color.png">'

def wscene(i, a, b, photo, body, top=370, pos="50% 50%"):
    ph = f'<img class="ph" src="../../fotos/{photo}" style="object-position:{pos}">' if photo else ""
    return (f'<div class="scene w" id="s{i}" data-start="{a}" data-end="{b}" data-nologo>{ph}{DIAG}{LG}'
            f'<div class="c" style="top:{top}px">{body}</div></div>')

def step(n, txt):
    return f'<div class="num" data-in="0.15">0{n}</div><h2 data-in="0.3">{txt}</h2>'

def end_white(a, frase, logo_start):
    return (f'<div class="scene end white" id="fin" data-start="{a}" data-end="{a + 5.35:.2f}" data-nologo>'
            f'<div class="endq" style="top:380px" data-in="0.15"><h2 style="margin:0">{frase}</h2></div>'
            f'<div class="endq" style="top:520px" data-in="0.55"><div class="trae">Transportá tu mercadería con</div></div>'
            f'<div class="endq" style="top:1110px" data-in="2.0"><div class="pill" style="margin:0"><span style="font-size:60px">📲</span>'
            f'<span>Cotizá por WhatsApp<small>264 454-3612</small></span></div></div></div></div>\n'
            f'<script>window.OVERLAY = [{{src: "../../marca/logo-lancarg-animado-horizontal.mp4", start: {a + 0.35:.2f}, x: 0, y: 715, w: 1080, crop: "1920:520:0:270"}}];</script>\n'
            '<script src="../../plantillas/motion.js"></script>\n</body></html>')

T = 3.3
s = [
 wscene(0, 0.0, T, "frente-deposito-bsas-en-el-ctc-de-villa-soldati.jpg",
        '<h2 data-in="0.2" style="font-size:92px">Tu mercadería<br>de Flores y Once,<br><em>en tu local</em></h2><div class="bar" data-in="0.6"></div>', top=440),
 wscene(1, T, 2 * T, "interior-deposito-bsas-con-mucha-mercaderia-variada.jpg", step(1, "Comprás en<br><em>Flores u Once</em>")),
 wscene(2, 2 * T, 3 * T, "exterior-deposito-con-mercaderia-y-camion.jpg", step(2, "Lo dejás en la sucursal<br><em>o lo retiramos</em>")),
 wscene(3, 3 * T, 4 * T, "camion-scania-al-atardecer-entre-montanas.jpg", step(3, "Viaja en camiones<br><em>todos los días</em>"), pos="50% 60%"),
 wscene(4, 4 * T, 5 * T, None, '<h2 data-in="0.2" style="font-size:104px">Lo recibís<br><em>en tu local</em></h2><div class="bar" data-in="0.6"></div>'
        '<div data-in="0.5"><img class="pk" src="../../fotos/recortes/cajas-de-transporte-apiladas-con-logo-fondo-transparente.png" style="top:420px;width:760px;margin-left:-380px"></div>', top=450),
]
d = os.path.join(R, "2026-11-18-reel-flores-y-once"); os.makedirs(d, exist_ok=True)
open(os.path.join(d, "diseno.html"), "w").write(HEAD_W + '<body>\n<div id="stage">\n' + "\n".join(s) + "\n" +
                                                end_white(5 * T, "Reponé stock <em>sin viajar</em>", 0))
print("2026-11-18-reel-flores-y-once")

# ---------------- Reel domingo 22: "Cada paquete cuenta una historia" (estilo foto completa animado) ----------------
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
.endq{position:absolute;left:0;right:0;text-align:center}
.endq .trae{font-size:58px;font-weight:800;color:#02462D}
</style></head><body>
<div id="stage">
"""
def fscene(i, a, b, photo, h1, h3=None, box=None, top=300, shade=0.42, pos="50% 0%"):
    out = (f'<div class="scene" id="s{i}" data-start="{a}" data-end="{b}" data-nologo>'
           f'<img class="bg" src="../../fotos/{photo}" style="object-position:{pos}">'
           f'<div class="fs" style="background:linear-gradient(180deg,rgba(10,30,50,{shade}),rgba(10,30,50,{shade*.45:.2f}) 60%,transparent)"></div>'
           f'<div class="fc" style="top:{top}px"><h1 data-in="0.15">{h1}</h1>')
    if h3: out += f'<h3 data-in="0.45">{h3}</h3>'
    if box: out += f'<div data-in="0.75"><div class="ln"></div><div class="bx">{box}</div></div>'
    return out + '</div></div>'

T = 3.4
s = [
 fscene(0, 0.0, T, V + "scania-cruzando-el-desierto.jpg", "Cada paquete<br>cuenta una<br>historia", top=260),
 fscene(1, T, 2 * T, V + "caja-de-envio-lancarg-en-estudio-verde.jpg", "Un regalo", "que tiene que llegar a tiempo", top=260, shade=0.25),
 fscene(2, 2 * T, 3 * T, V + "interior-deposito-bsas-con-cajas-a-la-izquierda-y-pallets-a-la-derecha.jpg", "La mercadería", "que repone un local", top=260, shade=IN),
 fscene(3, 3 * T, 4 * T, V + "interior-deposito-bsas-con-mucha-mercaderia.jpg", "El pedido", "que espera un cliente", top=260, shade=IN),
 fscene(4, 4 * T, 5 * T, V + "3-camiones-lancarg-bajo-cielo-azul.jpg", "Por eso<br>cuidamos<br>cada uno", "de inicio a destino", "Desde 1957", top=200),
]
a = 5 * T
fin = (f'<div class="scene end white" id="fin" data-start="{a}" data-end="{a + 5.35:.2f}" data-nologo>'
       f'<div class="endq" style="top:380px" data-in="0.15"><h2 style="margin:0">¿Querés <em>tranquilidad</em>?</h2></div>'
       f'<div class="endq" style="top:520px" data-in="0.55"><div class="trae">Transportá tu mercadería con</div></div>'
       f'<div class="endq" style="top:1110px" data-in="2.0"><div class="pill" style="margin:0"><span style="font-size:60px">📲</span>'
       f'<span>Cotizá por WhatsApp<small>264 454-3612</small></span></div></div></div></div>\n'
       f'<script>window.OVERLAY = [{{src: "../../marca/logo-lancarg-animado-horizontal.mp4", start: {a + 0.35:.2f}, x: 0, y: 715, w: 1080, crop: "1920:520:0:270"}}];</script>\n'
       '<script src="../../plantillas/motion.js"></script>\n</body></html>')
d = os.path.join(R, "2026-11-22-reel-cada-paquete"); os.makedirs(d, exist_ok=True)
open(os.path.join(d, "diseno.html"), "w").write(CSS_F + "\n".join(s) + "\n" + fin)
print("2026-11-22-reel-cada-paquete")
