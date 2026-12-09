"""Historias — Ofertas para regalar (diseño de regalo, solo con los productos de "Arrancó el CyberMonday").
Portada informativa (con barras) + 5 historias de producto (sin barras), una por producto.
Colores Clabutor (blanco, rojo y negro) con moño y cinta de regalo.
Precios: Gamma y Salkor = precio de oferta fijado para el CyberMonday (tachado: precio actual en clabutor.com.ar al 01/12).
FEMA (compresor y Stiga) = costo BaseLinker al 01/12 + 35 % + envío (10 %, mín. $20.000), redondeado a $500,
con envío gratis por transporte Credefin. Stock verificado al 01/12."""

ID = "historia-regalos"
FORMATO = "historia"
CINTA = None
RUBRO = ""
TEXTO = """
🎁 Este año, regalá herramientas: el regalo que se usa todo el año.
Ofertas especiales para regalar a quien trabaja con sus manos.

Comprá en clabutor.com.ar o escribinos por WhatsApp 351 227 2419
📍 Domingo F. Sarmiento 365 - Córdoba
📍 Blvd. de los Alemanes 5310 - Córdoba

#Regalos #Navidad #Herramientas #Clabutor #Córdoba
"""
ROJO = "#E10600"
NEGRO = "#111111"

# sku, nombre, precio antes (web) o None, costo FEMA o precio fijo, título, envío gratis
PRODUCTOS = [
    ("G1910KAR", "Amoladora angular en kit 750 W Gamma", 211602, 85500, "Para el que<br><em>arregla todo</em>", False),
    ("G3469ARA", "Soldadora inverter ARC130 Gamma", 451210, 155000, "Para el que<br><em>suelda en casa</em>", False),
    ("601.IE.6200.7", "Soldadora inverter 220 A Salkor", 376490, 260000, "Para el<br><em>soldador pro</em>", False),
    ("69370216", "Compresor FEMA a correa 3 HP 180 L", None, ("costo", 760091.05), "Para el que<br><em>tiene taller</em>", True),
    ("69372106", "Desmalezadora Stiga SB 520 D 52 cc", None, ("costo", 313101.04), "Para el que<br><em>cuida el jardín</em>", True),
]


def pesos(n):
    return "$" + f"{round(n):,}".replace(",", ".")


def mono(tam=220):
    """Moño de regalo rojo."""
    return f'''<svg width="{tam}" height="{int(tam*.62)}" viewBox="0 0 200 124">
  <path d="M100 62 C70 10, 10 6, 14 46 C18 80, 70 74, 100 62Z" fill="{ROJO}"/>
  <path d="M100 62 C130 10, 190 6, 186 46 C182 80, 130 74, 100 62Z" fill="{ROJO}"/>
  <path d="M100 62 C80 30, 40 26, 38 46 C36 64, 76 66, 100 62Z" fill="#B00500"/>
  <path d="M100 62 C120 30, 160 26, 162 46 C164 64, 124 66, 100 62Z" fill="#B00500"/>
  <path d="M96 64 L64 122 L84 116 L92 124 L100 70Z" fill="{ROJO}"/>
  <path d="M104 64 L136 122 L116 116 L108 124 L100 70Z" fill="{ROJO}"/>
  <rect x="86" y="48" width="28" height="28" rx="6" fill="#B00500"/>
</svg>'''


def etiqueta(texto, ang=-8):
    """Tarjetita de regalo colgando."""
    return (f'<div style="display:inline-flex;align-items:center;gap:14px;background:#fff;border:4px solid {NEGRO};'
            f'padding:10px 22px 10px 14px;transform:rotate({ang}deg);font-family:Titular;font-weight:900;font-size:28px;'
            f'letter-spacing:2px;color:{NEGRO};box-shadow:6px 6px 0 {ROJO}">'
            f'<span style="width:16px;height:16px;border-radius:50%;border:4px solid {NEGRO};display:inline-block"></span>{texto}</div>')


def caja_regalo(interior, alto):
    """Panel con cinta roja en cruz y moño arriba (el producto adentro, como un regalo abierto)."""
    return f'''<div style="position:relative;height:{alto}px;margin-top:96px;border:6px solid {ROJO}">
  <div style="position:absolute;left:0;right:0;top:50%;height:26px;margin-top:-13px;background:{ROJO};opacity:.22"></div>
  <div style="position:absolute;top:0;bottom:0;left:50%;width:26px;margin-left:-13px;background:{ROJO};opacity:.22"></div>
  <div style="position:absolute;left:50%;top:-92px;transform:translateX(-50%)">{mono(250)}</div>
  <div style="position:absolute;right:-16px;top:-34px;z-index:2">{etiqueta("PARA VOS", 8)}</div>
  <div style="position:absolute;inset:40px 20px 20px;display:flex;align-items:center;justify-content:center">{interior}</div>
</div>'''


def placa_producto(g, sku, nombre, antes, precio, titulo, envio):
    if isinstance(precio, tuple):
        precio = g.precio_envio_gratis(precio[1])
    foto = f'<img src="../../productos/recortes/{sku}.png" style="max-width:100%;max-height:100%;object-fit:contain">'
    tachado = (f'<span style="font-weight:600;font-size:38px;color:#9A9A9A;text-decoration:line-through;margin-bottom:18px">{pesos(antes)}</span>'
               if antes else "")
    gratis = (f'<div style="display:inline-block;background:{NEGRO};color:#fff;font-family:Titular;font-weight:900;font-size:24px;'
              f'letter-spacing:2px;padding:10px 16px;margin-top:12px">ENVÍO GRATIS POR TRANSPORTE CREDEFIN</div>') if envio else ""
    return g.MARCA_PRODUCTO + f'''
<div class="pildora"><i></i>IDEAL PARA NAVIDAD</div>
<h1 style="font-size:100px;margin-top:22px;white-space:nowrap">{titulo}</h1>
{caja_regalo(foto, 520)}
<div style="font-family:Titular;font-weight:900;font-size:38px;line-height:1.05;margin-top:22px">{g.e(nombre)}</div>
<div style="font-weight:700;font-size:22px;letter-spacing:2px;color:#8A8A8A;margin-top:6px">SKU {g.e(sku)}</div>
<div style="display:flex;align-items:flex-end;gap:24px;margin-top:6px">
  <span style="font-family:Titular;font-weight:900;font-size:120px;letter-spacing:-4px;line-height:1;color:{ROJO}">{pesos(precio)}</span>{tachado}
</div>
{gratis}
'''


def placas(g):
    portada = f'''
<div class="pildora"><i></i>REGALOS</div>
<h1 style="font-size:112px;margin-top:24px;white-space:nowrap">Este año,<br>regalá<br><em>herramientas</em></h1>
<p class="bajada" style="font-size:38px">Ofertas especiales para regalar<br><b>a quien trabaja con sus manos.</b></p>
{caja_regalo('<div style="display:flex;align-items:flex-end;justify-content:center;gap:10px;width:100%;height:100%">'
             '<img src="../../productos/recortes/G1910KAR.png" style="max-width:46%;max-height:90%;object-fit:contain">'
             '<img src="../../productos/recortes/69372106.png" style="max-width:52%;max-height:100%;object-fit:contain"></div>', 420)}
<div style="position:absolute;left:0;right:0;bottom:0;background:{NEGRO};color:#fff;padding:24px 32px;font-family:Titular;font-weight:900;font-size:46px;line-height:1.08">
  El regalo que se usa<br><span style="color:{ROJO}">todo el año.</span></div>
'''
    return [("blanca colores-marca", portada)] + [("blanca colores-marca", placa_producto(g, *p)) for p in PRODUCTOS]
