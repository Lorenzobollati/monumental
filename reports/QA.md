# Ensayos de imagen y continuidad
## Pruebas antes de la secuencia final
La primera [hoja técnica](primera.jpg) se renderizó en EEVEE a 512 × 288. Se veía el bloque de ingeniería suspendido sobre el barrio, la base de la excavación era del color del pavimento y la iluminación final perdía el detalle del césped. Se aisló el corte en un estudio oscuro, se añadió la capa de tierra y se redujo la potencia del área de luz.

El [primer pase QHD](segunda.jpg) reveló una interferencia entre dos caras del perímetro y del césped. La cámara pasó a recortar desde 2 m y se aumentó la separación de esas superficies. En el ensayo posterior ya no se veían las manchas del campo. Los primeros ensayos conservados muestran etapas de desarrollo, con un tablero de Sívori que ya no corresponde al final de la película.

Se verificó un [piloto](Monumental_Preview_720p.jpg) con toda la duración a 720p, muestreado cada seis cuadros, antes del máster. Se retocaron asientos, motivos de tribuna, estacionamiento, toma baja, apoyos e iluminación. El corte final usa todas las exposiciones a 24 fps. Los 1.593 objetos del primer corte de Blender incluyen componentes ocultos fuera de época. Se reabrieron las tres escenas de distribución sin bibliotecas enlazadas. Se comprobaron los marcadores, cambios de visibilidad y puntos de butacas a nueve tiempos.

## Controles nativos del primer corte
- [1938, 1958 y 1978](frame1801.jpg). Se preservan los pórticos y las gradas existentes. La herradura original queda abierta a Sívori y el anillo se completa por etapas. Se contrastaron las fotos de Estadios de Argentina y la entrevista ilustrada de DeporTEA. La curva de las bandejas y los colores son aproximaciones.
- [Excavación y capas](frame2857.jpg). El perfil técnico se lee sin interferencia con la ciudad. Las tuberías se adelantan hacia el observador para distinguirlas. Las partículas y flechas son ilustrativas.
- [Inferiores y cierre de obra](frame3577.jpg). Aparecen las nuevas cabeceras, la renovación de butacas, grúa y apoyos. El tablero se retira durante 2026. El último estado no tiene techo terminado.
- [Visor simplificado](viewer.jpg). Se verificaron las cuatro cargas y el cambio de modelo con un navegador local.
- [Montaje actualizado](final.jpg). En el recorrido de control de 12 fotogramas consecutivos (822–833), el detector de diferencias no emitió advertencias. Se conserva el [registro](continuidad.json). En tomas aceleradas pueden verse pequeños saltos por incorporación discreta de módulos y aliasing en líneas y barandas. Se efectuó control visual por muestreo, sin certificar ausencia de toda colisión en geometría oculta.
- [Mediciones de salida](media.json). Se registran códecs, dimensiones, conteos, duración, tamaño y SHA-256. La versión sin narración y el máster son idénticos porque solo se usa música. [Vertical](vertical.jpg) reencuadra los originales sin cortar el contador horizontal. 

## Release review
The low-resolution inspection led to a separate studio for the cutaway. Full-size tests revealed depth conflicts on the turf. Geometry and camera clipping were corrected before the final sequence. The northern scoreboard was removed in the closing shot after checking River's December report. Shot sampling checks readability and continuity. The simplified structural system is unsuitable for construction. See the linked raw metrics and Spanish report above.

## Segundo corte
[Prueba inicial](look1.jpg) y [segunda prueba](look2.jpg). Los acopios originales parecían bloques y las huellas eran demasiado altas. Se generaron superficies radiales con irregularidad y bordes enterrados. Se redujo el relieve del dibujo de los neumáticos y se añadió carga al cazo. Se comprobó el giro y la caída sobre la caja por muestreo. Las tres copias saneadas abrieron en Blender con 3.645 objetos, 37 materiales y cuatro grupos de nodos. Los 77.358 puntos finales siguen presentes. Ver [estudio de obra](../docs/OBRA.md).
