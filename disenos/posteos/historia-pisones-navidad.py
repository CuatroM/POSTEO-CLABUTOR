"""Historias — Pisones FEMA para Navidad (frases del cliente). Mismo diseño de regalo que historia-regalos.
Portada informativa (con barras) + 3 historias de producto (sin barras), una por pisón.
Pisonadores FEMA con stock en BaseLinker al 14/12 (INVENTARIO COMPLETO FEMA 2026 MATIAS, grupo 65271).
Precio = costo + 35 % + envío (10 % del costo, mín. $20.000), redondeado hacia arriba a $500; envío gratis por transporte Credefin."""

import importlib.util
from pathlib import Path

ID = "historia-pisones-navidad"
FORMATO = "historia"
CINTA = None
RUBRO = ""
TEXTO = """
🎄 Navidad con ofertas en equipos para la construcción.
El regalo que todo constructor quiere: un equipo que rinde.
Equipá tu obra antes de fin de año. Pisones FEMA con envío gratis por transporte Credefin.

Escribinos por WhatsApp 351 227 2419
📍 Domingo F. Sarmiento 365 - Córdoba
📍 Blvd. de los Alemanes 5310 - Córdoba

#Pison #FEMA #Construcción #Navidad #Clabutor #Córdoba
"""
ROJO = "#E10600"
NEGRO = "#111111"

_spec = importlib.util.spec_from_file_location("reg", Path(__file__).with_name("historia-regalos.py"))
r = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(r)

# sku, nombre, característica, costo, título
PISONES = [
    ("69510207", "Pisonador FEMA EC80 4 HP", "Motor OHV 149 cc, doble filtro de aire, servicio pesado", 1491153.3,
     "Compacto<br><em>y rendidor</em>"),
    ("69510211", "Pisonador FEMA GR7H 5,5 HP", "Motor tipo GX160, filtro de aire profesional, placa 300×280 mm", 2166774.61,
     "Más fuerza<br><em>para tu obra</em>"),
    ("69510215", "Pisonador FEMA F-66 3 HP", "Motor GX100, doble filtro de aire, placa 300×280 mm", 3509733.05,
     "El clásico<br><em>de la obra</em>"),
]


def placa_pison(g, sku, nombre, rasgo, costo, titulo):
    foto = f'<img src="../../productos/recortes/{sku}.png" style="max-width:100%;max-height:100%;object-fit:contain">'
    return g.MARCA_PRODUCTO + f'''
<div class="pildora"><i></i>IDEAL PARA NAVIDAD</div>
<h1 style="font-size:100px;margin-top:22px;white-space:nowrap">{titulo}</h1>
{r.caja_regalo(foto, 560)}
<div style="font-family:Titular;font-weight:900;font-size:40px;line-height:1.05;margin-top:22px">{nombre}</div>
<div style="font-weight:600;font-size:24px;color:#555;margin-top:6px">{rasgo}</div>
<div style="font-weight:700;font-size:22px;letter-spacing:2px;color:#8A8A8A;margin-top:4px">SKU {sku}</div>
<div style="font-family:Titular;font-weight:900;font-size:116px;letter-spacing:-4px;line-height:1;color:{ROJO};margin-top:6px">{r.pesos(g.precio_envio_gratis(costo))}</div>
<div style="display:inline-block;background:{NEGRO};color:#fff;font-family:Titular;font-weight:900;font-size:24px;letter-spacing:2px;padding:10px 16px;margin-top:10px">ENVÍO GRATIS POR TRANSPORTE CREDEFIN</div>
'''


def placas(g):
    portada = f'''
<div class="pildora"><i></i>CONSTRUCCIÓN</div>
<h1 style="font-size:96px;margin-top:24px;white-space:nowrap">Navidad con<br>ofertas en<br>equipos para<br><em>la construcción</em></h1>
<p class="bajada" style="font-size:38px">El regalo que todo constructor quiere:<br><b>un equipo que rinde.</b></p>
{r.caja_regalo('<img src="../../productos/recortes/69510215.png" style="max-width:100%;max-height:100%;object-fit:contain">', 380)}
<div style="position:absolute;left:0;right:0;bottom:0;background:{NEGRO};color:#fff;padding:24px 32px;font-family:Titular;font-weight:900;font-size:46px;line-height:1.08">
  Equipá tu obra<br><span style="color:{ROJO}">antes de fin de año.</span></div>
'''
    return [("blanca colores-marca", portada)] + [("blanca colores-marca", placa_pison(g, *p)) for p in PISONES]
