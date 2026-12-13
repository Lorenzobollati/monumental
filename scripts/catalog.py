from pathlib import Path
import json,csv
src={}
for group in ('context','links','updates','library'):
 src.update(json.loads(Path('sources/'+group+'.json').read_text('utf-8-sig')))
rows="""m3|River Plate|s/f|1934–2026|A|Compra, inicio, herradura, títulos, cambio de nombre|83.950 m² · 32 m · pista 400 m|Fechas de aforo y denominación discutidas
a1|GCBA Comuna 13|2013-03-14|1935–1978|B|Concurso, autoría y restricción de fondos|—|Usa nombre posterior al narrar 1938
o1|Archivo General de la Nación, Legado 11|2018-06|1938|A|PDF 30, paisaje y accesos en la inauguración|—|Una vista no mide la totalidad
o0|Estadios de Argentina|s/f|1936–1998|B|Secuencia de once imágenes, algunas atribuidas a Museo River|—|Leyendas este y 1979 imprecisas
r6_0|Micozzi y Pello, DeporTEA, entrevista a Jorge Aslan|2019-03|1935–1998|A|Hallazgo Mundial, pp. 57–62, concurso, oficinas, obras del Mundial y palcos|—|Distinguir testimonio y documentación de obra
unlp|Biblioteca de Ingeniería UNLP|s/f|Década de 1930|D|Pista bibliográfica sobre La Ingeniería y Obra Estadio Club Atlético River Plate de Aslan y Ezcurra|—|Catálogo indexado, ejemplar no consultado
bcra|BCRA|s/f|1934–1936|B|Arquitectura argentina en la numismática, compra y préstamo|—|Fuente secundaria
l0|Cámara de Diputados|2015|1936–1978|C|Expediente 4779-D-2015, extracto indexado|—|Fecha y unidad del hormigón dudosas, excluidas
a0|tuRiver, reproducción atribuida al estudio|2021-11-30|Anteproyecto posterior|C|Cortes de cuatro tribunas|—|No son planos de 1935
a2|Aslan y Ezcurra, memoria de anteproyecto|s/f|Anteproyecto posterior|B|Programa de remodelación y niveles propuestos|+15,50 en San Martín|No transferir cotas a obra real
m0|Andrés Burgo, TyC Sports|2025-07-02|1958–2005|B|Colonia, Brown, Sívori y actas sobre sectores|—|Octubre de 1986 frente a noviembre en m3
geo0|SEDICI UNLP|s/f|Etapa previa a la reforma|B|Plano de accesos, p. 85|—|Orientar antes de interpretar izquierda y derecha
geo3|Tangol|s/f|Actualidad|B|Accesos por Figueroa Alcorta y Udaondo|—|Accesos operativos variables
sat|Esri World Imagery|s/f|Posterior a 2023|B|Teselas a escala 17, orientación y huella|≈ 0,98 m por píxel|No se identificó día del vuelo
his4|StadiumDB|s/f|1977–2023|B|Obra norte, marcador y propuestas no ejecutadas|—|Fecha fin 1977 frente al período 1977–78 de Jorge Aslan
r5_1|Infobae|2009-07-29|2002–2009|B|Juntas de dilatación, pintura, iluminación y barandas|—|No detalla todos los años
r4_4|River Plate|2018–2019|2019|A|Memoria PDF 28. Vestuario y aforo 70.074|+20 % en vestuario|Base 66.266 frente a 65.860 de p1
ab1|Groundsman Sport, coordinador del campo|2021-07-21|1977–2021|A|Secuencia, napas, grava, SIS, riego, siembra|105 × 68 m · 111 × 74 m · −1,80 m · 3 m · 35.000 m³ · Ø 250 mm|Volumen aproximado
ab2|Infobae|2020-12-22|2020|B|Fotografías, fosas y cámara pluvial|1,9 m|Se prefiere 1,80 por af4 y ab1
j0|Nuevo Diario Web|2020|2020|B|Obra en curso y tratamiento freático|—|Contexto de obra
af4|River Plate|2020–2021|2020–2021|A|Memoria PDF 33–37. Pista, riego, hallazgos, aireación y fibra|−1,80 m · 35 aspersores · 5 % fibra|Sin perfil ejecutivo
d0|IDOM|s/f|2020–2023|A|Alternativas, geotecnia SRK, SIS, BMA, AHF y Mackinlay Vignaroli, túnel|—|Imágenes de proyecto
g4|IDOM|s/f|2020–2023|A|Alcance de la reforma|—|Mismo autor que d0
c0|River Plate|2021–2022|2021–2022|A|Memoria PDF 5–8. Cambio de nombre, avances, drenaje y climatización|—|Alcance comprometido
c1|River Plate|2022–2023|2023|A|Memoria PDF 45. Inferiores, cabeceras populares y palcos|Más de 1.400 m² de circulación|Celebración conjunta posterior a habilitación parcial
letters|Jujuy al Momento|2023|2023|B|Crónica gráfica indexada de inscripciones en San Martín, Sívori y Centenario|—|Contraste visual con d0
p0|River Plate|2025-03-17|2019–2025|A|Secuencia de aforos y pantalla perimetral|488 × 0,9 m · 85.018|Se prioriza sobre m3
p1|River Plate|2025|2019–2025|A|Memoria PDF 41, 83.198 en febrero 2023 y 84.593 en junio|29.458 en las cuatro inferiores|Discrepa la base 2019 con r4_4
r4_0|River Plate|2026-07-08|2026|A|Inicio de desmontaje de la pantalla, continuidad de la cinta|—|Dos pantallas futuras excluidas
ae2|River Plate|2026-10-01|2026|A|Excavación y hormigonado, plan de 214 fundaciones|19–30 m · 17.000 m³ previstos|No es el movimiento del campo de 2020
k0|River Plate|2026-11-13|2026|A|Acceso principal y grúa|11,5 m de alero previstos|Anuncio de etapa
k2|Infobae|2026-11-14|2026|B|Ingreso a la obra|—|Complementa k0
ae1|River Plate|2026-11-17|2026|A|Apoyos provisorios y vigas en Belgrano|22 apoyos|Traslado posterior de luminarias
k1|River Desde La Tribuna|2026-11-19|2026|B|Avances en tribunas altas|—|Contraste ae1
screen_1|River Plate|2026-12-02|Noviembre–diciembre 2026|A|Parte del 1 y 2, retiro de media estructura metálica y 13 pilotes adicionales|—|Sin cota diaria de avance posterior
aa1|AS|2026-12|2026–2027|B|Presupuesto futuro|—|No prueba terminación
ref|Krish Nerkar|s/f|Método|A|Casa de Llum, evidencias, cámaras y registro|—|Sin material reutilizado
web|Krish Nerkar|s/f|Presentación|A|Portada y archivo de la película|—|Referencia
h2|YouTube Drop|s/f|Lenguaje visual|C|Catálogo de cortos, How Microwaves Work|—|Referencia indirecta
h1|YouTube|s/f|Lenguaje visual|C|Breakdown de animación|—|Sin uso de fotogramas
i0|Centro de ayuda de X|s/f|Entrega|A|Web estándar 140 s, 512 MB|1.920 × 1.200 máximo horizontal|Varía según plan
github|GitHub Docs|s/f|Entrega|A|Límite individual de Release menor que 2 GiB|—|Variable
pages|GitHub Docs|s/f|Entrega|A|Sitio publicado hasta 1 GB|—|Variable"""
fields='id institución fecha período confianza información dimensiones discrepancias url derechos'.split()
with open('sources/catalog.csv','w',encoding='utf-8-sig',newline='') as f,open('FUENTES.md','w',encoding='utf8') as md:
 w=csv.writer(f);w.writerow(fields)
 print('# Fuentes y trazabilidad · 13/12/2026\n\nCatálogo anotado. A = primaria o directa, B = secundaria o interpretación, C = contextual, D = pista sin verificar. s/f indica fecha editorial sin confirmar. Solo enlaces. No se presume permiso de redistribución. Las claves auxiliares de las búsquedas no incluidas en el catálogo no sustentan afirmaciones.\n',file=md)
 for line in rows.splitlines():
  a=line.split('|');k=a[0];assert len(a)==8
  w.writerow(a+[src[k],'Consulta y enlace. Derechos de sus titulares.'])
  print(f'- **{k}** [{a[1]}]({src[k]}) · {a[2]} · {a[4]}. {a[5]}. {a[6]}. {a[7]}.',file=md)

