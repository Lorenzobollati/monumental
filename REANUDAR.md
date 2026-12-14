# Segunda edición · 13/12/2026

El lote local terminó y los 3.600 cuadros están en checkpoints/qhd. El máster es documentary/Monumental_Master_1440p.mp4. La partitura instrumental se genera con audio/score.py. El primer corte quedó separado en checkpoints/v1 y en las carpetas con sufijo _v1. Se conservan ambos pilotos en checkpoints/Pilot.mp4 y checkpoints/Pilot2.mp4.

- Último proceso de render finalizado. Registros en checkpoints/master2.log y checkpoints/master2_error.log. RENDER.json corresponde a la segunda edición.
- Reanudar.bat recupera cuadros pendientes de la misma edición. Para cambiar geometría, materiales o cámara usar una copia limpia y Reconstruir.bat antes de Renderizar.bat. [Configuración](docs/BUILD.md).
- Para montar con los cuadros actuales, ejecutar python scripts/finish.py master. Para regenerar cortes, python scripts/social.py. Para comprobar y empaquetar, python scripts/deliver.py y python scripts/sanitize.py. Verificar con python scripts/audit.py antes de publicar.
- Enlaces de distribución en README.es.md. Se puede repetir la comparación de hashes de GitHub con python scripts/remotecheck.py. La página se publica desde la raíz de gh-pages.
- El cierre refleja el parte del 2 de diciembre. Si se obtiene el legajo ejecutivo original, contrastar perfiles y soportes antes de una revisión posterior. El archivo histórico se conserva para consulta privada.
