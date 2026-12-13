const $=s=>document.querySelector(s)
const en={view:'The stadium in 3D',study:'Interactive study',load:'Open 3D model',rotate:'Drag to rotate. Simplified geometry without individual seats.',film:'Film',archive:'Archive',engineering:'Engineering',subtitle:'Building a history',watch:'Watch film',filmhead:'01  /  The film',window:'A window onto the river',credit:'Original score · La ventana al río',download:'Download master ↗',timehead:'02  /  Building archive',evolution:'The shape of the stands',compare:'Two heights, one axis',slider:'Move the slider to compare 1938 and 1958.',soilhead:'03  /  Engineering',deep:'Below the grass',galleryhead:'04  /  Film stills',gallery:'From foundations to floodlights',methodhead:'05  /  Production notes',method:'The reconstruction',frames:'Frames',refs:'References',sources:'All sources ↗',up:'Back to top ↑',
story:'For twenty years, the gap in the north stand framed the river. The first seats built there in 1958 closed the lower tiers. Look at the skyline. It would take another twenty years for the upper ring to meet.',
soiltext:'The running track used to separate supporters from the touchline. To build closer, River lowered the pitch. Near the Río de la Plata, that meant dealing with water arriving from two directions. The cutaway exaggerates the layers for clarity.',
surface:'The playing surface moved down. Stitched fibres reinforce living turf over a mix of sand and peat.',
gravel:'Slotted pipes sit in 30 cm of gravel between geotextiles. Groundwater flows by gravity to two chambers.',
bottom:'The excavation went deeper than the new pitch. A separate drainage and aeration network serves the root zone above.',
ai:'Lorenzo Bollati used Codex to cross-check archives and write the Python tools that generate and animate the stands in Blender. The pitch dimensions are documented. The geometry of structural bays, the city and construction movements are interpretations. The final view includes only work supported by reports available in December 2026.'}
const es={story:'Durante veinte años, la abertura de la tribuna norte dejó ver el río. En 1958 aparecieron la baja y la media. Mirá el borde superior. Pasarían otros veinte años hasta que los dos extremos se encontraran.',
soiltext:'La pista de atletismo separaba a la gente de la línea de cal. Acercar las tribunas exigió bajar la cancha. Tan cerca del Río de la Plata, había que resolver qué hacer con el agua que llega desde arriba y con la que sube desde abajo. El corte amplía la separación entre capas.',
surface:'Es el descenso del campo. Sobre una mezcla de arena y turba, fibras cosidas refuerzan el césped natural.',
gravel:'Los tubos ranurados descansan en 30 cm de grava entre geotextiles. El agua de la napa llega por gravedad a dos cámaras.',
bottom:'La excavación llegó más abajo que el nuevo césped. Por encima del suelo compactado, otra red drena y airea la zona de raíces.',
ai:'Lorenzo Bollati trabajó con Codex para contrastar archivos y programar en Python la construcción de las gradas en Blender. Las medidas del campo están documentadas. Los módulos estructurales, el entorno y las maniobras de obra son interpretaciones. La vista final se basa en los partes disponibles en diciembre de 2026.'}
const stages=[
[1935,'001','La piedra fundamental marca el inicio del proyecto de Aslan y Ezcurra sobre los terrenos del antiguo hipódromo.','The foundation stone marks the start of the Aslan and Ezcurra project on the former racecourse.'],
[1937,'028','Los pórticos de hormigón sostienen tres tribunas. El proyecto avanza desde las bases hasta las gradas en voladizo.','Concrete frames carry three stands. Work proceeds from the foundations to the cantilevered terraces.'],
[1938,'040','El 26 de mayo, River recibe a Peñarol. La pista de 400 metros rodea el campo dentro de la herradura.','On 26 May River hosts Peñarol. A 400-metre track encircles the pitch inside the horseshoe.'],
[1958,'052','La transferencia de Omar Sívori ayuda a financiar la baja y la media en la cabecera que hoy lleva su nombre.','Omar Sívori’s transfer helps fund the lower and middle tiers at the end that now bears his name.'],
[1978,'064','La Almirante Brown Alta completa el anillo para el Mundial. Sobre la cabecera se eleva el marcador.','The Almirante Brown upper tier completes the ring for the World Cup. A scoreboard rises above the north end.'],
[1998,'071','El estudio de Aslan y Ezcurra vuelve a intervenir en los palcos y el estacionamiento cubierto.','The Aslan and Ezcurra practice returns to work on hospitality boxes and covered parking.'],
[2020,'084','Se retira la pista y empieza el movimiento de unos 35.000 metros cúbicos de material.','The track comes out. Crews excavate about 35,000 cubic metres of material.'],
[2023,'128','Primero se habilitan Sívori, Centenario y San Martín inferiores. En junio se suma Belgrano.','The new lower sections of Sívori, Centenario and San Martín open first. Belgrano follows in June.'],
[2025,'139','Con la unión de pases de las altas y la renovación de butacas, River informa un aforo de 85.018.','After linking the upper tiers and replacing seats, River reports a capacity of 85,018.'],
[2026,'145','Diciembre. Continúan las fundaciones y el desarme de la pantalla de Sívori. El techo sigue en obra.','December. Foundation work and the dismantling of the Sívori screen continue. The roof is still under construction.']]
let lang='es',pos=2
const words=[...document.querySelectorAll('[data-t]')]
words.forEach(e=>es[e.dataset.t]??=e.textContent)
function select(i){pos=i;const a=stages[i];$('#still').src=a[1]+'.webp';$('#still').alt='Monumental '+a[0];$('#year').textContent=a[0];$('#event').textContent=a[lang==='es'?2:3];[...$('#dates').children].forEach((b,k)=>b.setAttribute('aria-pressed',k===i))}
stages.forEach((a,i)=>{const b=document.createElement('button');b.textContent=a[0];b.onclick=()=>select(i);$('#dates').append(b)})
function translate(){document.documentElement.lang=lang;$('#lang').textContent=lang==='es'?'EN':'ES';words.forEach(el=>el.textContent=(lang==='es'?es:en)[el.dataset.t]);select(pos)}
$('#lang').onclick=()=>{lang=lang==='es'?'en':'es';translate()}
if(location.hash==='#en')lang='en'
translate()
$('#slide').oninput=e=>$('.pair').style.setProperty('--x',e.target.value+'%')
$('.play').onclick=()=>{$('video').play().catch(()=>{})}
for(let f of ['013','028','040','058','072','078','084','104','112','128','134','149']){
 const a=document.createElement('button'),im=document.createElement('img');im.src=f+'.webp';im.loading='lazy';im.alt='Monumental · '+f+' s';a.append(im);$('#grid').append(a);a.onclick=()=>{$('dialog img').src=im.src;$('dialog').showModal()}
}
$('#close').onclick=()=>$('dialog').close()
$('dialog').onclick=e=>{if(e.target===$('dialog'))$('dialog').close()}


$('#load').onclick=async()=>{
 $('#load').textContent='…'
 try{await import('./explore.js');$('#tools').hidden=false}
 catch(e){$('#viewport').innerHTML='<a href="https://github.com/Lorenzobollati/monumental/releases/tag/estudios-2026">Blender ↗</a>'}
}
