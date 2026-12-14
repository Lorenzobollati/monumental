"""Generate the two landing pages from the measured render report."""
from pathlib import Path
import json
s=json.loads(Path('reports/stats.json').read_text('utf8'));assert s['frames']==3600
url='https://lorenzobollati.github.io/monumental/'
repo='https://github.com/Lorenzobollati/monumental'
release=repo+'/releases/tag/v2.0.0'
studies=repo+'/releases/tag/estudios-v2'
direct=repo+'/releases/download/v2.0.0/'
for en in (True,False):
 def pick(a,b):return a if en else b
 intro=pick('''In 1938 the north end of River Plate’s new stadium opened toward the river. Twenty years later the lower and middle tiers closed the gap. Look at the skyline. The upper stands only met in time for the 1978 World Cup.

The last third of this film follows a different change in scale. A running track disappears, the pitch moves down and two hidden networks handle water moving in opposite directions.''','''En 1938, la cabecera norte del nuevo estadio de River dejaba ver el río. Veinte años después, la baja y la media cerraron el hueco. Mirá el borde superior. Los dos extremos recién se encontraron para el Mundial de 1978.

El último tercio de la película cambia de escala. Desaparece la pista, baja la cancha y quedan a la vista dos redes que reciben agua desde direcciones distintas.''')
 pages=f"""[![Monumental · Buenos Aires](website/139.webp)]({url})

# MONUMENTAL
### La construcción de una historia   /   1935 — 2026

**Lorenzo Bollati** · Buenos Aires · 02:30 · 1440p · 24 fps · {pick('[Español](README.es.md)','[English](README.md)')}

[**{pick('Watch the film','Ver película')}**]({url}#film)　 /　 [**{pick('Master and social edits','Máster y cortes')}**]({release})　 /　 [**Blender**]({studies})　 /　 [**{pick('Explore in 3D','Explorar en 3D')}**]({url}#study)

{intro}

| 1938 · {pick('The horseshoe','La herradura')} | 1958 · {pick('The lower closure','El cierre parcial')} |
|---|---|
| ![1938](website/040.webp) | ![1958](website/052.webp) |
| **1978 · {pick('The complete ring','El anillo completo')}** | **2026 · {pick('Work in progress','Obra en curso')}** |
| ![1978](website/064.webp) | ![2026](website/145.webp) |

{pick('Compare the fixed camera with [historic views 3–8](https://www.estadiosdeargentina.com.ar/imagenes-antiguas-del-monumental/). The 2026 shot reflects the [December work reports](https://www.riverplate.com/expansion-updates-and-questions). The new roof is not shown as completed.', 'Compará la cámara fija con las [vistas de archivo 3 a 8](https://www.estadiosdeargentina.com.ar/imagenes-antiguas-del-monumental/). La imagen de 2026 recoge los [partes de diciembre](https://www.riverplate.com/expansion-updates-and-questions). El techado sigue en obra.')}

## {pick('The pitch section','El corte del campo')}

![Movimiento de tierra](website/089.webp)

{pick('The second cut follows a hydraulic excavator as it loads a truck. The machines and their trajectories are illustrative. [Surface maps and HDR sky](CREDITS.md) are packed in each study.', 'En el segundo corte la cámara sigue la carga de un camión volcador. Las máquinas y sus recorridos son ilustrativos. Cada estudio incluye los [mapas de superficie y el cielo HDR](CREDITS.md).')}

![SIS Air](website/112.webp)

{pick('The pitch dropped 1.80 m. Excavation reached 3 m below the former playing surface. A bed of gravel with slotted pipes drains rising groundwater to two chambers. A separate system serves the roots above. The drawing exaggerates spacing and illustrates flow paths. [Technical notes in Spanish](engineering/CORTE.md).','La cancha bajó 1,80 m y se excavó hasta 3 m por debajo del césped anterior. La grava y los tubos ranurados recogen el agua de la napa y la conducen a dos cámaras. Otra red drena y airea las raíces. El corte amplía la separación entre capas y simplifica el recorrido del agua. [Ficha técnica](engineering/CORTE.md).')}

## {pick('From photographs to frames','Del archivo al fotograma')}

{pick('Codex assisted research and procedural programming. Club reports, archive photography and an interview with architect Jorge Aslan establish the chronology. A local metric model uses the documented 105 × 68 m field and an aerial footprint. Eighty bays carry stepped rows. Geometry Nodes distribute 77,358 seat instances in the final view. Seats are a visual sample. The club’s 85,018 capacity includes standing areas. Exact 1930s working drawings were unavailable. Structural sections, equipment, construction timing within each period and much of the city are interpretations. The music is synthesized from an original score and is the only audio.','Codex asistió en la investigación y programación procedural. Las memorias de River, las fotos y una entrevista con Jorge Aslan fijan los hitos. La cancha documentada de 105 × 68 m y una vista aérea dan escala al modelo. Ochenta módulos sostienen las gradas. Geometry Nodes distribuye 77.358 instancias de butacas en la vista final. El aforo de 85.018 incluye sectores de pie. Sin planos ejecutivos completos de los años treinta, las secciones, maniobras, tiempos dentro de cada etapa y parte del entorno son interpretativos. Solo se escucha una partitura original sintetizada.')}

| {pick('Frames','Cuadros')} | {pick('Render window','Tiempo de render')} | {pick('Wall time per frame','Media por cuadro')} | {pick('Session to measurement','Sesión hasta el control')} |
|---:|---:|---:|---:|
| 3 600 | {s['elapsed']} | {s['average']} s | {s['production']} |

{pick('Wall time includes breaks and reloads. Session time includes unattended computation.','La medición incluye pausas y recargas. La sesión incluye el cómputo desatendido.')}

[Blender 5.3.1 / Windows](docs/BUILD.md) · [Storyboard](docs/STORYBOARD.md) · [{pick('Sources','Fuentes')}]({pick('SOURCES.md','FUENTES.md')}) · [CSV](sources/catalog.csv) · [{pick('Accuracy','Precisión') }](reports/PRECISION.md) · [QA](reports/QA.md) · [{pick('Performance','Rendimiento')}](reports/RENDIMIENTO.md) · [{pick('Credits','Créditos')}](CREDITS.md)

{pick('Download any Blender file from the studies release, open it and scrub the timeline. Three entry frames share the same scene. For a clean build install the dependencies in the build notes and run Reconstruir.bat, then Renderizar.bat. Reanudar.bat resumes incomplete frames.','Descargá un archivo de los estudios, abrilo en Blender y recorré la línea de tiempo. Las tres vistas comparten escena. Para regenerar el proyecto instalá las dependencias de la guía y ejecutá Reconstruir.bat y Renderizar.bat. Reanudar.bat retoma cuadros pendientes.')}

[![{pick('Contact sheet','Hoja de contacto')}](reports/final.jpg)]({url})

[MP4 / QHD]({direct}Monumental_Master_1440p.mp4) · [MP4 / 720p]({direct}Monumental_Preview_720p.mp4) · [JPEG / QHD]({direct}Monumental_Fotogramas.zip)
"""
 Path(pick('README.md','README.es.md')).write_text(pages,'utf8')

