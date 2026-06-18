# Replicar el Portal Ciudadano para otro municipio

Guía para una IA (o un dev) que quiera adaptar este demo a **otro municipio**. La arquitectura ya está resuelta: lo que cambia es el **contenido verificado** de cada municipio.

> Regla de oro: **no inventar datos duros como hechos.** Verificá zonas, hospital, autoridades y obras en la web/Maps. Los números del demo son plausibles y van marcados como demo.

---

## 0. Qué NO cambiar

La arquitectura del `demo/index.html`: helpers `E()`/`S()`, router `go()`, la máquina de estados del chat, el `state` compartido, el patrón de los 7 módulos y el ambiente en vivo del panel. Ver [`ARQUITECTURA.md`](ARQUITECTURA.md). Reutilizá todo eso tal cual.

---

## 1. Checklist de cambios por municipio

Todo en `demo/index.html` salvo donde se aclare.

1. **Escudo del municipio**
   - Demo: variable CSS `--escudo` (es un `data:image/png;base64,...`). Reemplazá el base64 por el escudo real.
   - Deck y propuesta: reemplazá `presentacion/uploads/escudo.png` y `propuesta/uploads/escudo.png`.

2. **Alcalde y municipio**
   - `const CONFIG = { alcalde: "...", municipio: "..." }`. Aparece en el saludo del panel.
   - Verificá el **nombre real del alcalde en funciones** (no de gestiones pasadas).

3. **Zonas / barrios reales** → `const ZONES = { ... }`
   - Poné 3–4 zonas reales del municipio (verificá en Google Maps). Cada una con sus coords `{x:[...], y:[...]}` dentro del SVG del mapa.
   - Actualizá también las etiquetas `<text class="zlabel">` del `<svg id="map">` para que coincidan.

4. **Hospital municipal** (módulo Salud)
   - Verificá el **hospital que depende de la alcaldía** (no uno departamental/nacional): así digitalizarlo es decisión del alcalde = argumento de venta fuerte.
   - Cambiá el nombre en `flowSalud` / `saludSlot` y en los textos de Salud (deck y propuesta).
   - No inventes nombres de médicos; usá especialidades genéricas (Medicina general, Pediatría, etc.).

5. **Contenido de Avisos y Obras**
   - `const AVISOS = [...]` — avisos plausibles y locales (corte de agua en zona real, campañas, etc.).
   - `const OBRAS = [...]` — obras a medida del perfil del alcalde (si es "alcalde de obra", pavimentación, alumbrado, mercado, etc.). Marcá la inversión como dato de demo.

6. **Paleta de colores** → `:root { ... }`
   - Adaptá los tokens (`--green`, `--gold`, etc.) a la identidad del municipio si querés. El layout no cambia.

7. **Deck (`presentacion/`) y propuesta (`propuesta/`)**
   - Reemplazá escudo, nombre del alcalde, zonas, hospital y el contexto económico local (en Warnes el gancho es el parque industrial PILAT; en otro municipio será otra cosa).
   - Ajustá los **precios** a la realidad y a los umbrales de contratación locales (ver sección 5).

---

## 2. Principios que hicieron que funcione

- **Mobile-first, single-file, offline-ready, DOM-safe** (sin `innerHTML`).
- **El "momento mágico":** el reporte del vecino aparece en vivo en el mapa del alcalde. Es el beat más fuerte de la demo; conservalo.
- **Cierre del círculo:** el reporte se resuelve solo y el vecino se entera. Muestra el ciclo completo.
- **Resumen del Alcalde (IA):** insight derivado de los datos (no un LLM) → proyecta al alcalde como alguien que decide con evidencia.
- **Juiciness:** countUp, pins que caen y pulsan, barras con easing, toasts. Hace que se sienta premium.
- **Pensá en la psicología de quien decide.** Tejé sus banderas (salud, obras, pavimentación) en los módulos.

---

## 3. Verificación (obligatoria)

Manejá la app de verdad (p. ej. con Playwright) y recorré **los 7 módulos en cada estado**:
home con todos los tiles → cada servicio → Salud (ficha + encuesta) → Trámites (incl. pago de impuestos + consultar estado) → Reportes (momento mágico + se resuelve solo + aviso al vecino) → Encuestas → Avisos (feed + publicar) → Obras (barras + KPIs) → Panel (Resumen + Servicios del Portal + mapa + ambiente). Sacá screenshot de cada estado. Consola sin errores (salvo el favicon 404).

---

## 4. Generar los PDFs

Deck (1280×720, paisaje):

```bash
cd presentacion
python3 make_print.py            # regenera print.html desde index.html
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
  --headless=new --disable-gpu --no-pdf-header-footer \
  --run-all-compositor-stages-before-draw --virtual-time-budget=5000 \
  --window-size=1280,720 --print-to-pdf="deck.pdf" print.html
```

Propuesta (A4):

```bash
cd propuesta
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
  --headless=new --disable-gpu --no-pdf-header-footer \
  --run-all-compositor-stages-before-draw --virtual-time-budget=4500 \
  --print-to-pdf="propuesta.pdf" propuesta.html
```

> **QR del deck:** se genera con una librería real (no a mano) y se embebe como imagen (`uploads/qr-warnes.png`). Para otro dominio, regeneralo apuntando a la nueva URL y verificá que decodifica antes de imprimir.

---

## 5. Deploy y pricing (genérico)

**Deploy:** es un archivo estático. Subilo a cualquier servidor web (nginx) y serví `demo/index.html`. Importante: que el servidor mande `Cache-Control: no-cache` para `index.html`, si no los navegadores sirven la versión vieja al actualizar.

**Pricing (modelo, adaptar a la norma local):** en Bolivia, por debajo de cierto umbral la contratación es directa (sin licitación). El esquema usado fue: **build por fases, cada fase por debajo del umbral** (entregables genuinamente distintos, secuenciales y validados) + **operación mensual escalonada** (sube a medida que se activan módulos). Ojo con el **fraccionamiento**: no partir un mismo servicio en contratos chicos solo para esquivar el umbral; que lo valide la jurídica del municipio. Adaptá montos y umbrales a cada país/municipio.

---

Una solución **Noxis AI**.
