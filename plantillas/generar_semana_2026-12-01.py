"""Semana 1-7 dic 2026 (tarea automática del lunes 30/11). Estilo "foto completa" predominante.
Genera historias, reels (2/12 y 6/12), post del viernes 4 y carrusel del lunes 7.
Uso: python3 -I plantillas/generar_semana_2026-12-01.py  y después render.py / render_video.py en cada carpeta."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import estilo_foto as EF
from reel_foto import CSS_F, fscene, fin
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "publicaciones")
V = "vertical/"
IN = 0.62


def cta(tel, label="Llamadas y WhatsApp"):
    return f'<div class="cta"><small>{label}</small>{tel}</div>'


def full(photo, y, h=None):
    """Foto horizontal completa (sin recortar camiones ni personas) sobre la misma foto desenfocada."""
    return (f'<img src="../../fotos/{photo}" style="position:absolute;inset:-60px;width:calc(100% + 120px);height:calc(100% + 120px);'
            f'object-fit:cover;filter:blur(38px) brightness(.72);z-index:0">'
            f'<img src="../../fotos/{photo}" style="position:absolute;left:0;top:{y}px;width:1080px;z-index:0;'
            f'-webkit-mask-image:linear-gradient(180deg,transparent 0,#000 10%,#000 90%,transparent);mask-image:linear-gradient(180deg,transparent 0,#000 10%,#000 90%,transparent)">'
            '<style>.c,.cta{z-index:2}</style>')


def story_full(photo, y, h1, h2=None, box=None, **kw):
    s = EF.foto("story", photo, h1, h2, box, extra=full(photo, y), **kw)
    return s.replace('class="photo"', 'class="photo" style="display:none"', 1)


chat = ('<div style="position:absolute;left:70px;right:70px;top:820px;z-index:2">'
        '<div style="background:#fff;border-radius:28px 28px 28px 6px;padding:26px 32px;font-size:38px;color:#1b1b1b;'
        'box-shadow:0 12px 30px rgba(0,0,0,.25);max-width:760px">Hola, quiero cotizar un envío de Buenos Aires a San Juan 📦</div>'
        '<div style="background:#d9fdd3;border-radius:28px 28px 6px 28px;padding:26px 32px;font-size:38px;color:#1b1b1b;'
        'box-shadow:0 12px 30px rgba(0,0,0,.25);max-width:700px;margin:26px 0 0 auto">¡Hola! Contanos qué enviás y te asesoramos 🚛</div></div>')

piezas = {
 "2026-12-01-historia-foto": [
  EF.foto("story", V + "camion-visto-de-atras-a-adelante.jpg", "Arrancó<br>diciembre", "Anticipá tus envíos<br>de fin de año",
          "Camiones todos los días", top=170, h1_size=140, box_size=46),
 ],
 "2026-12-02-historias-foto": [
  EF.foto("story", V + "camion-scania-lancarg-en-muelle-logistico.jpg", "Tu paquete<br>en buenas<br>manos", "Desde que lo recibimos<br>hasta que llega a destino",
          top=110, h1_size=120, h2_size=50),
  EF.foto("story", "interior-deposito-bsas-con-mucha-mercaderia-variada.jpg", "¿Comprás en<br>Flores u Once?", "Lo llevamos a San Juan<br>y Mendoza",
          "Reponé stock sin viajar", top=200, h1_size=116, box_size=46, shade=0.7),
 ],
 "2026-12-03-historia-foto": [
  EF.foto("story", V + "camion-scania-lancarg-bajo-un-cielo-azul.jpg", "Retiramos<br>tu paquete", "en tu casa o en tu negocio",
          "Coordinalo por WhatsApp", top=170, h1_size=130, box_size=46),
 ],
 "2026-12-04-historias-foto": [
  EF.foto("story", V + "3-camiones-lancarg-bajo-cielo-azul.jpg", "Llevamos lo<br>que necesitás,", "hasta donde lo necesitás",
          "Buenos Aires ↔ San Juan y Mendoza", top=170, h1_size=116, box_size=40),
  story_full("muestrario-de-cajas-con-el-logo-transportes-lancarg.jpg", 1000, "Cuidamos<br>tu paquete<br>como si fuera<br>nuestro",
             box="Cada traslado exige cuidado", top=150, h1_size=116, box_size=42, shade=0.3),
 ],
 "2026-12-05-historia-foto": [
  EF.foto("story", "planchada-descarga-deposito-sj.jpg", "Empresa<br>familiar<br>sanjuanina", "con trato directo",
          "Desde 1957", top=170, h1_size=136, box_size=52, shade=0.7, pos="50% 50%"),
 ],
 "2026-12-06-historias-foto": [
  story_full("scania-blanca-cruzando-el-desierto-al-atardecer.jpg", 1050, "Feliz<br>domingo", "Gracias por elegirnos<br>para tus envíos",
             "De inicio a destino", top=200, h1_size=150, shade=0.25),
  EF.foto("story", V + "caja-de-envio-lancarg-en-estudio-verde.jpg", "Tardaste más<br>en leer esto", "que en mandar<br>tu paquete",
          top=200, h1_size=112, shade=0.2),
 ],
 "2026-12-07-historias-foto": [
  EF.foto("story", V + "deposito-buenos-aires-ordenado.jpg", "Nuestra<br>infraestructura", "al servicio de tus envíos",
          "Depósitos propios en<br>San Juan y Buenos Aires", top=170, h1_size=106, box_size=42, shade=0.7),
  EF.foto("story", V + "interior-deposito-bsas-con-mucha-mercaderia.jpg", "¿Tu local<br>está en<br>Mendoza?", "Reponé stock<br>desde Buenos Aires",
          "Camiones todos los días", top=170, h1_size=130, box_size=46, shade=0.7, cta=False,
          extra=cta("261 240-6204", "Mendoza · WhatsApp")),
 ],
 # ---- post del viernes 4 ----
 "2026-12-04-post-fiestas": [
  EF.foto("feed", "camion-scania-lancarg-en-el-playon-unerquicklich.jpg", "Llegan<br>las fiestas", "Reponé stock desde Buenos Aires",
          "Camiones todos los días", top=30, h1_size=104, h2_size=46, box_size=38, pos="50% 0%",
          extra="<style>.line{margin:20px auto 18px!important;width:220px!important}</style>"),
 ],
 # ---- carrusel del lunes 7: cómo cotizar ----
 "2026-12-07-carrusel-como-cotizar": [
  EF.foto("feed", "camion-scania-lancarg-bajo-cielo-azul.jpg", "¿Cómo cotizar<br>tu envío?", "En 3 pasos, por WhatsApp",
          "Un solo paquete también viaja", top=70, h1_size=112, box_size=44, pos="50% 0%", cta=False),
  EF.foto("feed", "chica-respondiendo-whatsapp.jpg", "1. Escribinos", "por WhatsApp", top=110, h1_size=112, pos="50% 40%", shade=0.65, extra=chat),
  EF.foto("feed", "deposito-bsas-con-paquetes.jpg", "2. Contanos<br>qué enviás", "Origen, destino, medidas<br>y peso aproximado",
          "Te asesoramos y te pasamos la tarifa", top=90, h1_size=112, h2_size=50, box_size=38, pos="50% 50%", shade=0.85),
  EF.foto("feed", "interior-deposito-sj-con-mercaderia-y-operario-manejando-forklif-camion-afuera.jpg", "3. Coordinamos", "Lo dejás en nuestras sucursales<br>o lo retiramos",
          "Camiones todos los días", top=90, h1_size=104, h2_size=46, box_size=42, pos="50% 55%", shade=0.72),
  EF.foto("feed", V + "camion-en-deposito-bsas.jpg", "Cotizá tu<br>envío hoy", "Escribinos por WhatsApp",
          "Transportá tu mercadería con Lancarg", top=60, h1_size=118, box_size=40, pos="50% 40%"),
 ],
}

for carpeta, slides in piezas.items():
    d = os.path.join(R, carpeta); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "diseno.html"), "w").write(EF.page(slides))
    print(carpeta)

# ---------------- Reels ----------------
# Miércoles 2: Detrás de cada envío
T = 3.3
s = [
 fscene(0, 0.0, T, "camion-lancarg-en-muelle-logistico.jpg", "Detrás de<br>cada envío", "hay un recorrido cuidado", top=200, shade=0.3, full=1100),
 fscene(1, T, 2 * T, "planchada-con-mercaderia.jpg", "Lo<br>recibimos", "en la sucursal o lo retiramos", top=220, shade=IN, pos="50% 50%"),
 fscene(2, 2 * T, 3 * T, "interior-deposito-bsas-con-cajas-a-la-izquierda-y-pallets-a-la-derecha.jpg", "Lo<br>preparamos", "para viajar seguro", top=220, shade=0.3, full=1080),
 fscene(3, 3 * T, 4 * T, "autoelevador-descargando-camion-con-empleados.jpg", "Lo<br>cargamos", "en nuestra moderna flota", top=220, shade=0.3, full=1080),
 fscene(4, 4 * T, 5 * T, V + "scania-cruzando-el-desierto.jpg", "Sale a<br>la ruta", "Buenos Aires ↔ San Juan<br>y Mendoza", top=200),
 fscene(5, 5 * T, 6 * T, "deposito-bsas.jpg", "Llega a<br>destino", box="Lo retirás o te lo llevamos", top=1150, shade=0.0, pos="50% 50%"),
]
# la última escena tiene el cartel "San Juan" arriba: el texto va abajo con sombra
s[-1] = s[-1].replace('<div class="fc"', '<div style="position:absolute;left:0;right:0;bottom:0;height:900px;background:linear-gradient(0deg,rgba(0,0,0,.75),transparent)"></div><div class="fc"')
d = os.path.join(R, "2026-12-02-reel-detras-de-cada-envio"); os.makedirs(d, exist_ok=True)
open(os.path.join(d, "diseno.html"), "w").write(CSS_F + "\n".join(s) + "\n" + fin(6 * T, "Así viaja tu <em>paquete</em>"))
print("2026-12-02-reel-detras-de-cada-envio")

# Domingo 6: Preparados para el camino
T = 3.3
s = [
 fscene(0, 0.0, T, "scania-blanca-cruzando-el-desierto-al-atardecer.jpg", "En la ruta<br>siempre aparecen<br>imprevistos", top=220, h1_size=104, shade=0.3, full=1150),
 fscene(1, T, 2 * T, "camion-visto-de-atras-a-adelante.jpg", "Lluvia", "Preparados para el camino", top=260, shade=0.3, full=1050),
 fscene(2, 2 * T, 3 * T, V + "autoelevador-descargando-camion-con-empleados.jpg", "Viento<br>Zonda", "Cuidamos cada carga", top=200),
 fscene(3, 3 * T, 4 * T, "camion-scania-al-atardecer-entre-montanas.jpg", "Nieve en<br>la ruta", "Resolvemos los imprevistos", top=200),
 fscene(4, 4 * T, 5 * T, "camion-en-deposito-bsas.jpg", "Cuidar<br>la flota", "es cuidar tu envío", top=240, shade=0.3, full=1080),
 fscene(5, 5 * T, 6 * T, V + "camion-frente-izquierdo.jpg", "Una<br>preocupación<br>menos", box="Eso es un buen transporte", top=180, h1_size=112),
]
d = os.path.join(R, "2026-12-06-reel-preparados-para-el-camino"); os.makedirs(d, exist_ok=True)
open(os.path.join(d, "diseno.html"), "w").write(CSS_F + "\n".join(s) + "\n" + fin(6 * T, "Seguimos en <em>la ruta</em>"))
print("2026-12-06-reel-preparados-para-el-camino")
