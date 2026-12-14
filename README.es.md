[![Monumental · Buenos Aires](website/139.webp)](https://lorenzobollati.github.io/monumental/)

# MONUMENTAL
### La construcción de una historia   /   1935 — 2026

**Lorenzo Bollati** · Buenos Aires · 02:30 · 1440p · 24 fps · [English](README.md)

[**Ver película**](https://lorenzobollati.github.io/monumental/#film)　 /　 [**Máster y cortes**](https://github.com/Lorenzobollati/monumental/releases/tag/v2.0.0)　 /　 [**Blender**](https://github.com/Lorenzobollati/monumental/releases/tag/estudios-v2)　 /　 [**Explorar en 3D**](https://lorenzobollati.github.io/monumental/#study)

En 1938, la cabecera norte del nuevo estadio de River dejaba ver el río. Veinte años después, la baja y la media cerraron el hueco. Mirá el borde superior. Los dos extremos recién se encontraron para el Mundial de 1978.

El último tercio de la película cambia de escala. Desaparece la pista, baja la cancha y quedan a la vista dos redes que reciben agua desde direcciones distintas.

| 1938 · La herradura | 1958 · El cierre parcial |
|---|---|
| ![1938](website/040.webp) | ![1958](website/052.webp) |
| **1978 · El anillo completo** | **2026 · Obra en curso** |
| ![1978](website/064.webp) | ![2026](website/145.webp) |

Compará la cámara fija con las [vistas de archivo 3 a 8](https://www.estadiosdeargentina.com.ar/imagenes-antiguas-del-monumental/). La imagen de 2026 recoge los [partes de diciembre](https://www.riverplate.com/expansion-updates-and-questions). El techado sigue en obra.

## El corte del campo

![Movimiento de tierra](website/089.webp)

En el segundo corte la cámara sigue la carga de un camión volcador. Las máquinas y sus recorridos son ilustrativos. Cada estudio incluye los [mapas de superficie y el cielo HDR](CREDITS.md).

![SIS Air](website/112.webp)

La cancha bajó 1,80 m y se excavó hasta 3 m por debajo del césped anterior. La grava y los tubos ranurados recogen el agua de la napa y la conducen a dos cámaras. Otra red drena y airea las raíces. El corte amplía la separación entre capas y simplifica el recorrido del agua. [Ficha técnica](engineering/CORTE.md).

## Del archivo al fotograma

Codex asistió en la investigación y programación procedural. Las memorias de River, las fotos y una entrevista con Jorge Aslan fijan los hitos. La cancha documentada de 105 × 68 m y una vista aérea dan escala al modelo. Ochenta módulos sostienen las gradas. Geometry Nodes distribuye 77.358 instancias de butacas en la vista final. El aforo de 85.018 incluye sectores de pie. Sin planos ejecutivos completos de los años treinta, las secciones, maniobras, tiempos dentro de cada etapa y parte del entorno son interpretativos. Solo se escucha una partitura original sintetizada.

| Cuadros | Tiempo de render | Media por cuadro | Sesión hasta el control |
|---:|---:|---:|---:|
| 3 600 | 0:52:21 | 0.873 s | 1:19:02 |

La medición incluye pausas y recargas. La sesión incluye el cómputo desatendido.

[Blender 5.3.1 / Windows](docs/BUILD.md) · [Storyboard](docs/STORYBOARD.md) · [Fuentes](FUENTES.md) · [CSV](sources/catalog.csv) · [Precisión](reports/PRECISION.md) · [QA](reports/QA.md) · [Rendimiento](reports/RENDIMIENTO.md) · [Créditos](CREDITS.md)

Descargá un archivo de los estudios, abrilo en Blender y recorré la línea de tiempo. Las tres vistas comparten escena. Para regenerar el proyecto instalá las dependencias de la guía y ejecutá Reconstruir.bat y Renderizar.bat. Reanudar.bat retoma cuadros pendientes.

[![Hoja de contacto](reports/final.jpg)](https://lorenzobollati.github.io/monumental/)

[MP4 / QHD](https://github.com/Lorenzobollati/monumental/releases/download/v2.0.0/Monumental_Master_1440p.mp4) · [MP4 / 720p](https://github.com/Lorenzobollati/monumental/releases/download/v2.0.0/Monumental_Preview_720p.mp4) · [JPEG / QHD](https://github.com/Lorenzobollati/monumental/releases/download/v2.0.0/Monumental_Fotogramas.zip)
