from pathlib import Path
import json,time,shutil,os
v=json.loads(Path('RENDER.json').read_text())
q=v['phase']=='qhd';n=v['frames'];m=v['total']
done='Investigación · Modelado · Pruebas · Música'+(' · Piloto' if q else '')
pending='Control del máster y distribución' if q else 'Render QHD · Edición · Control final'
public=Path('reports/published.json').exists()
if q and n==m:done+=' · 3.600 cuadros'
if public:done+=' · Edición · Control · GitHub · Web';pending='Sin tareas de producción pendientes'
cards={'Fase':'Publicado' if public else ('Edición y control' if n==m else v['phase']),'Cuadros':f'{n} / {m}','Pendientes':m-n,'Segundos por cuadro':v['seconds_frame'],'Minutos estimados':v['eta_min'],'Disco libre (GiB)':round(shutil.disk_usage('.').free/2**30,1),'GPU libre (MiB) y °C':v['gpu_free_MiB_temp_C'],'Fuentes y enlaces':len(Path('sources/catalog.csv').read_text('utf-8-sig').splitlines())-1,'Fotos y cortes locales':sum(len(list(Path(d).glob('*.jpg'))) for d in ['historical_photos','blueprints']),'Actualización':time.strftime('%Y-%m-%d %H:%M:%S') if public else v['updated']}
p=Path('checkpoints/master2_error.log')
err=[a[:140] for a in p.read_text(errors='ignore').splitlines() if 'Error:' in a][-3:] if p.exists() else []
gallery=''.join(f'<img src="{p.as_posix()}">' for p in sorted(Path('renders').glob('*.jpg')))
html='''<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><meta http-equiv=refresh content=30><title>Monumental / Control</title><style>body{background:#151719;color:white;font:17px system-ui;margin:5vw}h1{border-left:6px solid #f23;padding-left:20px}section{display:grid;grid-template-columns:repeat(auto-fit,minmax(235px,1fr));gap:18px}b{display:block;font-size:25px}img{width:100%}progress{width:100%;accent-color:#f23}</style><h1>MONUMENTAL</h1>'''
html+=f'<p>Completado · {done}</p><p>Próximo · {pending}</p><progress max={m} value={n}></progress><section>'+''.join(f'<p>{k}<b>{x}</b></p>' for k,x in cards.items())+'</section>'
html+=f'<p>Errores registrados · {len(err)}</p><h2>Último cuadro</h2><img src="checkpoints/{v["phase"]}/f{(n-1)*(1 if q else 6)+1:04}.jpg"><h2>Pruebas</h2><section>'+gallery+'</section>'
if public:html+='<p><a style="color:white" href="documentary/Monumental_Master_1440p.mp4">Ver película</a> · <a style="color:white" href="references/index.html">Archivo privado</a></p>'
Path('panel.html').write_text(html,'utf8')
