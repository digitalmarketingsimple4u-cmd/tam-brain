#!/usr/bin/env python3
"""Genera las piezas HTML -> PNG de la campaña Sablée Edición 01.
Fotos reales: poner fotos/foto-1.jpg y fotos/foto-2.jpg (ver README). Sin fotos, muestra un recuadro marcado."""
import os, json, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "src", "_html")
os.makedirs(OUT, exist_ok=True)

def photo_path(name):
    for ext in ("jpg","jpeg","png","webp"):
        p = os.path.join(ROOT, "fotos", f"{name}.{ext}")
        if os.path.exists(p): return p
    return None

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
:root{--cream:#F6EEDF;--sand:#EBDDC3;--brown:#4A2F1E;--cocoa:#6B4630;--gold:#B88A44;--green:#3F5B3A;--red:#A63A2E}
body{width:var(--w);height:var(--h);background:var(--cream);color:var(--brown);font-family:'Inter',sans-serif;position:relative;overflow:hidden}
body:before{content:"";position:absolute;inset:0;background:radial-gradient(120% 70% at 50% 0%,#FBF5E8 0%,var(--cream) 55%,#EFE2CB 100%)}
.wrap{position:absolute;inset:0;padding:var(--pt) 64px var(--pb) 64px;display:flex;flex-direction:column}
.brand{display:flex;justify-content:space-between;align-items:baseline;border-bottom:2px solid var(--gold);padding-bottom:16px;margin-bottom:28px}
.wm{font-family:'Bitstream Charter','DejaVu Serif',serif;font-style:italic;font-size:46px;color:var(--brown)}
.wm small{font-family:'Inter',sans-serif;font-style:normal;font-size:17px;letter-spacing:.32em;text-transform:uppercase;color:var(--gold);margin-left:14px;font-weight:600}
.ed{font-size:24px;letter-spacing:.03em;font-weight:600;color:var(--green)}
.photo{position:relative;border-radius:28px;overflow:hidden;box-shadow:0 18px 40px rgba(74,47,30,.25);outline:3px solid var(--gold);outline-offset:-14px;flex:none}
.photo:after{content:"";position:absolute;inset:0;border-radius:28px;box-shadow:inset 0 0 0 14px rgba(246,238,223,.0)}
.photo img{width:100%;height:100%;object-fit:cover;display:block}
.ph{width:100%;height:100%;background:linear-gradient(135deg,#D9C09A,#B98F5E 55%,#8C633B);display:flex;flex-direction:column;align-items:center;justify-content:center;color:#FFF7E8;text-align:center;gap:10px;font-size:30px;font-weight:600;letter-spacing:.05em}
.ph b{font-size:22px;font-weight:500;opacity:.9;letter-spacing:.08em}
.chip{position:absolute;right:30px;bottom:-34px;background:var(--red);color:#FFF7E8;border-radius:999px;padding:16px 34px;box-shadow:0 10px 24px rgba(0,0,0,.25);text-align:center;z-index:3}
.chip .p{font-family:'Bitstream Charter','DejaVu Serif',serif;font-size:58px;font-weight:700;line-height:1}
.chip .l{font-size:16px;letter-spacing:.2em;text-transform:uppercase;font-weight:600;margin-top:4px}
.text{margin-top:var(--tm);}
.kicker{font-size:21px;letter-spacing:.28em;text-transform:uppercase;font-weight:700;color:var(--gold);margin-bottom:14px}
h1{font-family:'Bitstream Charter','DejaVu Serif',serif;font-weight:700;font-size:var(--fs);line-height:1.08;color:var(--brown);letter-spacing:-.01em}
h1 em{color:var(--red);font-style:italic}
.sub{font-size:var(--ss);line-height:1.4;color:var(--cocoa);margin-top:20px;max-width:900px}
.cta{margin-top:auto;display:flex;align-items:center;gap:18px}
.btn{background:var(--brown);color:#FFF7E8;border-radius:999px;padding:22px 40px;font-size:var(--cs);font-weight:700;letter-spacing:.01em}
.btn.g{background:var(--green)}
.leaf{width:30px;height:30px;border-radius:0 100% 0 100%;background:var(--green);display:inline-block;margin-right:6px;transform:rotate(-8deg)}
.bigprice{font-family:'Bitstream Charter','DejaVu Serif',serif;font-weight:700;font-size:230px;line-height:1;color:var(--red);letter-spacing:-.02em}
.center{text-align:center}
"""

def photo_html(slot, h, focus="50% 50%", zoom=1.0, label=""):
    p = photo_path(slot)
    if p:
        inner = f'<img src="file://{p}" style="object-position:{focus};transform-origin:{focus};transform:scale({zoom})">'
    else:
        inner = f'<div class="ph">📷 FOTO REAL<b>poner fotos/{slot}.jpg<br>{html.escape(label)}</b></div>'
    return inner

def page(name, folder, w, h, *, slot, ph_label, h_photo, focus="50% 50%", zoom=1.0,
         kicker="", title="", sub="", chip=None, cta="", pt=64, pb=64, tm=70, fs=64, ss=30, cs=30,
         bigprice=False, center=False, btn_class=""):
    chip_html = f'<div class="chip"><div class="p">{chip[0]}</div><div class="l">{chip[1]}</div></div>' if chip else ""
    ph = f'<div style="position:relative;flex:none;height:{h_photo}px"><div class="photo" style="height:{h_photo}px">{photo_html(slot,h_photo,focus,zoom,ph_label)}</div>{chip_html}</div>' if h_photo else ""
    price = '<div class="bigprice">$9.990</div>' if bigprice else ""
    cta_html = f'<div class="cta"><span class="btn {btn_class}">{cta}</span></div>' if cta else ""
    doc = f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><style>
:root{{--w:{w}px;--h:{h}px;--pt:{pt}px;--pb:{pb}px;--tm:{tm}px;--fs:{fs}px;--ss:{ss}px;--cs:{cs}px}}{CSS}</style></head><body>
<div class="wrap"><div class="brand"><div class="wm">Sablée<small>Pastelería</small></div><div class="ed">@pasteleria_sablee</div></div>
{ph}<div class="text {'center' if center else ''}"><div class="kicker">{kicker}</div>{price}<h1>{title}</h1><div class="sub">{sub}</div></div>
{cta_html}</div></body></html>"""
    fn = os.path.join(OUT, f"{folder}__{name}.html")
    open(fn, "w").write(doc)
    return {"html": fn, "png": os.path.join(ROOT, "piezas", folder, f"{name}.png"), "w": w, "h": h}

pieces = []
F = lambda name, **k: pieces.append(page(name, "feed", 1080, 1350, **k))
S = lambda name, folder="historias", **k: pieces.append(page(name, folder, 1080, 1920, pt=250, pb=340, **k))

# ---------- FEED ----------
F("D1_feed_lanzamiento", slot="foto-1", ph_label="todas las variedades juntas", h_photo=720, kicker="Edición 01 · El de siempre, pero artesanal",
  title="¡Llegó nuestra primera edición de <em>Pan Dulce Artesanal</em>!", sub="", chip=("$9.990","Precio de lanzamiento"),
  cta="Escribinos por mensaje privado para reservar el tuyo", tm=64, fs=60, cs=28, pt=56, pb=56)
F("D3_feed_detalles", slot="foto-2", ph_label="primer plano frutos secos + glasé", h_photo=670, focus="66% 35%", zoom=1.7,
  kicker="Edición 01", title="Los detalles hacen la diferencia", sub="Glasé blanco, frutos secos, pasas y una presentación pensada para lucirse en la mesa.",
  chip=("$9.990","Precio de lanzamiento"), cta="¿Ya reservaste el tuyo?", tm=64, fs=62, ss=28, cs=30, pt=56, pb=56, btn_class="g")

# ---------- HISTORIAS INSTAGRAM ----------
S("D1_s1_anuncio", slot="foto-1", ph_label="variedades", h_photo=900, focus="46% 50%", kicker="Primer lanzamiento · Edición 01", title="¡Llegó nuestra primera edición!",
  sub="Pan dulce tradicional, pero artesanal. El de siempre, el que te gusta.", fs=76, tm=60)
S("D1_s2_presentacion", slot="foto-2", ph_label="producto", h_photo=900, kicker="Pan Dulce Artesanal", title="Formato alto, glasé blanco y mucho detalle",
  sub="Decorado con frutos secos, pasas y más. Y una variedad con chips de chocolate.", fs=68, tm=60)
S("D1_s3_precio", slot="foto-1", ph_label="variedades", h_photo=560, kicker="Precio de lanzamiento", title="Pan Dulce Artesanal", sub="Edición 01", bigprice=True, center=True, fs=58, tm=50)
S("D1_s4_reservar", slot="foto-2", ph_label="producto", h_photo=760, kicker="Reservas abiertas", title="Reservá el tuyo", sub="Escribinos por mensaje privado. Retiro por González Catán o entrega hasta 3 km.", cta="Escribinos 💬", fs=88, tm=60)
S("D2_s1_team_chocolate", slot="foto-1", ph_label="variedad con chips de chocolate", h_photo=720, focus="38% 58%", zoom=1.7, kicker="Pan dulce con chips de chocolate", title="¿Sos team chocolate?", sub="", fs=92, tm=50)
S("D2_s2_reserva_chocolate", slot="foto-1", ph_label="variedad con chips de chocolate", h_photo=860, focus="38% 58%", zoom=1.5, kicker="Edición 01", title="Team chocolate, reservá el tuyo", sub="Pan Dulce Artesanal · $9.990", cta="Escribinos 💬", fs=76, tm=60)
S("D4_s1_seguimos", slot="foto-1", ph_label="variedades", h_photo=900, kicker="Edición 01", title="¡Seguimos tomando pedidos!", sub="Edición limitada de Pan Dulce Artesanal. El de siempre, pero artesanal.", fs=84, tm=60)
S("D4_s2_precio_reserva", slot="foto-2", ph_label="producto", h_photo=560, kicker="Precio de lanzamiento", title="Pan Dulce Artesanal", sub="Entregas el 23/12 y el 30/12. Reservá por mensaje privado.", bigprice=True, center=True, cta="Escribinos 💬", fs=58, tm=40)

# ---------- ESTADOS DE WHATSAPP ----------
S("WA_D1_lanzamiento", "whatsapp", slot="foto-1", ph_label="variedades", h_photo=860, kicker="Primer lanzamiento de Sablée", title="¡Llegó nuestra primera edición de Pan Dulce Artesanal!",
  sub="$9.990 · Precio de lanzamiento", cta="Escribinos por acá para reservar", fs=64, tm=50, ss=34, cs=28)
S("WA_D2_chocolate", "whatsapp", slot="foto-1", ph_label="variedad con chips de chocolate", h_photo=1000, focus="38% 58%", zoom=1.5, kicker="Pan dulce con chips de chocolate", title="¿Sos team chocolate?",
  sub="Contestá este estado y contanos 🍫", fs=88, tm=50, ss=36)
S("WA_D3_detalles", "whatsapp", slot="foto-2", ph_label="primer plano", h_photo=900, focus="66% 35%", zoom=1.9, kicker="Edición 01", title="Los detalles hacen la diferencia",
  sub="¿Ya reservaste el tuyo?", cta="Escribinos por acá", fs=72, tm=50, ss=36, btn_class="g")
S("WA_D4_seguimos", "whatsapp", slot="foto-1", ph_label="variedades", h_photo=760, kicker="Edición 01 · $9.990", title="¡Seguimos tomando pedidos!",
  sub="Edición limitada · Entregas 23/12 y 30/12. Escribinos por acá y reservá el tuyo.", cta="Escribinos 💬", fs=80, tm=50, ss=34)

# ---------- REEL (frames clave 1080x1920) ----------
R = lambda name, **k: pieces.append(page(name, "reel", 1080, 1920, pt=250, pb=340, **k))
R("R1_gancho", slot="foto-1", ph_label="variedades", h_photo=1000, kicker="Primer lanzamiento", title="Llegó la Edición 01", fs=92, tm=50)
R("R2_formato", slot="foto-1", ph_label="variedades", h_photo=1000, kicker="Pan Dulce Artesanal", title="Formato alto, glasé blanco", fs=78, tm=50)
R("R3_detalle", slot="foto-2", ph_label="primer plano", h_photo=1000, focus="66% 35%", zoom=2.0, kicker="Los detalles", title="Frutos secos y pasas", fs=84, tm=50)
R("R4_chocolate", slot="foto-1", ph_label="chips de chocolate", h_photo=1000, focus="38% 58%", zoom=1.5, kicker="Y también", title="Con chips de chocolate", fs=82, tm=50)
R("R5_precio", slot="foto-2", ph_label="producto", h_photo=560, kicker="Precio de lanzamiento", title="Pan Dulce Artesanal", bigprice=True, center=True, fs=58, tm=40)
R("R6_cta", slot="foto-1", ph_label="variedades", h_photo=760, kicker="Edición limitada", title="Reservá el tuyo", sub="Escribinos por mensaje privado.", cta="Escribinos 💬", fs=88, tm=60)

json.dump(pieces, open(os.path.join(ROOT, "src", "_manifest.json"), "w"), indent=1)
print(len(pieces), "piezas HTML generadas")
