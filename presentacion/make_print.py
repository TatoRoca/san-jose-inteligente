#!/usr/bin/env python3
"""Genera print.html a partir de index.html (deck).

Agrega el CSS de impresion (paginas de 1280x720, oculta el chrome interactivo,
fuerza 2 columnas en los slides con mock) y desactiva el QR por canvas.
Uso:  python3 make_print.py   (desde la carpeta presentacion/)
"""
import io, os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "index.html")
DST = os.path.join(HERE, "print.html")

html = open(SRC, "r", encoding="utf-8").read()
orig = html

# T1: quitar los <meta ext-resource-dependency> (solo aplican al builder original)
for meta in (
    '<meta name="ext-resource-dependency" content="uploads/noxis-logo-blanco.png" data-resource-id="logoBlanco" />\n',
    '<meta name="ext-resource-dependency" content="uploads/noxis-logo-negro.png" data-resource-id="logoNegro" />\n',
):
    html = html.replace(meta, "", 1)

# T2: hardcodear el logo del brandmark (sin window.__resources)
logo_old = (
    '    var R = (window.__resources||{});\n'
    '    bmLogo.src = (t==="paper") ? (R.logoNegro||"uploads/noxis-logo-negro.png") : (R.logoBlanco||"uploads/noxis-logo-blanco.png");\n'
)
logo_new = '    bmLogo.src = (t==="paper") ? "uploads/noxis-logo-negro.png" : "uploads/noxis-logo-blanco.png";\n'
html = html.replace(logo_old, logo_new, 1)

# T3: CSS de impresion antes de </style>
PRINT_CSS = """
/* ============================================================= PRINT / PDF */
@media print{
  @page{ size:1280px 720px; margin:0; }
  html,body{ overflow:visible !important; height:auto !important; width:auto !important; background:#fff !important; }
  body{ -webkit-print-color-adjust:exact; print-color-adjust:exact; }
  #deck{ position:static !important; overflow:visible !important; height:auto !important; background:transparent !important; }
  .chrome,#nav,#counter,#progress,#brandmark,#hint,.arrowzone{ display:none !important; }
  .slide{
    position:relative !important; inset:auto !important;
    display:flex !important; visibility:visible !important; opacity:1 !important;
    width:1280px !important; height:720px !important;
    break-after:page; page-break-after:always; break-inside:avoid;
    overflow:hidden !important; transform:none !important;
    -webkit-print-color-adjust:exact; print-color-adjust:exact;
  }
  .slide:last-child{ break-after:auto; page-break-after:avoid; }
  /* slides de 2 columnas: forzar 2 cols y capar el mock para que entre en 720px */
  .slide[data-screen-label="05 Portal Ciudadano"] .cols,
  .slide[data-screen-label="06 Salud"] .cols,
  .slide[data-screen-label="07 Reportes"] .cols,
  .slide[data-screen-label="08 Panel del Alcalde"] .cols{ grid-template-columns:1fr 1fr !important; align-items:center !important; }
  .slide[data-screen-label="05 Portal Ciudadano"] .device,
  .slide[data-screen-label="06 Salud"] .device,
  .slide[data-screen-label="07 Reportes"] .device{ max-width:300px !important; margin:0 auto !important; }
  .slide[data-screen-label="08 Panel del Alcalde"] .dash{ max-width:580px !important; margin:0 auto !important; }
  *,*::before,*::after{
    animation-delay:-99s !important; animation-duration:.001s !important;
    animation-iteration-count:1 !important; animation-fill-mode:both !important;
    animation-play-state:running !important; transition-duration:0s !important;
    -webkit-print-color-adjust:exact; print-color-adjust:exact;
  }
}
"""
html = html.replace("</style>", PRINT_CSS + "</style>", 1)

# T4: auto-print al abrir (util si se abre print.html en el navegador)
AUTO_PRINT = """<script>
(function(){
  function go(){ setTimeout(function(){ try{ window.print(); }catch(e){} }, 600); }
  window.addEventListener("load", function(){
    if(document.fonts && document.fonts.ready){ document.fonts.ready.then(go); } else { go(); }
  });
})();
</script>
"""
html = html.replace("</body>", AUTO_PRINT + "</body>", 1)

assert html != orig, "no se aplico ninguna transformacion (revisa que index.html sea el deck)"
open(DST, "w", encoding="utf-8").write(html)
print("OK ->", DST)
