"""Posteo 6 — "Todo lo que necesitás para trabajar" (muro, 1 placa, sin fotos de producto).
Mismo contenido que la historia historia-todo-en-un-lugar, sin "herrajes" (Clabutor no vende herrajes)."""

ID = "posteo-06-todo-lo-que-necesitas"
RUBRO = "Bulonería · Herramientas"
ROJO = "#E10600"
NEGRO = "#111111"

TEXTO = """
Todo lo que necesitás para trabajar, en un solo lugar y al mejor precio. 🔩🛠️

• Fijaciones y bulonería para cada trabajo.
• Herramientas para el taller, la obra, el campo y el hogar.
• Más de 10.000 productos para tu próximo proyecto.
• Envíos a todo el país.

📲 Consultanos por WhatsApp 351 227 2419
📍 Domingo F. Sarmiento 365 - Córdoba
📍 Blvd. de los Alemanes 5310 - Córdoba

#clabutor #cordoba #bulonera #herramientas #fijaciones #ferreteria
"""


def wa(tam=60):
    return (f'<svg width="{tam}" height="{tam}" viewBox="0 0 32 32"><circle cx="16" cy="16" r="16" fill="#25D366"/>'
            f'<path d="M9 23l1.2-3.6A7.5 7.5 0 1 1 13 22Z" fill="none" stroke="#fff" stroke-width="2" stroke-linejoin="round"/></svg>')


def placas(g):
    filas = "".join(
        f'<div style="display:flex;gap:22px;align-items:center;padding:16px 0;border-bottom:3px solid {NEGRO}">'
        f'<span style="width:18px;height:18px;background:{ROJO};flex:none"></span>'
        f'<span style="font-family:Titular;font-weight:700;font-size:33px;line-height:1.1;white-space:nowrap">{t}</span></div>'
        for t in ["Fijaciones y bulonería para cada trabajo.",
                  "Herramientas para el taller, la obra, el campo y el hogar.",
                  "Más de 10.000 productos para tu próximo proyecto.",
                  "Envíos a todo el país."])
    p = f'''
<div class="volanta">Tu proveedor</div>
<h1 style="font-size:104px;white-space:nowrap">Todo lo que<br>necesitás para<br>trabajar,</h1>
<div style="font-family:Titular;font-weight:900;font-size:54px;line-height:1.05;color:{ROJO};margin-top:10px">en un solo lugar y al mejor precio.</div>
<div style="margin-top:26px;width:100%">{filas}</div>
<div style="display:flex;align-items:center;gap:20px;background:{ROJO};color:#fff;padding:18px 26px;margin-top:30px">
  {wa(62)}<div><div style="font-family:Titular;font-weight:700;font-size:28px;line-height:1">Consultanos por WhatsApp</div>
  <div style="font-family:Titular;font-weight:900;font-size:60px;letter-spacing:-1px;line-height:1.05">351 227 2419</div></div>
</div>
'''
    return [("", p)]
