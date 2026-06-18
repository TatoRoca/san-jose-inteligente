# San José Inteligente · Portal Ciudadano

Demo interactivo + materiales de venta de un **Portal Ciudadano municipal con IA**, construido por **Noxis AI** para el **Gobierno Autónomo Municipal de San José de Chiquitos** (Santa Cruz, Bolivia).

🔗 Demo en vivo: **https://tatoroca.github.io/san-jose-inteligente/**

---

## Qué es

Una sola puerta para el vecino, por **WhatsApp y web**, donde hace trámites, saca ficha del **Hospital Municipal Bernardino Gil Julio**, reporta problemas y responde encuestas. Cada interacción alimenta un **Panel del Alcalde** que muestra, en tiempo real, dónde actuar primero y cómo orientar mejor los recursos.

### Los 7 módulos
1. **Reportes ciudadanos** — basura, luz, calles con foto y ubicación (el "momento mágico": el reporte aparece en vivo en el mapa del alcalde y luego se resuelve solo).
2. **Salud · Ficha del hospital** — ficha y cita en el Hospital Municipal Bernardino Gil Julio por WhatsApp.
3. **Trámites y pagos** — certificados, licencias, tasas, patentes e impuestos.
4. **Encuestas de satisfacción** — caritas tras cada servicio.
5. **Avisos Oficiales** — feed de avisos + compositor "el Alcalde publica".
6. **Vitrina de Obras** — avance de obras y % de ejecución.
7. **Panel del Alcalde** — mapa de incidencias, "dónde actuar primero" y Resumen del Alcalde (IA).

---

## Estructura

| Carpeta | Qué es |
|---|---|
| `demo/index.html` | **La app.** Single-file, vanilla JS, sin build, offline-ready, mobile-first. (El QR del deck apunta acá.) |
| `presentacion/` | El deck de venta (15 slides, HTML). `index.html` = pantalla. |
| `propuesta/` | `propuesta-con-precio.html` y `propuesta-sin-precio.html` (A4 imprimible). |
| `pdf/` | PDFs generados listos para enviar. |
| `index.html` (raíz) | Redirige al demo (para que el QR caiga en la app). |

---

## Identidad

Línea gráfica oficial del **GAM de San José de Chiquitos**: rojo bordó `#8E1E24`, naranja terracota `#E8742A`, crema, el escudo institucional (misión jesuítica en piedra — Patrimonio UNESCO) y el slogan *"La gestión es de todos."*

Una solución **Noxis AI** · socio técnico.
