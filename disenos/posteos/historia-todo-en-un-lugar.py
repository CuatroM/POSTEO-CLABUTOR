"""Historia informativa — Todo lo que necesitás para trabajar (contenido tal cual MARKETING PRODUCTOS CONTENIDO).
Una sola placa, colores Clabutor. Mix de productos con foto: caja Tel Dry x 10.000 (fijaciones), amoladora Gamma
(taller), taladro Bosch GSB 450 RE (obra), desmalezadora Stiga (campo), compresor DUCA Silen 6 L (hogar)."""

import importlib.util
from pathlib import Path

ID = "historia-todo-en-un-lugar"
FORMATO = "historia"
CINTA = None
RUBRO = ""
TEXTO = ""
ROJO = "#E10600"
NEGRO = "#111111"

_spec = importlib.util.spec_from_file_location("fij", Path(__file__).with_name("historia-fijaciones.py"))
f = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(f)


def img(sku, estilo):
    return f'<img src="../../productos/recortes/{sku}.png" style="{estilo};object-fit:contain">'


def placas(g):
    filas = "".join(
        f'<div style="display:flex;gap:22px;align-items:center;padding:16px 0;border-bottom:3px solid {NEGRO}">'
        f'<span style="width:18px;height:18px;background:{ROJO};flex:none"></span>'
        f'<span style="font-family:Titular;font-weight:700;font-size:34px;line-height:1.12">{t}</span></div>'
        for t in ["Fijaciones, bulonería y herrajes<br>para cada trabajo.",
                  "Herramientas para el taller, la obra,<br>el campo y el hogar.",
                  "Más de 10.000 productos<br>para tu próximo proyecto.",
                  "Envíos a todo el país."])
    p = f'''
<div class="pildora"><i></i>TU PROVEEDOR</div>
<h1 style="font-size:96px;margin-top:22px;white-space:nowrap">Todo lo que<br>necesitás para<br>trabajar,</h1>
<div style="font-family:Titular;font-weight:900;font-size:50px;line-height:1.05;color:{ROJO};margin-top:8px">en un solo lugar y al mejor precio.</div>
<div style="margin-top:16px">{filas}</div>
<div style="display:flex;align-items:flex-end;justify-content:space-between;gap:8px;height:250px;margin-top:14px">
  {img("14108012TEL", "max-width:19%;max-height:200px")}{img("G1910KAR", "max-width:22%;max-height:230px")}
  {img("06011B50H0-000", "max-width:18%;max-height:250px")}{img("69370100", "max-width:16%;max-height:240px")}
  {img("69372106", "max-width:24%;max-height:300px")}
</div>
<div style="position:absolute;left:0;right:0;bottom:0;display:flex;align-items:center;gap:20px;background:{ROJO};color:#fff;padding:18px 26px">
  {f.wa(64)}<div><div style="font-family:Titular;font-weight:700;font-size:28px;line-height:1">Consultanos por WhatsApp</div>
  <div style="font-family:Titular;font-weight:900;font-size:62px;letter-spacing:-1px;line-height:1.05">351 227 2419</div></div>
</div>
'''
    return [("blanca colores-marca", p)]
