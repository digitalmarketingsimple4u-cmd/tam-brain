# Sablée Pastelería · Pan Dulce Artesanal, Edición 01
**Campaña de lanzamiento · 4 días · Instagram + WhatsApp · Precio de lanzamiento $9.990**

> Estado: textos, piezas, guion de Reel y planilla listos. Las piezas tienen un recuadro marcado "FOTO REAL" porque **las dos fotografías no llegaron** (ver §0). Cuando las pongas en `fotos/`, se regeneran con un comando.

---

## 0. Lo que necesito de vos (en orden de urgencia)

Sin esto la campaña no se puede publicar tal cual. Ninguno de estos datos está inventado en las piezas.

| # | Dato | Por qué importa | Dónde entra |
|---|------|-----------------|-------------|
| 1 | **Las 2 fotos originales** | Son el protagonista de todas las piezas | `fotos/foto-1.jpg` y `fotos/foto-2.jpg` |
| 2 | **Usuario de Instagram y número de WhatsApp** | Para el link `wa.me/54…` y el cierre de cada pieza | Bio, caption, sticker de link |
| 3 | **Cómo se entrega:** ¿retiro, envío, zona? | Lo primero que van a preguntar | Respuestas rápidas (§7) |
| 4 | **Cómo se paga y si pedís seña** | Convierte la consulta en pedido | Respuestas rápidas (§7) |
| 5 | **Fecha límite de pedidos y fecha de entrega** (¿antes del 24/12?) | Da urgencia **real** sin inventar escasez | Día 4 |
| 6 | **¿Hay cantidad limitada?** | Si es real, "edición limitada" es un buen argumento. Si no, no se usa | Día 4 |
| 7 | Logo / tipografía de la marca (si existe) | Ahora uso un logotipo de texto provisorio | Todas las piezas |
| 8 | Peso, ingredientes, vida útil (solo si querés comunicarlos) | **No los incluí** porque no están confirmados | Opcional |

**Nombre de las variedades:** en las piezas hablo de "con frutos secos y pasas" y "con chips de chocolate", que es lo que se ve en tus fotos según el brief. Si tienen un nombre propio, pasámelo.

**Fecha:** hoy es martes 8/12, que es feriado. Gente en casa y con el teléfono en mano: buen día para arrancar. Si las fotos llegan tarde, corré el calendario un día; el orden no cambia.

---

## 1. Lógica de la campaña (el embudo)

| Día | Etapa | Pieza | Qué trabaja | Señal de éxito |
|-----|-------|-------|-------------|----------------|
| 1 · Mar 8/12 | Descubrimiento | Feed + 4 historias | Atraer, dar precio, pedir la reserva | Consultas y visitas al perfil |
| 2 · Mié 9/12 | Deseo | Historias con encuesta | Interacción, saber qué variedad atrae | Votos y respuestas |
| 3 · Jue 10/12 | Deseo → confianza | Reel + feed detalles | Mostrar el cuidado en el producto | Reproducciones, guardados, consultas |
| 4 · Vie 11/12 | Conversión | Historias de pedidos | Precio, cómo reservar, cierre | **Pedidos confirmados** |

Regla que ordena todo: **cada pieza termina con una acción concreta** (escribir por mensaje privado), y la métrica que importa es *pedidos confirmados*, no likes.

**Por qué sin "últimas unidades":** no hay dato real que lo respalde, así que no se usa. La urgencia legítima que sí podés usar es la **fecha límite de pedidos** (dato #5) y que es una **edición especial / primera edición**.

---

## 2. Identidad visual (ya aplicada en las piezas)

- **Paleta:** crema `#F6EEDF`, arena `#EBDDC3`, marrón `#4A2F1E`, dorado `#B88A44`; acentos mínimos en verde `#3F5B3A` y rojo `#A63A2E` (el rojo solo para el precio).
- **Tipografías:** serif cálida para títulos (Charter), sans legible para textos (Inter). Gratuitas y de lectura fácil en el celular.
- **Estructura fija:** logotipo arriba · **foto grande como protagonista** · título · una sola acción. Cuatro días con la misma estructura = la gente reconoce la marca al segundo.
- **Zonas seguras en historias:** nada importante en los primeros 250 px ni en los últimos 340 px (Instagram pone encima su interfaz).
- Sin elementos navideños saturados: la calidez la da la paleta, y la Navidad la ponés vos con la foto (madera, textiles, luz cálida).

---

## 3. Día 1 · Lanzamiento (martes)

### Feed 1080×1350 — `piezas/feed/D1_feed_lanzamiento.png`
**Texto en imagen:** ¡Llegó nuestra primera edición de *Pan Dulce Artesanal*! · $9.990 precio de lanzamiento · Escribinos por mensaje privado para reservar el tuyo.
**Foto:** `foto-1` (todas las variedades juntas).

**Caption definitivo:**
```
¡Llegó nuestra primera edición de Pan Dulce Artesanal! 🎄

Es el primer lanzamiento de Sablée Pastelería y lo preparamos con mucho cuidado: formato alto, cubierta de glasé blanco y decoración con frutos secos, pasas y más. Y tenemos una variedad con chips de chocolate 🍫

Precio de lanzamiento: $9.990

Para reservar el tuyo, escribinos por mensaje privado. ¡Te esperamos!

#PanDulce #PanDulceArtesanal #Navidad #PasteleriaArtesanal #Sablee #Argentina
```
*(Hashtags: ver criterio en §9.)*

### Historias 1080×1920 — publicar a las **12:30** (s1, s2) y **20:30** (s3, s4)
| Hist. | Archivo | Texto | Acción manual |
|-------|---------|-------|---------------|
| s1 | `D1_s1_anuncio` | ¡Llegó nuestra primera edición! · Pan Dulce Artesanal · Edición 01 | — |
| s2 | `D1_s2_presentacion` | Formato alto, glasé blanco y mucho detalle · decorado con frutos secos, pasas y más · una variedad con chips de chocolate | — |
| s3 | `D1_s3_precio` | Precio de lanzamiento $9.990 | — |
| s4 | `D1_s4_reservar` | Reservá el tuyo · Escribinos por mensaje privado | Agregar sticker de **link a WhatsApp** (`wa.me/54…`) |

---

## 4. Día 2 · Generar antojo (miércoles)

Foto: `foto-1`, la variedad con chips de chocolate (si el recorte no la muestra bien, ajustá `focus` en `src/build.py`).

| Hora | Archivo | Texto | Acción manual |
|------|---------|-------|---------------|
| 12:30 | `D2_s1_team_chocolate` | ¿Sos team chocolate? | Sticker **encuesta** en el espacio vacío bajo el título. Opciones: **"¡Obvio! 🍫"** / **"Prefiero frutos secos"** |
| 20:30 | `D2_s2_reserva_chocolate` | Team chocolate, reservá el tuyo · Pan Dulce Artesanal · $9.990 | Sticker de link a WhatsApp |

**Seguimiento manual (clave):** a quien vote o responda, escribile un mensaje corto. Es la manera más barata de convertir interacción en consulta:
> "¡Gracias por votar! 🍫 ¿Querés que te reserve uno? Es nuestra primera edición, $9.990."

**Dato que te deja la encuesta:** qué variedad atrae más → anotalo en la planilla (§9) para decidir qué producir en la próxima edición.

---

## 5. Día 3 · Mostrar los detalles (jueves)

### Opción A (recomendada) · Reel — ver guion en §6
Publicar a las **19:30**. Portada del Reel: `piezas/feed/D3_feed_detalles.png` (recortada al centro 4:5 sirve también como publicación de feed aparte).

### Opción B (si no llegás a grabar) · Feed 1080×1350 — `piezas/feed/D3_feed_detalles.png`
**Texto en imagen:** Los detalles hacen la diferencia · Glasé blanco, frutos secos, pasas y una presentación pensada para lucirse en la mesa · $9.990 · ¿Ya reservaste el tuyo?
**Foto:** `foto-2` (primer plano frutos secos + glasé).

**Caption definitivo (A y B):**
```
Los detalles hacen la diferencia ✨

Glasé blanco, frutos secos, pasas y un molde de papel decorado que lo hace lucir en cualquier mesa. Así es nuestro Pan Dulce Artesanal, Edición 01.

Precio de lanzamiento: $9.990

¿Ya reservaste el tuyo? Escribinos por mensaje privado 💬

#PanDulce #PanDulceArtesanal #Navidad #PasteleriaArtesanal #Sablee
```

**Historia complementaria 20:30:** compartir el Reel/post a historias con el texto "¿Ya reservaste el tuyo?" + sticker de link.

---

## 6. Reel de lanzamiento (21 s, 1080×1920)

Cuadros de referencia: `piezas/reel/R1…R6.png` · Borrador armado: `piezas/reel/Reel_lanzamiento_borrador.mp4` (con las fotos reales sale solo; ver §10).

> **Recomendación honesta:** con solo 2 fotos, el Reel se ve como un slideshow. Si podés, grabá **10–15 segundos de video con el celular** (luz de ventana, giro lento alrededor del pan dulce, un corte con cuchillo, un primer plano del glasé). Un video real rinde mucho más que una foto con zoom. El guion sirve para las dos versiones.

| Tiempo | Imagen | Texto en pantalla | Qué hacer |
|--------|--------|-------------------|-----------|
| 0–3 s | Plano general de las variedades | **Llegó la Edición 01** | Gancho: tiene que entenderse sin sonido |
| 3–6,5 s | Foto-1, leve acercamiento | Formato alto, glasé blanco | Lento, sin cortes bruscos |
| 6,5–10 s | Primer plano de foto-2 (frutos secos, pasas) | Frutos secos y pasas | Zoom suave hacia el detalle |
| 10–13,5 s | La variedad con chips | Con chips de chocolate 🍫 | — |
| 13,5–17 s | Presentación / molde de papel | **$9.990** · precio de lanzamiento | El precio sale limpio, grande |
| 17–21 s | Cierre con el producto | Reservá el tuyo · Escribinos por mensaje privado | CTA con voz y texto |

**Locución opcional (si querés hablar, ~15 s, tono cercano):**
> "Llegó nuestra primera edición de pan dulce artesanal. Formato alto, glasé blanco, frutos secos y pasas… y una versión con chips de chocolate. Es el primer lanzamiento de Sablée y sale $9.990. Reservá el tuyo escribiéndonos por mensaje privado."

**Música:** elegí desde la biblioteca de Instagram una pista suave/navideña instrumental, de las que figuran como disponibles para cuentas comerciales. Volumen bajo.
**Subtítulos:** siempre; mucha gente mira sin sonido.
**Caption del Reel:** el de §5.

---

## 7. Día 4 · Impulsar reservas (viernes)

| Hora | Archivo | Texto | Acción manual |
|------|---------|-------|---------------|
| 12:30 | `D4_s1_seguimos` | ¡Seguimos tomando pedidos! · Pan Dulce Artesanal | Sticker de link |
| 20:30 | `D4_s2_precio_reserva` | Precio de lanzamiento $9.990 · Consultá y reservá por mensaje privado | Sticker de link. **Si tenés fecha límite de pedidos (dato #5), agregala en texto** |

Sumá a mano historias con **producción real** (el pan dulce en el molde, empaque, la mesa lista): construyen confianza, que es lo que decide una compra en una marca nueva. No hace falta que sean lindas, hace falta que sean reales.

### Respuestas rápidas (copiá, pegá y completá lo que falta)
Configurá estas en *Respuestas rápidas* de Instagram y WhatsApp Business.

- **Saludo/consulta:** "¡Hola! Gracias por escribirnos 😊 Nuestro Pan Dulce Artesanal Edición 01 cuesta $9.990. ¿Cuántos querés reservar y cuál variedad te gusta más: con frutos secos y pasas o con chips de chocolate?"
- **Cómo reservar:** "Para reservar necesito tu nombre, cantidad y variedad. [COMPLETAR: forma de pago / seña]. Apenas lo confirmemos te aviso."
- **Entrega:** "[COMPLETAR: retiro en ___ / envíos a ___]. Las entregas son [COMPLETAR: fecha]."
- **Seguimiento (si quedó sin responder, al día siguiente):** "¡Hola! ¿Pudiste pensar lo del pan dulce? Si querés te lo reservo 🎄"
- **Confirmación:** "¡Listo, tu pedido quedó confirmado! Cantidad: __ · Variedad: __ · Total: $__. Gracias por ser parte de nuestra primera edición ❤️"

---

## 8. Versiones para estados de WhatsApp (1080×1920) — `piezas/whatsapp/`

Se publican a mano desde el celular. Dos estados por día, **12:30 y 20:30**, así el estado va a tener contenido nuevo sin saturar. Los clientes responden directo al estado, que es la conversión más corta que existe.

| Día | Archivo | Texto |
|-----|---------|-------|
| 1 | `WA_D1_lanzamiento` | ¡Llegó nuestra primera edición de Pan Dulce Artesanal! $9.990 · Precio de lanzamiento. Escribinos por acá para reservar |
| 2 | `WA_D2_chocolate` | ¿Sos team chocolate? Contestá este estado y contanos 🍫 |
| 3 | `WA_D3_detalles` | Los detalles hacen la diferencia. ¿Ya reservaste el tuyo? Escribinos por acá |
| 4 | `WA_D4_seguimos` | ¡Seguimos tomando pedidos! Edición 01 · $9.990. Escribinos por acá y reservá el tuyo |

**Tip:** pasale el primer estado a tus contactos por mensaje directo a 10–20 conocidos que sepas interesados. Para un emprendimiento nuevo, los primeros pedidos casi siempre vienen del círculo cercano.

---

## 9. Publicación, programación y medición

### Qué se programa y qué es manual
| Programable (Meta Business Suite, gratis) | Manual |
|---|---|
| Feed D1 (19:30 del martes) | Encuesta y stickers interactivos |
| Reel o feed D3 (19:30 del jueves) | Respuestas a consultas y votos |
| Historias estáticas (s1, s2, s3 del Día 1; D4 s1) | Historias de producción real |
| | Recordatorios de reserva del Día 4 |
| | Estados de WhatsApp |

Los stickers (link, encuesta) se agregan en la app, así que programá solo lo que no los necesita. Programar no penaliza el alcance orgánico; no hay motivo para evitarlo.

### Horarios de prueba (hipótesis, ajustar con tus estadísticas)
- Historias: **12:30**
- Feed/Reel: **19:30**
- Refuerzo de historias: **20:30**

Después de los 4 días mirá en *Estadísticas > Cuándo están activos tus seguidores* y movelos. Con una cuenta nueva, los datos solo se vuelven confiables con varias publicaciones; no saques conclusiones fuertes de un solo día.

### Hashtags
5–6 por publicación, no más. Mezclá producto (`#PanDulce`, `#PanDulceArtesanal`), temporada (`#Navidad`) y marca (`#Sablee`). Evitá los gigantes (`#food`, `#love`): no te encuentra nadie.

### Qué medir
**Planilla:** `Planilla_seguimiento_Sablee_Edicion01.xlsx`
- **Consultas:** una fila por persona (canal, pieza de origen, variedad, estado, monto, seña, entrega). Con listas desplegables y el monto se calcula solo.
- **Métricas diarias:** alcance, Reels, historias, respuestas, visitas, clics en WhatsApp, consultas, pedidos, ventas. 5 minutos a la noche.
- **Resumen:** pedidos confirmados, ventas, tasa consulta→pedido, qué variedad y qué pieza trae más.

**Cómo leer los resultados:**
| Si pasa esto | Significa | Qué hacer |
|---|---|---|
| Mucho alcance, pocas consultas | El mensaje atrae pero no pide acción | Reforzar CTA, sumar sticker de link, escribir a quien reaccionó |
| Muchas consultas, pocos pedidos | Falta información (precio, pago, entrega) o respuesta lenta | Respuestas rápidas completas, responder dentro de la hora |
| Una pieza trae el doble de consultas | Esa foto/ángulo funciona | Repetirla en la próxima edición |

---

## 10. Cómo se arma todo con las fotos reales

1. Copiá tus dos fotos a `sablee-campana/fotos/` como `foto-1.jpg` y `foto-2.jpg`.
2. Ejecutá:
   ```bash
   cd sablee-campana
   python3 src/build.py && node src/render.js && bash src/reel.sh
   ```
3. Las 20 piezas y el Reel se regeneran con tus fotos.

**Qué foto va en cada pieza (por defecto):** `foto-1` = todas las variedades / chips · `foto-2` = primer plano frutos secos y glasé. Si tus fotos son al revés, intercambiá los nombres. Para reencuadrar un recorte, cambiá `focus` (ej. `"50% 30%"`) y `zoom` en `src/build.py`.

**Reglas que respetan las piezas:** el pan dulce nunca se reemplaza ni se retoca; no hay peso, ingredientes, vida útil ni certificaciones; no hay "últimas unidades". Si querés sumar imágenes de ambientación generadas (mesa navideña, texturas), son un complemento para fondos: la foto real sigue siendo la de la oferta.

---

## 11. Lista de control antes de publicar

- [ ] Fotos reales puestas y piezas regeneradas
- [ ] Usuario de Instagram y link `wa.me/54…` en la bio
- [ ] Respuestas rápidas completas (pago, entrega, fecha límite)
- [ ] Piezas D1 y D3 programadas (19:30)
- [ ] Planilla abierta en el celular
- [ ] Probar el mensaje privado desde otra cuenta
- [ ] Texto revisado: ¿dice algo que no esté confirmado?

---

## 12. Qué pasa después (para que esto sea el comienzo de la marca)

- Guardá las historias destacadas: **"Edición 01"** (producto + precio + cómo reservar).
- Pedile una foto o comentario a cada cliente que reciba su pan dulce (con permiso) para publicar como prueba social.
- Con la planilla, decidí la Edición 02 por datos: variedad más pedida, pieza que más consultas trajo, tasa de conversión.
