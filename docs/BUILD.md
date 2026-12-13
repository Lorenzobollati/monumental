# Render local / Local build

Configuración probada · Windows, Blender 5.3.1 instalado en Program Files, Python 3.14, FFmpeg 7.1 con drawtext, libx264 y ffprobe en PATH, fuentes Arial del sistema, NVIDIA con nvidia-smi. Usar una copia limpia del proyecto. Los lotes generan archivos con nombres estables y reemplazan resultados del proyecto. Para conservar ediciones manuales trabajar en otra copia.

Tested on Windows with the tools above. Work in a fresh checkout. Keep manually edited files separate. Rebuilding replaces generated outputs. No authentication or cloud rendering required.

```powershell
python -m pip install numpy Pillow
python scripts/setup.py
python scripts/runner.py build
python audio/score.py
python scripts/runner.py test
python scripts/runner.py bench
python scripts/render.py draft
python scripts/render.py master
python scripts/review.py documentary/Monumental_Master_1440p.mp4
python scripts/stills.py
```

**Windows** · Reconstruir.bat genera escenas y audio. Piloto.bat renderiza cada sexto cuadro en 720p y arma una película de control a 24 fps. Renderizar.bat y Reanudar.bat producen la secuencia completa nativa, reemplazan el piloto por una copia de revisión fluida del máster y montan las versiones sociales. El piloto de baja frecuencia no es la versión final. No lanzar dos instancias concurrentes. El panel local se actualiza con RENDER.json. Mantener suficiente espacio para los cuadros, conversiones y copias.

**Recovery** · Renderizar.bat and Reanudar.bat both resume missing or truncated JPEG frames. The draft uses every sixth frame. The final 720p file is generated from the full 24 fps master. Never mix cached frames between edits. Use a new checkout after geometry changes. Re-run python scripts/finish.py master if only the encoding stage failed. The three Blender studies share all geometry and time keys. Open the desired study and use the active camera or timeline markers. Typography and music are added in post.

**Archivos de investigación** · Solo para auditoría local. python -m pip install requests beautifulsoup4 pymupdf y luego python scripts/collect.py, python scripts/collect.py updates y python scripts/plates.py. El acceso a enlaces históricos cambia y algunas páginas rechazan descargas automáticas. Ninguna descarga es necesaria para renderizar. Los documentos de terceros no se publican. Para revisar las copias de distribución usar scripts/sanitize.py con Python 3.14 y scripts/check_blend.py desde Blender en modo background.

**Web** · python scripts/runner.py webmesh genera los cuatro archivos binarios a partir de las mallas. python scripts/deliver.py verifica las películas y prepara el archivo de reproducción en website. Para probar la página usar python -m http.server 8090 --bind 127.0.0.1 --directory website. Las pruebas opcionales sitecheck.py y viewcheck.py emplean Playwright con Edge. Los enlaces públicos se sirven desde la raíz de la rama gh-pages. No se requiere backend.
