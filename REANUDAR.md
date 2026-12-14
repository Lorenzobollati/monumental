# Estado recuperable
Las tres escenas de Blender y los 3.600 cuadros nativos se encuentran completos. Las escenas públicas ya pasaron la limpieza de rutas y la verificación de hash. El render tardó 51 min 55 s con las recargas. El máster verificado es documentary/Monumental_Master_1440p.mp4. La partitura original es audio/Ventana.wav. No se usan voces ni subtítulos.

La edición se realiza con scripts/finish.py master. Revisar checkpoints/run.log y checkpoints/error.log antes de iniciar cualquier otra ejecución. Si el máster está completo y el fallo se limita a cortes promocionales, usar python scripts/social.py, luego python scripts/review.py documentary/Monumental_Master_1440p.mp4 y python scripts/deliver.py. El sitio está en website y las copias de distribución en checkpoints/public. La página se publica desde la raíz de gh-pages.

Para rehacer la obra desde cero usar una copia limpia y Reconstruir.bat. Para recuperar cuadros de la misma versión usar Reanudar.bat sin otro proceso de render activo. No mezclar geometrías con cachés anteriores. Consultar docs/BUILD.md. El piloto temporal de cuatro exposiciones por segundo queda en checkpoints/Pilot.mp4 para comparación interna.

La reconstrucción utiliza la última actualización comprobada del 2 de diciembre. No se completaron en pantalla techo ni quinta bandeja. Si se consigue el legajo original, el siguiente refinamiento sería ajustar las secciones y apoyos aproximados en src/build.py. Todos los materiales de archivo son solo para consulta local.
