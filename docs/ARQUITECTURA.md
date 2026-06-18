# Arquitectura del demo (`demo/index.html`)

Todo el demo es **un solo archivo HTML** (~700 líneas) con CSS y JS embebidos. Sin build, sin dependencias, sin backend. Pensado para verse y manejarse desde un celular, offline.

## Helpers base (no tocar)

```js
E(tag, props, ...kids)   // crea un elemento HTML (DOM-safe, sin innerHTML)
S(tag, props, ...kids)   // idem para SVG
empty(node)              // vacía un nodo
b(t) / br()              // <b> y <br> rápidos
```

`E()` acepta `{class, text, style, onclick, ...attrs}` y children. **Toda la UI se arma con esto** — nunca se usa `innerHTML` (seguro contra inyección y robusto).

## Router de vistas

```js
function go(id){ ... }   // muestra la .view con ese id y dispara su render
```

Vistas (`<section class="view" id="...">`):
- `#home` — hub con los módulos (2 secciones: "Servicios para el vecino" y "Gestión a la vista").
- `#chat` — el Portal Ciudadano (WhatsApp simulado). Máquina de estados guionada.
- `#panel` — el Panel del Alcalde (dashboard en vivo).
- `#avisos` — Avisos Oficiales (feed + compositor).
- `#obras` — Vitrina de Obras.

Los tiles del vecino entran al chat con `enterChatFlow('salud'|'tramite'|'reporte'|'encuesta')` (deep-link directo al flujo).

## El chat (Portal Ciudadano)

Máquina de estados **guionada, sin LLM** (a prueba de balas para una demo en vivo). Helpers:

```js
say(parts, ms)      // burbuja del bot (con "typing…" antes)
sayCard(card, ms)   // burbuja con tarjeta
setQR(opts)         // botones de respuesta rápida [{label, act, go}]
card(head, cb, btnLabel, onBtn)  // tarjeta con CTA
addMe(txt)          // burbuja del usuario
```

`menu()` muestra el menú principal. Cada servicio es un flujo: `flowSalud`, `flowTramite`, `flowReporte`, `askSurvey` (encuestas), `flowHorarios`.

## Estado compartido (el "momento mágico")

```js
const state = { repHoy, resueltos, sat, tiempo, tickets, dots, salHoy, tramHoy, encHoy, activity, ... };
const ZONES = { 'Satélite Norte': {x,y}, ... };   // zonas reales + coords en el mapa SVG
const TIPOS = { 'Bache':'🕳️', 'Basura':'🗑️', ... };
```

Cuando el vecino reporta (`repZona`), `addReport(tipo, zona, highlight)` mete el reporte al `state` y marca `pendingHighlight`. Al abrir el Panel, el punto **aparece pulsando en el mapa en vivo** y a los ~6 s **se resuelve solo** (`resolveCitizenReport`), y el vecino recibe el aviso al volver al chat (cierre del círculo).

Salud/Trámites/Encuestas alimentan el panel vía `addService` / `addTramite` / `addSurvey` → `state.activity` + contadores.

## El Panel del Alcalde

`enterPanel()` renderiza todo y arranca el **ambiente en vivo** (`startAmbient`, un `setInterval` que genera reportes y actividad cada ~5 s). Piezas:

- `renderResumen()` — **Resumen del Alcalde (IA)**: deriva del `state` la zona/dolor top, la especialidad top, satisfacción + chips de acción. Es scripted (honesto: sale de los datos, no de un LLM).
- KPIs con `countUp()` (animación).
- `renderPortal()` — tarjeta "Servicios del Portal" (fichas/trámites/encuestas + feed de actividad mixto).
- `renderDotsFull` / `renderTickets` / `renderBars` / `renderRecs` — mapa de incidencias, reportes, "qué reclaman", "dónde actuar primero".

## Avisos y Obras

```js
const AVISOS = [ {cat, ic, col, tit, body, date}, ... ];   renderAvisos()
const OBRAS  = [ {nm, zona, pct, st, rub}, ... ];          renderObras()
```

- `composeAviso()` / `publishAviso()` — el compositor "vista Alcalde": elige plantilla → publica al feed → toast "Aviso enviado a N vecinos".
- `renderObras()` — KPIs + barras de % animadas + estados (run/done/bid).

## Juiciness

`countUp` en KPIs, drop-in + pulse ring de pins en el mapa, barras con easing, toasts de eventos en vivo, typing indicators. Todo apagado si `prefers-reduced-motion` (variable `reduced`).
