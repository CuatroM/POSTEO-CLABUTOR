"""Historias — Combos de verano FEMA: gazebo + 2 reposeras (diseño 1) y + conservadora + kit asador (diseño 2).
Una historia de producto por combo (sin barras). Stock verificado en BaseLinker al 23/12.
Precio del combo = [gazebo (costo + 35 % + envío) + 2 reposeras (costo + 35 %) + envío de 1 reposera
(+ conservadora y kit asador a costo + 35 %, sin envío extra, en el diseño 2)] − 10 %, redondeado hacia arriba a $500.
Envío = 10 % del costo, mínimo $20.000. Envío gratis por transporte Credefin.
Fotos: Drive de FEMA (reposeras, kits) y femacba.com.ar (gazebos, conservadora)."""

ID = "historia-combos-gazebo"
FORMATO = "historia"
CINTA = None
RUBRO = ""
TEXTO = ""
ROJO = "#E10600"
NEGRO = "#111111"
DESCUENTO = 0.10

COSTO = {
    "9950050": 78536.99,    # Gazebo FEMA 3x3 hierro (verde / azul)
    "9950052": 108042.59,   # Gazebo FEMA 3x3 hierro verde + 3 laterales
    "9950058": 541514.69,   # Gazebo FEMA 3x3 aluminio verde + 3 laterales
    "69365417": 36521.18,   # Reposera alta aluminio
    "69365425": 51136.21,   # Reposera aluminio 4 posiciones
    "69606743": 139126.28,  # Conservadora 57 L FEMA
    "69606790": 17451.81,   # Kit asador FEMA tenedor-paleta-pinza
}
NOMBRE = {
    "9950050": "Gazebo FEMA 3×3 de hierro",
    "9950052": "Gazebo FEMA 3×3 de hierro + 3 laterales",
    "9950058": "Gazebo FEMA 3×3 de aluminio + 3 laterales",
    "69365417": "2 reposeras altas de aluminio",
    "69365425": "2 reposeras de aluminio 4 posiciones",
    "69606743": "Conservadora FEMA 57 L",
    "69606790": "Kit asador FEMA",
}

# gazebo, reposera, título
COMBOS = [
    ("9950050", "69365417", "Sombra<br><em>para el verano</em>"),
    ("9950052", "69365425", "Listo para<br><em>el verano</em>"),
    ("9950058", "69365425", "Combo<br><em>premium</em>"),
]
EXTRAS = ["69606743", "69606790"]
TITULOS_2 = ["Sombra<br><em>y asado</em>", "Verano<br><em>completo</em>", "Premium<br><em>y completo</em>"]


def venta(sku):
    return COSTO[sku] * 1.35


def envio(sku):
    return max(COSTO[sku] * 0.10, 20000)


def precio_combo(g, gazebo, reposera, extras=()):
    total = venta(gazebo) + envio(gazebo) + 2 * venta(reposera) + envio(reposera) + sum(venta(x) for x in extras)
    return g.redondear(total * (1 - DESCUENTO))


def pesos(n):
    return "$" + f"{round(n):,}".replace(",", ".")


def img(sku, estilo):
    return f'<img src="../../productos/recortes/{sku}.png" style="position:absolute;{estilo};object-fit:contain">'


def placa(g, gazebo, reposera, titulo, extras=()):
    items = [gazebo, reposera] + list(extras)
    lista = " + ".join(NOMBRE[x] for x in items)
    skus = " · ".join(items)
    composicion = img(gazebo, "left:50%;top:0;transform:translateX(-50%);max-width:92%;max-height:520px")
    composicion += img(reposera, "left:0;bottom:0;max-width:30%;max-height:300px")
    composicion += img(reposera, "right:0;bottom:0;max-width:30%;max-height:300px;transform:scaleX(-1)")
    if extras:
        composicion += img("69606743", "left:31%;bottom:0;max-width:22%;max-height:230px")
        composicion += img("69606790", "left:54%;bottom:0;max-width:15%;max-height:250px")
    return g.MARCA_PRODUCTO + f'''
<div class="pildora"><i></i>COMBO VERANO</div>
<h1 style="font-size:{"92" if extras else "96"}px;margin-top:20px;white-space:nowrap">{titulo}</h1>
<div style="position:relative;height:{"660" if extras else "640"}px;margin-top:18px;border-top:3px solid {NEGRO}">
  {composicion}
  <div style="position:absolute;top:22px;right:0;width:200px;height:200px;border-radius:50%;background:{ROJO};color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;transform:rotate(-8deg);box-shadow:0 8px 0 rgba(0,0,0,.12);z-index:3">
    <b style="font-family:Titular;font-weight:900;font-size:68px;letter-spacing:-3px;line-height:.9">10%</b>
    <span style="font-family:Titular;font-weight:900;font-size:26px;letter-spacing:3px">OFF</span>
    <span style="font-family:Titular;font-weight:700;font-size:20px;letter-spacing:2px">POR EL COMBO</span>
  </div>
</div>
<div style="font-family:Titular;font-weight:700;font-size:30px;line-height:1.15;margin-top:16px">{lista}</div>
<div style="font-weight:700;font-size:20px;letter-spacing:2px;color:#8A8A8A;margin-top:6px">SKU {skus}</div>
<div style="font-family:Titular;font-weight:900;font-size:118px;letter-spacing:-4px;line-height:1;color:{ROJO};margin-top:8px">{pesos(precio_combo(g, gazebo, reposera, extras))}</div>
<div style="display:inline-block;background:{NEGRO};color:#fff;font-family:Titular;font-weight:900;font-size:24px;letter-spacing:2px;padding:10px 16px;margin-top:10px">ENVÍO GRATIS POR TRANSPORTE CREDEFIN</div>
'''


def placas(g):
    diseno1 = [("blanca colores-marca", placa(g, gz, rp, t)) for gz, rp, t in COMBOS]
    diseno2 = [("blanca colores-marca", placa(g, gz, rp, t2, EXTRAS)) for (gz, rp, _), t2 in zip(COMBOS, TITULOS_2)]
    return diseno1 + diseno2
