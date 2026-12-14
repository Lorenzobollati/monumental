import json,datetime,statistics,os,shutil
from pathlib import Path
from PIL import Image
P=Path
now=datetime.datetime.now()
d=[json.loads(x) for x in P('checkpoints/qhd.jsonl').read_text().splitlines()]
frames={a[0]:a for a in d};n=len(frames)
pilot=[json.loads(x) for x in P('checkpoints/pilot.jsonl').read_text().splitlines()]
f=P('reports/benchmark.jsonl');samples=list(map(json.loads,f.read_text('utf-8-sig').splitlines()))
stamp=lambda t:datetime.datetime.fromtimestamp(t).strftime('%H:%M:%S')
first=d[0][2]-d[0][1];end=d[-1][2]
def delta(sec):return str(datetime.timedelta(seconds=int(sec)))
warm=sum(a[1] for a in d)
p=P('checkpoints/qhd')
files=list(p.glob('f*.jpg'));size=sum(f.stat().st_size for f in files)
metrics={'frames':n,'elapsed':delta(end-first),'logged':delta(warm),'average':round((end-first)/n,3),'storage_bytes':size,'first':stamp(first),'last':stamp(end),'production':delta((now-datetime.datetime(2026,12,13,21,7,22)).total_seconds())}
P('reports/stats.json').write_text(json.dumps(metrics,indent=2))
P('reports/RENDIMIENTO.md').write_text(f"""# Registro de ejecución
13/12/2026 · Buenos Aires. Fecha de corte del registro {now:%H:%M:%S}. Duración de la segunda sesión hasta ese control {metrics['production']}. Es tiempo transcurrido, con cálculo desatendido y tareas simultáneas.

Equipo local Windows, Intel Core Ultra 9 185H, NVIDIA GeForce RTX 4090 Laptop GPU de 16.376 MiB. Al inicio de la primera sesión había 11.675 MiB de VRAM y 9,31 GiB de RAM libres de 31,52 GiB utilizables. Espacio disponible inicial 390,22 GiB. Blender 5.3.1, Python 3.14.4 y FFmpeg 7.1.

- Benchmark independiente de {len(samples)} tomas en QHD. Promedio {statistics.mean(a['elapsed'] for a in samples):.3f} s, incluyendo arranque. Estimación inicial {delta(3600*statistics.mean(a['elapsed'] for a in samples))}, {3600*statistics.mean(a['bytes'] for a in samples)/1e9:.2f} GB en JPEG de prueba. La animación por lotes reutiliza recursos.
- Piloto de 600 exposiciones 720p, dos muestras EEVEE. Duración medida de los intervalos {delta(sum(a[1] for a in pilot))}.
- EEVEE QHD nativo, doce muestras, oclusión ambiental y JPG 99. {n} cuadros distintos. Desde {stamp(first)} hasta {stamp(end)}, duración {delta(end-first)}, incluidas recargas y pausas. Intervalos registrados {delta(warm)}. Media real de pared {metrics['average']} s/cuadro. Intermedios {size/1e9:.2f} GB.
- Mínimo de VRAM libre en controles periódicos válidos {min(int(a[3].split(',')[0]) for a in d)} MiB. Las lecturas no son un máximo absoluto. El supervisor espera si observa ≥87 °C o menos de 1.000 MiB de VRAM disponibles. No altera el equipo.
- Disco libre al registrar {shutil.disk_usage('.').free/2**30:.1f} GiB. Sin servicios de cómputo ni licencias de pago.
""",'utf8')
print(metrics)
