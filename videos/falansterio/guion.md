# Reel «El falansterio», de Charles Fourier: guion completo

Vertical 9:16, 2:13 con la voz de Nathan. Mismo objetivo y estructura que el de *Utopía*: gancho con un problema que tiene casi todo el mundo, la idea bien explicada, el lado oscuro y una pregunta final.
El texto limpio para pegar en ElevenLabs está en `voz.txt` (sin títulos, para que la voz no los lea).

## Texto

**1. Gancho y presentación (0:00–0:21)**
> ¿Te imaginás vivir en una sociedad donde trabajar no sea aburrido?
> Sin contar las horas. Sin odiar los lunes.
> Charles Fourier la diseñó hace doscientos años. Y conocía el problema: de chico juró odiar el comercio para siempre... y terminó trabajando en eso.
> Le puso un nombre rarísimo: **falansterio**.

**2. Por qué nos aburrimos (0:21–0:43)**
> ¿Por qué nos aburrimos? Según él, por hacer siempre lo mismo.
> Tenemos una «pasión mariposa»: necesitamos ir de una cosa a otra.
> El entusiasmo dura una hora y media. Dos, como mucho.
> Por eso, ahí cambiás de tarea unas ocho veces por día, con gente a la que le gusta lo mismo.
> A las cinco, el establo. A las siete, el jardín.

**3. Qué es un falansterio (0:43–0:55)**
> ¿Y dónde pasa todo esto? En un palacio para mil seiscientas personas.
> Casas, talleres y comedores, unidos por galerías con calefacción.
> Ricos y pobres, juntos. A propósito.

**4. El trabajo sucio y la idea (0:55–1:18)**
> Pero... ¿quién junta la basura? Los chicos. Y les encanta.
> Si les gusta ensuciarse, pensó Fourier, que sirva para algo.
> Los llamó «las Pequeñas Hordas». Limpian lo que nadie quiere limpiar, y para ellos es un honor.
> Ahí está la idea: **no cambies a la gente para que aguante el trabajo. Cambiá el trabajo para que le guste a la gente**.

**5. La plata y la libertad (1:18–1:36)**
> ¿Y el sueldo? No hay: sos socio.
> De cada doce monedas, cinco van al trabajo, cuatro al que puso el dinero y tres al talento.
> Y si sos pobre, igual tenés comida, ropa y techo garantizados.
> Y escribió que una sociedad avanza cuando avanza la libertad de las mujeres.

**6. El lado oscuro (1:36–1:49)**
> Entonces, ¿es perfecto? No tanto.
> Te levantás a las tres y media de la mañana.
> Fourier también anunció que el mar iba a tener gusto a limonada.
> Y, sin ninguna gracia, escribió ataques contra los judíos.

**7. Qué pasó y cierre (1:49–2:13)**
> Nunca vio funcionar su palacio. En Estados Unidos lo intentaron unas treinta veces, y casi nunca duró.
> Pero en Francia, un fabricante de estufas hizo su propia versión, y fue cooperativa hasta mil novecientos sesenta y ocho.
> Y la pregunta sigue viva: si pudieras cambiar de trabajo cada dos horas, ¿cuáles elegirías?
> Te leo en los comentarios.

## Video
- `falansterio_vectorial.mp4`: video completo en estilo vectorial, con voz y efectos de sonido, **sin música**.
- `musica/vals_mariposa.mp3`: música original, hecha para este video. Calla en la parte del antisemitismo.
- `musica/prueba_con_voz.mp3`: 50 segundos de voz, efectos y música juntos.

Solo se hizo el estilo vectorial; la columna «collage» de abajo queda como idea.

**Cómo se rehace** (desde `videos/`):
```bash
RAIZ=$PWD DUR=132.8 node utopia/fuente/render.js falansterio/fuente/vector.html mudo.mp4 30
python3 falansterio/fuente/musica.py temporal musica.wav
python3 falansterio/fuente/audio.py mezcla.wav --musica=musica.wav   # sin --musica: solo voz y efectos
```
Después se nivela el audio a −14 LUFS y se une con el video.
Las escenas están en `fuente/escenas.js`, los dibujos en `fuente/dibujos.js` y el momento de cada palabra en `fuente/voz.json`.

**Créditos:** voz «Nathan» de ElevenLabs. Varios íconos son de [game-icons.net](https://game-icons.net), con licencia CC BY 3.0: hay que nombrarlos en la descripción («Íconos: game-icons.net, CC BY 3.0»). Instrumentos: MuseScore_General (licencia MIT).

## La idea en una frase
Para Fourier, la gente no es vaga: se aburre. Si cada persona elige tareas que le gustan, las hace en grupo y cambia antes de cansarse, el trabajo deja de ser un castigo. El falansterio es el edificio pensado para que eso funcione.

## Cómo se mantiene la atención
- El gancho ataca un problema común: aburrirse en el trabajo. Enseguida se ve que Fourier también lo sufría.
- Lo de los chicos y la basura aparece cerca de 0:55 como **segundo gancho**, justo cuando la atención suele caer.
- Cada parte abre con una pregunta corta: «¿Y dónde pasa todo esto?», «¿quién junta la basura?», «¿Y el sueldo?».
- La imagen cambia cada 2 o 3 segundos y cada número aparece grande en pantalla.
- El tono baja de golpe en «sin ninguna gracia»: la música se corta y no hay chiste visual.
- La pregunta final es fácil de contestar: invita a comentar una lista de trabajos.

## Qué se ve en cada parte
| Parte | Estilo 1: vectorial oscuro | Estilo 2: collage tipo Vox |
|---|---|---|
| 1 | Oficina gris con filas de siluetas idénticas y un reloj que casi no avanza; de golpe entra luz naranja y todo se mueve. Fourier niño levanta la mano para jurar; corte: Fourier adulto detrás de un mostrador. Letras: FALANSTERIO | Persona bostezando frente a un reloj; la hoja «LUNES» se arranca del calendario. Retrato de Fourier con el sello «LO JURO» y, encima, un delantal de vendedor. Cinta con el nombre |
| 2 | Una mariposa de luz sale del pecho de una silueta y vuela de tarea en tarea. Una llama se apaga a la hora y media y se enciende con cada cambio | Mariposa de papel que se posa en cada recorte: vaca, planta, zanahoria. Medidor de ganas que baja y sube. Sello «×8» |
| 3 | El palacio se enciende ventana por ventana y la cámara recorre la galería. Siluetas de ricos y pobres comparten la misma mesa | Plano del edificio dibujado con lápiz, con carteles: casas, talleres, comedores. Número gigante: «1.600» |
| 4 | Montaña de basura a contraluz; los chicos la conquistan como un ejército heroico, con palas y escobas. Frase clave a pantalla completa | Recorte de un nene feliz con una pala y cinta amarilla: «¿Les encanta?». Desfile con baldes y medallas. «Gente» queda quieta y «trabajo» se da vuelta |
| 5 | Doce monedas de oro se separan en 5, 4 y 3. Después, una mujer rompe una cadena | Pila de monedas que se reparte. Recibo tachado: «sueldo». Página con la fecha «1808» |
| 6 | Despertador rojo a las 3:30; mar amarillo con una rodaja de limón. Corte a negro para la última frase | Despertador, vaso con pajita en el mar. La última frase va sola, sobre papel negro y sin adornos |
| 7 | Palacios que se apagan uno por uno; queda uno encendido. Amanecer con una lista en blanco | Mapa con chinches que se tachan; estufa y edificio de Guise. Papel: «Mis trabajos: 1… 2… 3…» |

## Datos comprobados
No pude abrir los libros enteros: esta sesión no tiene acceso a los sitios que los alojan. Comprobé los datos con los pasajes de Fourier que muestran las ediciones digitalizadas y con estudios sobre él. **Antes de publicar una cita entre comillas, conviene mirar la página original.** El guion no pone frases textuales en boca de Fourier: todo está resumido.

| Lo que dice el guion | De dónde sale | Seguridad |
|---|---|---|
| Entusiasmo de una hora y media a dos horas; unos ocho cambios por día | Condiciones del «trabajo atractivo»: [selección en inglés](https://www.marxists.org/reference/archive/fourier/works/ch26.htm), [texto en francés](https://www.philo5.com/Les%20philosophes%20Textes/FourierCharles_Phalanstere.htm) y [Alternatives économiques](http://www.habiter-autrement.org/03_utopies/contributions_03/Charles_Fourier.pdf) | Alta: texto de Fourier |
| 3:30 arriba, 5 establo, 7 jardín, luego segadores y verduras | «Jornada de Lucas en el mes de junio», [texto en francés](https://www.philo5.com/Les%20philosophes%20Textes/FourierCharles_Phalanstere.htm) | Alta: texto de Fourier. Es la jornada de verano |
| De 1.500 a 1.600 personas, de fortunas distintas a propósito | [Fourier, edición de Gallica](https://gallica.bnf.fr/ark:/12148/bpt6k6534069g.texteBrut) | Alta: texto de Fourier |
| Galerías con calefacción | Texto de Fourier sobre la «calle-galería», [en francés](https://www.philo5.com/Les%20philosophes%20Textes/FourierCharles_Phalanstere.htm) | Alta: texto de Fourier |
| Las Pequeñas Hordas y su gusto por la suciedad: dos tercios de los varones y un tercio de las nenas | [*El nuevo mundo industrial*, tomo VI, en Gallica](https://gallica.bnf.fr/ark:/12148/bpt6k5485q.r=vaccine+jenner.langPT.textePage) y [estudio](http://www.charlesfourier.fr/spip.php?article800=) | Alta: texto de Fourier |
| Socios, no asalariados | [Selección en inglés](https://www.marxists.org/reference/archive/fourier/works/ch26.htm) | Alta: texto de Fourier |
| Reparto 5, 4 y 3 sobre 12 | [Estudio con la cita de 1829](https://charlesfourier.fr/spip.php?article42=) | Alta. Fourier lo daba como propuesta provisoria |
| Comida, ropa y techo garantizados | [Pinloche, *Fourier et le socialisme*](https://gallica.bnf.fr/ark:/12148/bpt6k49957d/texteBrut) | Alta |
| Libertad de las mujeres y progreso social (1808) | *Teoría de los cuatro movimientos*: [antología](https://www.encyclopedia.com/social-sciences/encyclopedias-almanacs-transcripts-and-maps/women-19th-century-primary-sources), [Wikiquote](https://fr.wikiquote.org/wiki/Charles_Fourier) | Alta: texto de Fourier |
| Mar con gusto a limonada | *Teoría de los cuatro movimientos*, [edición de la UQAM](https://classiques.uqam.ca/classiques/fourier_charles/theorie_quatre_mouvements/theorie_4_mouvements_pt1.pdf) | Alta: texto de Fourier |
| Ataques contra los judíos | [Cambridge, sobre el antisemitismo socialista](https://www.cambridge.org/core/journals/international-review-of-social-history/article/socialist-antisemitism-defense-of-a-bourgeois-jew-and-discovery-of-the-jewish-proletariat/F77EF1E170DAB7D91DC06927E0903486), [Wikipedia](https://en.wikipedia.org/wiki/Charles_Fourier) | Alta |
| De chico juró odiar el comercio para siempre | [Fourier, «Commerce», en inglés](https://www.marxists.org/reference/archive/fourier/works/ch06.htm) | Alta: lo cuenta él mismo, y dice que tenía siete años. Otras fuentes dan otra edad; por eso el guion dice «de chico» |
| «Pasión mariposa» (*papillonne*) y grupos con un gusto en común | [SKEMA, sobre Fourier y el trabajo](https://knowledge.skema.edu/charles-fourier-work-happiness-health/) | Alta: es un término suyo |
| Empleado de comercio | [Maitron](https://maitron.fr/fourier-charles-fourier-francois-marie-charles/) | Alta |
| Nunca vio funcionar uno: el primer intento, en Condé-sur-Vesgre (1832–1833), fracasó | [Universidad de Poitiers](https://premierssocialismes.edel.univ-poitiers.fr/collection/lacoloniedecondesurvesgre), [Pays d'Yveline](https://yveline.org/la-colonie/) | Alta |
| Unos treinta intentos en Estados Unidos | [Wikipedia, North American Phalanx](https://en.wikipedia.org/wiki/North_American_Phalanx) y [New America](https://www.newamerica.org/insights/in-order-to-form-a-utopian-union/) | Media: la mayoría dice 29 o 30; una fuente aislada dice 300 |
| Godin, fabricante de estufas, y el Familisterio de Guise; cooperativa disuelta en 1968 | [Inventario de Hauts-de-France](https://inventaire-qualif.hautsdefrance.fr/dossier/pdf/4da6d304-5831-42fa-908f-9661b81b486a/ancienne-cite-ouvriere-dite-familistere-godin.pdf), [EPFL](https://www.epfl.ch/campus/art-culture/museum-exhibitions/archizoom/le-familistere-de-godin/) | Alta. Es una versión propia de la idea, no un falansterio exacto |

**Lo que dejé afuera a propósito:**
- Que Fourier esperaba todos los días al mediodía a un millonario que nunca llegó. Se cuenta mucho, pero solo lo encontré en un apunte escolar, sin fuente original.
- La anécdota de la manzana que costaba 14 *sous* en París. La cuenta el propio Fourier, pero habla del comercio y desvía de la idea central.
- Que el número ideal era 1.620, porque Fourier creía que había 810 tipos de personalidad y quería un hombre y una mujer de cada uno ([Universalis](https://www.universalis.fr/encyclopedie/charles-fourier/)). Es un buen dato para responder en comentarios, pero no vi el pasaje original y alargaba el video.
- «Falansterio» viene de juntar *falange* y *monasterio*. Puede ir como cartelito en el gancho.

## Otros ganchos posibles
- «¿Contás las horas para salir del trabajo? Hace doscientos años, alguien diseñó una sociedad para que eso no te pase nunca más.»
- «No sos vago: estás aburrido. Eso pensaba un francés hace doscientos años, y diseñó una sociedad entera para arreglarlo.»
