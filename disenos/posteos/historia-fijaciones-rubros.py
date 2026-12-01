"""Historias — Fijaciones por rubro (contenido tal cual MARKETING PRODUCTOS CONTENIDO).
6 historias informativas (con barras), colores Clabutor. Ningún producto se repite entre historias.
Fotos de producto con stock en clabutor.com.ar (autoperforantes Tel, tacos Fischer SX).
Bulones, tuercas, arandelas, varillas roscadas, tarugos y anclajes: están en la web con stock pero sin foto ->
fotos genéricas de Wikimedia Commons con licencia libre (dominio público / CC0):
BULON-1 "Hex head bolt", TUERCA-1 "Nut-hardware", ARANDELA-2 "Belleville washer with rubber back",
VARILLA-1 "Stud bolt 1", TARUGO-4 "S-Plug 8mm", TARUGO-1 "Металлический дюбель и дюбель-гвоздь" (CC0)."""

import importlib.util
from pathlib import Path

ID = "historia-fijaciones-rubros"
FORMATO = "historia"
CINTA = None
RUBRO = ""
TEXTO = """
¿Tu trabajo necesita fijaciones? 🔩
En Clabutor abastecemos a carpinterías, fábricas de muebles, metalúrgicas, herrerías, constructoras, instaladores y talleres con bulones, tornillos y elementos de fijación.
Precios por cantidad para empresas, fabricantes y profesionales.
📲 WhatsApp 351 227 2419
📍 Domingo F. Sarmiento 365 - Córdoba
#Fijaciones #Bulones #Tornillos #Carpintería #Metalúrgica #Construcción #Córdoba #Clabutor
"""
ROJO = "#E10600"
NEGRO = "#111111"

_spec = importlib.util.spec_from_file_location("fij", Path(__file__).with_name("historia-fijaciones.py"))
f = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(f)


def prod(sku, nombre):
    """Producto recortado (clabutor.com.ar) sobre blanco."""
    return (f'<div style="display:flex;flex-direction:column;border:3px solid #E4E4E4;min-height:0">'
            f'<div style="flex:1;min-height:0;display:flex;align-items:center;justify-content:center;padding:16px">'
            f'<img src="../../productos/recortes/{sku}.png" style="max-width:100%;max-height:100%;object-fit:contain"></div>'
            f'<div style="background:{NEGRO};color:#fff;font-family:Titular;font-weight:900;font-size:26px;padding:12px 16px">{nombre}</div></div>')


def foto(archivo, nombre, pos="center"):
    """Foto genérica (Commons) recortada al recuadro."""
    return (f'<div style="display:flex;flex-direction:column;border:3px solid #E4E4E4;min-height:0">'
            f'<div style="flex:1;min-height:0;overflow:hidden"><img src="../../productos/{archivo}" '
            f'style="width:100%;height:100%;object-fit:cover;object-position:{pos};display:block"></div>'
            f'<div style="background:{NEGRO};color:#fff;font-family:Titular;font-weight:900;font-size:26px;padding:12px 16px">{nombre}</div></div>')


def grilla(*celdas, alto=720, filas=2):
    return (f'<div style="display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat({filas},1fr);gap:16px;'
            f'height:{alto}px;margin-top:30px">' + "".join(celdas) + '</div>')


def rubro(pildora, titulo, texto, celdas, tam=96, alto=720):
    return f'''
<div class="pildora"><i></i>{pildora}</div>
<h1 style="font-size:{tam}px;margin-top:24px;white-space:nowrap">{titulo}</h1>
<p class="bajada" style="font-size:36px;margin-top:18px">{texto}</p>
{grilla(*celdas, alto=alto)}
'''


def placas(g):
    h1 = f'''
<div class="pildora"><i></i>FIJACIONES</div>
<h1 style="font-size:104px;margin-top:24px;white-space:nowrap">¿Qué fijación<br>necesita<br><em>tu trabajo?</em></h1>
<p class="bajada" style="font-size:38px">Tenemos <b>bulones, tornillos y elementos<br>de fijación</b> para cada rubro.</p>
<div style="display:flex;align-items:flex-end;justify-content:space-between;gap:20px;height:520px;margin-top:30px;border-top:3px solid {NEGRO};padding-top:20px">
  <img src="../../productos/recortes/14108012TEL.png" style="max-width:56%;max-height:100%;object-fit:contain">
  <img src="../../productos/recortes/104070008.png" style="max-width:40%;max-height:60%;object-fit:contain;margin-bottom:40px">
</div>
'''
    h2 = rubro("CARPINTERÍAS", "Para carpinterías<br><em>y fábricas<br>de muebles</em>",
               "<b>Tornillos para madera y aglomerado, tarugos</b> y fijaciones para producir sin frenar.",
               [prod("14614050PC", "Tel Madera P17"), prod("14706025TELEST", "Tel Dry punta aguja"),
                foto("TARUGO-4.jpg", "Tarugos"), prod("104070006", "Tacos Fischer SX 6")], tam=86, alto=660)
    h3 = rubro("METALÚRGICAS", "Para metalúrgicas<br><em>y herrerías</em>",
               "<b>Bulones, tuercas, arandelas y varillas roscadas</b> para estructuras, portones y montajes.",
               [foto("BULON-1.jpg", "Bulones"), foto("TUERCA-1.jpg", "Tuercas"),
                foto("ARANDELA-2.jpg", "Arandelas", "70% 60%"), foto("VARILLA-1.jpg", "Varillas roscadas")], tam=80, alto=780)
    h4 = rubro("CONSTRUCCIÓN", "Para constructoras<br><em>e instaladores</em>",
               "<b>Anclajes y fijaciones</b> para obras, estructuras, cielorrasos e instalaciones.",
               [foto("TARUGO-1.jpg", "Anclajes"), prod("104070010", "Tacos Fischer SX 10"),
                prod("104070012", "Tacos Fischer SX 12"), prod("14614050", "Tel hexagonal punta mecha")], tam=78, alto=780)
    h5 = rubro("MANTENIMIENTO", "Para talleres<br><em>y mantenimiento<br>industrial</em>",
               "<b>Fijaciones de repuesto siempre a mano</b> para que la planta no se detenga.",
               [prod("15108032TELEST", "Tel Alas"), prod("14110025TELEST", "Tel Dry punta mecha"),
                prod("104070005", "Tacos Fischer SX 5"), prod("14706025TEL", "Tel Dry caja x 10.000")], tam=92, alto=680)
    h6 = f'''
<div class="pildora"><i></i>CONTACTO</div>
<h1 style="font-size:104px;margin-top:24px;white-space:nowrap">Tu proveedor<br><em>de fijaciones</em></h1>
<p class="bajada" style="font-size:38px">Precios por cantidad para <b>empresas,<br>fabricantes y profesionales.</b></p>
<div style="display:flex;gap:20px;align-items:center;margin-top:36px">
  <div style="flex:1">
    <div style="font-family:Titular;font-weight:900;font-size:40px">Escribinos por WhatsApp</div>
    <div style="display:flex;align-items:center;gap:16px;margin-top:10px">{f.wa(62)}<span style="font-family:Titular;font-weight:900;font-size:80px;letter-spacing:-2px;color:{ROJO}">351 227 2419</span></div>
    <div style="margin-top:18px;border-top:3px solid #E4E4E4">
      <div style="padding:12px 0;border-bottom:3px solid #E4E4E4"><span style="font-weight:700;font-size:22px;letter-spacing:3px;color:#777">CASA CENTRAL</span><br><span style="font-weight:600;font-size:30px">Domingo F. Sarmiento 365 - Córdoba</span></div>
      <div style="padding:12px 0"><span style="font-weight:700;font-size:22px;letter-spacing:3px;color:#777">SUCURSAL</span><br><span style="font-weight:600;font-size:30px">Blvd. de los Alemanes 5310 - Córdoba</span></div>
    </div>
  </div>
</div>
<div style="display:flex;justify-content:center;height:300px;margin-top:20px"><img src="../../productos/recortes/14610019T1.png" style="max-height:100%;max-width:70%;object-fit:contain"></div>
'''
    return [("blanca colores-marca", p) for p in (h1, h2, h3, h4, h5, h6)]
