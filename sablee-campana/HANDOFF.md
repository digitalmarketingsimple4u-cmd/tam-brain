# HANDOFF · Sablée Pastelería · Pan Dulce Artesanal Edición 01

Fecha de corte: martes 8/12/2026, mañana (ART). Rama: `ccr-44f0eac3-232uee`, repo `tam-brain`, carpeta `sablee-campana/`.

## 1. Qué es
Campaña de lanzamiento del Pan Dulce Artesanal Edición 01 de Sablée (Argentina, $9.990 ARS) en Instagram y WhatsApp. Objetivo comercial: **pedidos confirmados**, no vistas. Tono rioplatense con voseo, cálido y artesanal. Brief original: 4 días; **se comprimió a 2 días + mantenimiento** por las fechas de entrega.

## 2. Datos confirmados del negocio
| Dato | Valor |
|---|---|
| Instagram | @pasteleria_sablee (id IG 17841474517874228) |
| Página de Facebook | Pastelería Sablee (page_id 1403806706139007), vinculada al IG |
| WhatsApp | 11 3287-5676 → `https://wa.me/5491132875676` (asume celular de Buenos Aires) |
| Entrega | Retiro por González Catán, o entrega hasta 3 km de González Catán |
| Pago | Seña por transferencia; también efectivo (supuesto: el saldo se paga en efectivo) |
| Fechas de entrega | 23/12 (Navidad) y 30/12 (Año Nuevo) |
| Cantidad | "Edición limitada" (la usuaria autorizó usarla; **sin decir número**) |
| Frase de venta | "Pan dulce tradicional, pero artesanal. El de siempre, el que te gusta." |
| Variedades visibles | Con frutos secos y pasas (glasé blanco) · con chips de chocolate |

**No inventar** pesos, ingredientes, vida útil, certificaciones ni "últimas unidades".

## 3. Entregables (todo en `sablee-campana/`)
- `CAMPANA_SABLEE_EDICION_01.md`: documento maestro (estrategia, textos, guion de Reel, calendario, métricas).
- `PARA_COPIAR_Y_PEGAR.md`: textos y archivos ordenados por hora, bio y respuestas rápidas.
- `piezas/feed/` (2 PNG 1080×1350), `piezas/historias/` (8 PNG 1080×1920), `piezas/whatsapp/` (4 PNG), `piezas/reel/` (6 cuadros + `Reel_lanzamiento_borrador.mp4`, ~21 s).
- `Planilla_seguimiento_Sablee_Edicion01.xlsx`: consultas, métricas diarias y resumen (fórmulas verificadas sin errores).
- Fuente: `src/build.py` (piezas), `src/render.js` (PNG), `src/reel.sh` (mp4), `src/planilla.py` (planilla). Fotos reales en `fotos/foto-1.jpg` y `foto-2.jpg`. Regenerar: `python3 src/build.py && node src/render.js && bash src/reel.sh`.

## 4. Calendario vigente (hora Argentina)
**Día 1 · martes 8/12:** 12:30 historias `D1_s1`, `D1_s2` + estado WA `WA_D1` · 16:00 `D2_s1_team_chocolate` con encuesta (manual) · **19:30 feed `D1_feed_lanzamiento`** · 20:30 historias `D1_s3`, `D1_s4` + compartir feed + estado `WA_D2`.
**Día 2 · miércoles 9/12:** 12:30 `D4_s1_seguimos` + resultado de la encuesta + `WA_D3` · **19:30 Reel o feed `D3_feed_detalles`** · 20:30 `D4_s2` y `D2_s2` + estado `WA_D4`.
**Mantenimiento desde el jueves 10/12:** 1 historia diaria de producción real, recordatorio de fecha límite 3–4 días antes del cierre, responder en menos de 1 hora.

## 5. Estado al momento del corte
- ✅ Piezas, textos, guion, planilla y respuestas rápidas hechos y subidos a la rama.
- ✅ Fotos reales aplicadas (las dos fotos que envió la usuaria; muestran 4 pan dulces sobre una mesada de cocina con rejilla).
- ✅ 7 recordatorios creados en esta sesión (hoy 9:00, 12:30, 16:00, 20:30; mañana 9:00, 12:30, 20:30). Solo aparecen si la sesión sigue abierta.
- ❌ **Nada está publicado ni programado en Instagram, Facebook ni WhatsApp.**

## 6. Pendientes
1. **Programar el feed D1 hoy a las 19:30** (el más urgente) y el del Día 2.
2. **Monto de la seña y alias/CBU** de la usuaria (van en la respuesta "Cómo reservar", hoy con corchetes).
3. **Fecha límite de pedidos** para el 23/12 y para el 30/12 (para el Día 2 y el recordatorio de cierre).
4. Confirmar que "seña por transferencia + efectivo" es lo que se quiso decir.
5. Logo/tipografía de marca (hoy es un logotipo de texto provisorio).
6. Opcional: video real de 10–15 s con el celular para el Reel; una foto con clima navideño (madera, mantel, luz cálida) para mejorar la portada.

## 7. Cómo se puede programar (lo aprendido)
- **Desde la sesión en la nube NO se puede.** No hay herramientas de Claude in Chrome ni computadora conectada (`list_computer_folders` vacío, verificado varias veces). Las herramientas de Meta Ads de la sesión son de anuncios y lectura; la de Higgsfield (`meta_pages.publish`) publica **en el momento** y solo en Facebook, y su espacio no tiene Meta conectado.
- **Lo que sí se hizo en Ronda Lista (sesión "Dinamicas Grupales"):** las tareas programadas fueron la **activación** de una campaña de anuncios pagos y una revisión de solo lectura, corridas por el programador de tareas de la app de escritorio. No se encontró un post orgánico programado en lo que se revisó.
- **Camino recomendado:** desde la sesión de escritorio (Claude in Chrome, con la sesión de Meta de la usuaria):
  1. Bajar `sablee-campana` de la rama `ccr-44f0eac3-232uee`.
  2. Abrir `https://business.facebook.com/latest/composer` en pestaña nueva; verificar página **Pastelería Sablee** y destino **Facebook + Instagram feed**.
  3. Subir `piezas/feed/D1_feed_lanzamiento.png` con `file_upload`.
  4. Pegar el caption de "DÍA 1 · 19:30 FEED" de `PARA_COPIAR_Y_PEGAR.md`.
  5. Programar martes 8/12 19:30 (no "Publicar ahora"; sin promoción).
  6. Verificar en `https://business.facebook.com/latest/content_calendar`.
  7. Repetir el día 2 con `D3_feed_detalles.png` (o el Reel).
- **Reglas del procedimiento original:** pedir OK escrito antes de programar; nunca escribir contraseñas (que inicie sesión la usuaria); anotar lo programado en un calendario de publicaciones.
- **A mano siempre:** encuesta, stickers de link, historias, estados de WhatsApp, respuestas.
- **Anuncio pago (opcional, no pedido aún):** `ads_boost_ig_post` puede crear un anuncio a WhatsApp **en pausa**, con inicio programado, una vez publicado el post. Requiere presupuesto diario, días y el OK de la usuaria.

## 8. Reglas de trabajo con esta usuaria
- Español rioplatense, directa. Pidió cosas concretas y rápidas; está justa de tiempo (hay fechas de entrega).
- No confundir sesiones: "Dinamicas Grupales"/"Ronda Lista" son **otro negocio** (otra página de Facebook, otra cuenta). No publicar nada de Sablée ahí ni al revés.
- No publicar, activar anuncios ni gastar sin OK explícito.
- Mantener la veracidad: nada de escasez inventada. "Edición limitada" sí, sin número.
