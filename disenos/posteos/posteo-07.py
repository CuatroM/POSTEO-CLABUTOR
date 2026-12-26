"""Posteo 7 — "Equipá tu taller automotor" (muro, carrusel de 9 placas). Contenido tal cual MARKETING PRODUCTOS
CONTENIDO + compresor DUCA PRO 120 L y herramientas manuales Vanguard (pedido del cliente). Sin precios.
Stock verificado en BaseLinker al 26/12. Fotos: Drive de FEMA (prensa: femacba.com.ar)."""

ID = "posteo-07-taller-automotor"
RUBRO = "Taller automotor"
ROJO = "#E10600"
NEGRO = "#111111"

TEXTO = """
Equipá tu taller automotor 🔧🚗
Elevadores, prensas, criques, balanceadoras, cargadores, compresores y herramientas de mano para trabajar rápido y seguro.

• Elevador DUCA 2 columnas 4000 kg
• Crique carro 3 t super bajo
• Prensa hidráulica 10 t (también 30 t doble bomba)
• Balanceadora de cubierta DUCA
• Cargador de batería DUCA
• Compresor DUCA PRO 3 HP 120 L
• Herramientas de mano Vanguard

Consultanos por el equipo que necesitás.
📲 WhatsApp 351 227 2419
📍 Domingo F. Sarmiento 365 - Córdoba
📍 Blvd. de los Alemanes 5310 - Córdoba

#clabutor #cordoba #tallermecanico #tallerautomotor #fema #duca #vanguard #herramientas
"""


def wa(tam=60):
    return (f'<svg width="{tam}" height="{tam}" viewBox="0 0 32 32"><circle cx="16" cy="16" r="16" fill="#25D366"/>'
            f'<path d="M9 23l1.2-3.6A7.5 7.5 0 1 1 13 22Z" fill="none" stroke="#fff" stroke-width="2" stroke-linejoin="round"/></svg>')


def foto(sku, estilo):
    return f'<img src="../../productos/recortes/{sku}.png" style="{estilo};object-fit:contain">'


# volanta, título, sku(s), uso, ficha, frase, extra
PRODUCTOS = [
    ("Elevador de autos", "Elevador DUCA<br><em>2 columnas</em>", ["69503240"],
     "Para levantar autos y camionetas y trabajar debajo con comodidad.",
     ["Capacidad de 4000 kg, motor de 1 HP a 220 V", "Máxima altura de elevación de 1930 mm", "Sube y baja en 50 segundos"],
     "Más autos por día, más comodidad para tu equipo.", ""),
    ("Crique carro", "Crique carro 3 t<br><em>super bajo</em>", ["69503892"],
     "Para levantar autos de perfil bajo y trabajar en el piso del taller.",
     ["Capacidad de 3 toneladas", "Altura mínima de 75 mm y máxima de 505 mm"],
     "Llega donde otros criques no entran.", ""),
    ("Prensa hidráulica", "Prensa hidráulica<br><em>2 columnas</em>", ["69504157"],
     "Para calzar y extraer rulemanes, bujes y piezas con fuerza controlada.",
     ["10 toneladas y 2 columnas", "Abertura de 900 mm y mínima de 145 mm"],
     "Fuerza y precisión para los trabajos que más exigen.", "También disponible en 30 t con doble bomba."),
    ("Balanceadora", "Balanceadora de<br><em>cubierta DUCA</em>", ["69503430"],
     "Para balancear ruedas de autos y camionetas y evitar vibraciones.",
     ["Potencia de 0,25 kW, ciclo de 7 segundos", "Llantas de 12\" a 24\"", "Neumáticos de hasta 70 kg"],
     "Ruedas perfectas, clientes que vuelven.", ""),
    ("Cargador de batería", "Cargador de<br><em>batería DUCA</em>", ["69381380"],
     "Para cargar baterías de autos y camionetas en el taller.",
     ["Liviano y portátil, para baterías de 12 V de 45 a 200 Ah", "Peso de 8 kg"],
     "Batería lista para volver a la calle.", ""),
    ("Compresor", "Compresor DUCA PRO<br><em>3 HP 120 L</em>", ["69370026"],
     "Para alimentar las herramientas neumáticas, inflar y limpiar.",
     ["Motor de 3 HP a 220 V, tanque de 120 L", "Con patas, manómetro y llave de salida esférica"],
     "Aire de sobra para todo el taller.", ""),
    ("Herramientas de mano", "Herramientas<br><em>Vanguard</em>", ["69435610", "69420780", "69354748"],
     "Para el trabajo de todos los días en el taller.",
     ["Juego de 10 pinzas con mango ergonómico", "Kit de 9 llaves combinadas de 8 a 19 mm", "Caja de 8 cajones con doble guía"],
     "Cada herramienta, en su lugar.", ""),
]


def placa_producto(volanta, titulo, skus, uso, ficha, frase, extra):
    if len(skus) == 1:
        fotos = foto(skus[0], "max-width:90%;max-height:100%")
    else:
        fotos = (foto(skus[2], "max-width:46%;max-height:92%") +
                 '<div style="display:flex;flex-direction:column;gap:14px;width:48%;align-items:center">' +
                 foto(skus[0], "max-width:100%;max-height:200px") + foto(skus[1], "max-width:100%;max-height:200px") + '</div>')
    tam = 76 if "PRO" in titulo else 84
    puntos = "".join(f'<div style="display:flex;gap:16px;align-items:center;padding:8px 0"><span style="width:14px;height:14px;background:{ROJO};flex:none"></span>'
                     f'<span style="font-weight:600;font-size:27px;line-height:1.2">{p}</span></div>' for p in ficha)
    extra_html = f'<div style="font-weight:700;font-size:24px;color:{ROJO};margin-top:6px">{extra}</div>' if extra else ""
    return f'''
<div class="volanta">{volanta}</div>
<h1 style="font-size:{tam}px;white-space:nowrap">{titulo}</h1>
<div style="display:flex;align-items:center;justify-content:{"center" if len(skus) == 1 else "space-between"};height:460px;margin-top:16px;width:100%">{fotos}</div>
<div style="font-weight:500;font-size:26px;color:#555;margin-top:12px;width:100%">{uso}</div>
<div style="margin-top:8px;width:100%;border-top:3px solid {NEGRO};padding-top:6px">{puntos}</div>
{extra_html}
<div style="background:{NEGRO};color:#fff;font-family:Titular;font-weight:900;font-size:34px;line-height:1.1;padding:16px 24px;margin-top:14px;width:100%">{frase}</div>
'''


def placas(g):
    portada = f'''
<div class="volanta">Taller automotor</div>
<h1 style="font-size:96px;white-space:nowrap">Equipá tu<br><em>taller automotor</em></h1>
<p class="bajada" style="font-size:32px"><b>Elevadores, prensas, criques, balanceadoras y cargadores FEMA</b><br>para trabajar rápido y seguro.</p>
<div style="position:relative;height:540px;margin-top:24px;width:100%">
  {foto("69503240", "position:absolute;left:0;bottom:0;max-height:520px;max-width:40%")}
  {foto("69504157", "position:absolute;left:36%;bottom:0;max-height:400px;max-width:28%")}
  {foto("69503430", "position:absolute;right:0;bottom:0;max-height:380px;max-width:34%")}
  {foto("69503892", "position:absolute;left:24%;bottom:0;max-height:220px;max-width:30%")}
  {foto("69381380", "position:absolute;right:26%;bottom:0;max-height:150px;max-width:20%")}
</div>
'''
    cierre = f'''
<div class="volanta">Contacto</div>
<h1 style="font-size:84px;white-space:nowrap">Todo para tu<br>taller automotor,<br><em>en un solo lugar</em></h1>
<p class="bajada" style="font-size:36px"><b>Consultanos por el equipo que necesitás.</b></p>
<div style="display:flex;align-items:center;gap:20px;background:{ROJO};color:#fff;padding:18px 26px;margin-top:40px;width:100%">
  {wa(66)}<div><div style="font-family:Titular;font-weight:700;font-size:28px;line-height:1">Escribinos por WhatsApp</div>
  <div style="font-family:Titular;font-weight:900;font-size:64px;letter-spacing:-1px;line-height:1.05">351 227 2419</div></div>
</div>
<div style="width:100%;margin-top:22px">
  <div style="padding:14px 0;border-bottom:3px solid #E4E4E4"><span style="font-weight:700;font-size:22px;letter-spacing:3px;color:#777">CASA CENTRAL</span><br><span style="font-weight:600;font-size:32px">Domingo F. Sarmiento 365 - Córdoba</span></div>
  <div style="padding:14px 0"><span style="font-weight:700;font-size:22px;letter-spacing:3px;color:#777">SUCURSAL</span><br><span style="font-weight:600;font-size:32px">Blvd. de los Alemanes 5310 - Córdoba</span></div>
</div>
'''
    return [("", portada)] + [("", placa_producto(*p)) for p in PRODUCTOS] + [("", cierre)]
