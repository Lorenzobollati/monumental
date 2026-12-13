import * as T from './three.module.min.js'
const area=document.querySelector('#viewport')
const renderer=new T.WebGLRenderer({antialias:true,alpha:true})
renderer.setPixelRatio(Math.min(1.65,window.devicePixelRatio))
const canvas=renderer.domElement
canvas.setAttribute('aria-label','Monumental 3D')
const scene=new T.Scene(), cam=new T.PerspectiveCamera(38,1,1,2000)
cam.up.set(0,0,1)
let az=.63,el=.63,zoom=1,obj,serial=0,drag
function draw(){
 if(!obj)return
 const w=area.clientWidth,h=area.clientHeight
 renderer.setSize(w,h,false);cam.aspect=w/h;cam.updateProjectionMatrix()
 const r=zoom*440/Math.min(1,w/h)
 cam.position.set(r*Math.cos(el)*Math.sin(az),-r*Math.cos(el)*Math.cos(az),r*Math.sin(el)+12)
 cam.lookAt(0,0,12);renderer.render(scene,cam)
}
async function openYear(year){
 const id=++serial
 const res=await fetch(year+'.bin')
 if(!res.ok)throw Error('3D')
 const view=new DataView(await new Response(res.body.pipeThrough(new DecompressionStream('gzip'))).arrayBuffer())
 if(id!==serial)return
 const pos=new Float32Array(view.byteLength/21*9),colors=new Float32Array(pos.length)
 for(let i=0,j=0;i<view.byteLength;i+=21){
  for(let k=0;k<9;k++,j++){pos[j]=view.getInt16(i+2*k,true)/100;colors[j]=(view.getUint8(i+18+k%3)/255)**2.2}
 }
 if(obj){scene.remove(obj);obj.geometry.dispose();obj.material.dispose()}
 const geo=new T.BufferGeometry()
 geo.setAttribute('position',new T.BufferAttribute(pos,3));geo.setAttribute('color',new T.BufferAttribute(colors,3))
 obj=new T.Mesh(geo,new T.MeshBasicMaterial({vertexColors:true,side:T.DoubleSide}));scene.add(obj)
 area.replaceChildren(canvas);draw()
 document.querySelectorAll('[data-y]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.y===year))
}
canvas.onpointerdown=e=>{canvas.setPointerCapture(e.pointerId);drag=[e.clientX,e.clientY]}
canvas.onpointermove=e=>{if(!drag)return;az-=(e.clientX-drag[0])*.009;el=Math.min(1.56,Math.max(.04,el+(e.clientY-drag[1])*.008));drag=[e.clientX,e.clientY];draw()}
canvas.onlostpointercapture=()=>drag=null
new ResizeObserver(draw).observe(area)
document.querySelectorAll('[data-y]').forEach(b=>b.onclick=()=>openYear(+b.dataset.y))
document.querySelectorAll('[data-zoom]').forEach(b=>b.onclick=()=>{zoom=Math.min(1.7,Math.max(.3,zoom*(+b.dataset.zoom)));draw()})
await openYear(2026)
