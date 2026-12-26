"""Historias — Tanques de combustible FEMA con kit surtidor, con precio.
Portada informativa (con barras) + 3 historias de producto (sin barras). Stock verificado en BaseLinker al 26/12.
Precio = costo + 35 % + envío (10 % del costo, mín. $20.000), redondeado hacia arriba a $500; envío gratis por transporte Credefin.
Fotos: Drive de FEMA (100 L y 600 L) y femacba.com.ar (950 L)."""

ID = "historia-tanques-combustible"
FORMATO = "historia"
CINTA = None
RUBRO = ""
TEXTO = ""
ROJO = "#E10600"
NEGRO = "#111111"

# sku, foto, nombre, características, costo, título, uso
TANQUES = [
    ("69320100", "69320100", "Tanque de combustible 100 L con surtidor",
     ["Bomba de 40 L/min para uso continuo", "Manguera de 4 m de 3/4\" y pistola", "Cable de 4 m con pinzas para batería"],
     794083.39, "Compacto<br><em>y portátil</em>", "Para la camioneta, el campo y la obra."),
    ("69320600-EF", "69320600-EF", "Tanque 600 L con kit surtidor y filtro",
     ["Bomba de 40 L/min con filtro", "Manguera de 4 m de 3/4\" y pistola", "Cable de 4 m con pinzas para batería"],
     2512089.76, "Más reserva,<br><em>con filtro</em>", "Para abastecer maquinaria y flotas."),
    ("69320950", "69320950", "Tanque de combustible 950 L con surtidor",
     ["Bomba de 40 L/min", "Manguera de 4 m de 3/4\" y pistola", "Cable de 4 m con pinzas para batería"],
     3761447.63, "Gran<br><em>capacidad</em>", "Para el campo y las obras grandes."),
]


def pesos(n):
    return "$" + f"{round(n):,}".replace(",", ".")


def foto(archivo, estilo):
    return f'<img src="../../productos/recortes/{archivo}.png" style="{estilo};object-fit:contain">'


def placa(g, sku, archivo, nombre, rasgos, costo, titulo, uso):
    puntos = "".join(f'<div style="display:flex;gap:16px;align-items:center;padding:6px 0"><span style="width:14px;height:14px;background:{ROJO};flex:none"></span>'
                     f'<span style="font-weight:600;font-size:28px">{r}</span></div>' for r in rasgos)
    return g.MARCA_PRODUCTO + f'''
<div class="pildora"><i></i>COMBUSTIBLE</div>
<h1 style="font-size:100px;margin-top:20px;white-space:nowrap">{titulo}</h1>
<p class="bajada" style="font-size:34px;margin-top:12px">{uso}</p>
<div style="position:relative;height:520px;margin-top:16px;border-top:3px solid {NEGRO};display:flex;align-items:center;justify-content:center">
  {foto(archivo, "max-width:92%;max-height:490px")}
  <div style="position:absolute;top:16px;left:0;color:{NEGRO};font-family:Titular;font-weight:700;font-size:24px;letter-spacing:2px">SKU {sku}</div>
</div>
<div style="font-family:Titular;font-weight:900;font-size:36px;line-height:1.08;margin-top:8px">{nombre}</div>
<div style="margin-top:6px">{puntos}</div>
<div style="font-family:Titular;font-weight:900;font-size:118px;letter-spacing:-4px;line-height:1;color:{ROJO};margin-top:6px">{pesos(g.precio_envio_gratis(costo))}</div>
<div style="display:inline-block;background:{NEGRO};color:#fff;font-family:Titular;font-weight:900;font-size:24px;letter-spacing:2px;padding:10px 16px;margin-top:8px">ENVÍO GRATIS POR TRANSPORTE CREDEFIN</div>
'''


def placas(g):
    portada = f'''
<div class="pildora"><i></i>CAMPO · OBRA · FLOTA</div>
<h1 style="font-size:100px;margin-top:24px;white-space:nowrap">Combustible<br><em>donde lo<br>necesitás</em></h1>
<p class="bajada" style="font-size:38px">Tanques FEMA con <b>kit surtidor completo:</b><br>bomba, manguera y pistola.</p>
<div style="display:flex;align-items:flex-end;justify-content:space-between;height:480px;margin-top:24px;border-top:3px solid {NEGRO};padding-top:20px">
  {foto("69320100", "max-width:30%;max-height:300px")}{foto("69320600-EF", "max-width:34%;max-height:430px")}{foto("69320950", "max-width:34%;max-height:520px")}
</div>
<div style="position:absolute;left:0;right:0;bottom:0;background:{ROJO};color:#fff;padding:22px 30px;font-family:Titular;font-weight:900;font-size:34px;letter-spacing:1px;white-space:nowrap">
  ENVÍO GRATIS POR TRANSPORTE CREDEFIN</div>
'''
    return [("blanca colores-marca", portada)] + [("blanca colores-marca", placa(g, *t)) for t in TANQUES]
