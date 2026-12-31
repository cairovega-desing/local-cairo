# Reel «Utopía», de Tomás Moro: guion completo

Vertical 9:16, unos 50 s. Los primeros 10 s ya están animados en los dos estilos.
La locución de 0 a 46 s está en `voz_guia_completa.mp3`; sobra tiempo para pausas sin pasar del minuto.

## Texto

**Gancho y presentación (0–10 s, animado)**
> ¿Te imaginás un país donde el oro se usa para hacer orinales?
> Tomás Moro, un abogado inglés, lo imaginó hace quinientos años.
> Y le puso un nombre que todavía usás: **Utopía**.

**La idea (10–23 s)**
> Es una isla sin propiedad privada.
> Las puertas no tienen cerradura, y cada diez años las casas se sortean.
> Se trabaja seis horas por día.
> ¿Y las cadenas de los esclavos? También son de oro.
> Porque si el oro da vergüenza, nadie mata por él.

**El giro (23–39 s)**
> Pero Moro no hablaba de una isla. Hablaba de Inglaterra: ahí echaban a los campesinos para criar ovejas, y ahorcaban al que robaba para comer.
> Ojo: su mundo perfecto también tenía esclavos, y para viajar había que pedir permiso.
> Por eso el nombre es una trampa. En griego, utopía quiere decir: **no lugar**.

**Cierre (39–46 s)**
> Años después, Moro desafió a su rey, y le cortaron la cabeza.
> ¿Vos vivirías en Utopía? Te leo en los comentarios.

## Qué se ve en cada parte

| Segundos | Estilo 1: vectorial («Sauron») | Estilo 2: collage Vox |
|---|---|---|
| 0–3 | Corona gigante, «TESORO REAL»; gira y es un orinal. Sello «ORINAL», la figurita cae | Isla sobre sol rojo, monedas, orinal de oro que cae. «Oro puro» / «¿orinal?» |
| 3–6,4 | Moro colosal sube tras el horizonte, se le encienden los ojos y la isla aparece en su pecho. «AÑO 1516» | Papel rojo rasgado, retrato de Moro, islita-idea, contador 2026→1516 |
| 6,4–10 | Zoom a la isla: noche dorada, barco, seis fichas «?» que forman UTOPÍA | Composición final: Moro mira la isla, barco, cinta «?» que pasa a «Utopía» |
| 10–12 | Cercos entre las casas que se hunden en la tierra. Etiqueta «SIN DUEÑOS» | Escritura de propiedad partida al medio |
| 12–16 | Puertas que se abren en fila; las casas giran como bolillero | Llave tachada con marcador; casas recortadas dentro de un bombo de lotería |
| 16–18 | Reloj gigante: 6 porciones de 24 se encienden. «6 HORAS» | Reloj recortado con un tramo pintado de amarillo |
| 18–23 | Cadena dorada en contraluz; el brillo se apaga y nadie se agacha a buscarla | Cadena de oro (único color) sobre manos en blanco y negro |
| 23–30 | El reflejo de la isla en el agua es Londres. Ovejas de ojos rojos avanzan, casas se apagan | Mapa de Inglaterra; ovejas recortadas que tapan un pueblo. «Ovejas que comen hombres» |
| 30–35 | Se abre el plano: hay grilletes en la sombra; un sello «PERMISO» cae sobre el barco | Pasaporte sellado; la cinta «Perfecto» se rasga |
| 35–39 | Las letras se separan: OU (no) + TOPOS (lugar); la isla se hace niebla | Ficha de diccionario: *ou* + *topos*; la isla se despega y deja el hueco |
| 39–43 | Sombra de un rey con corona, hacha en contraluz, corte a negro | Enrique VIII recortado; el retrato de Moro se rasga a la altura del cuello |
| 43–46 | Vuelve el orinal de oro frente a la isla (cierra el círculo) | Vuelve la composición del segundo 10, con «¿Vivirías acá?» |

## Por qué está armado así (tomado de los dos reels de referencia)
- **Pregunta «¿y si…?» → autor → nombre de la obra**, todo antes del segundo 10. Es la misma apertura que el reel de Sauron.
- **Algo nuevo en pantalla cada 1–2 s**, dentro de una escena que evoluciona en vez de cortar.
- **Subtítulo palabra por palabra**, con la palabra clave en rojo (estilo 1). En el estilo Vox manda la cinta amarilla y el subtítulo es chico.
- **Vox:** papel viejo, sol rojo con trama, recortes en blanco y negro que entran de a uno y un solo objeto dorado. Los recortes se mueven a 12 cuadros por segundo.

## Datos comprobados en el libro
Traducción inglesa de Burnet, Project Gutenberg n.º 2130: orinales y cadenas de oro, seis horas de trabajo, casas por sorteo cada diez años, puertas que cualquiera puede abrir, pasaporte para viajar, esclavos, ovejas que «devoran hombres» y ladrones ahorcados.
No salen del libro: «nadie mata por él» es una interpretación, y el «no lugar» y la ejecución de Moro (1535) son datos históricos conocidos.

## Cómo volver a renderizar
```bash
cd fuente && python3 audio.py && node render.js estilo1_vector.html v1.mp4 60 && node render.js estilo2_vox.html v2.mp4 30
```
Después se une cada video con `audio1.wav` o `audio2.wav` usando ffmpeg.
Voz: Piper `es_AR-daniela-high`. Retrato, isla, barco y orinal del estilo Vox: imágenes generadas con IA (Figma). Música y efectos: generados por código.
