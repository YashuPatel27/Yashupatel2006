const canvas=document.getElementById("stars"),ctx=canvas.getContext("2d");let w,h,stars=[];
function resize(){w=canvas.width=innerWidth*devicePixelRatio;h=canvas.height=innerHeight*devicePixelRatio;stars=Array.from({length:Math.min(150,Math.floor(innerWidth/7))},()=>({x:Math.random()*w,y:Math.random()*h,r:Math.random()*1.5+.2,a:Math.random()*.7+.15,s:Math.random()*.25+.05}));}
function draw(){ctx.clearRect(0,0,w,h);for(const p of stars){p.y-=p.s;if(p.y<0)p.y=h;ctx.globalAlpha=p.a;ctx.fillStyle="#8be9ff";ctx.beginPath();ctx.arc(p.x,p.y,p.r,0,Math.PI*2);ctx.fill()}requestAnimationFrame(draw)}
resize();addEventListener("resize",resize);draw();
document.querySelector(".menu").addEventListener("click",()=>document.querySelector(".nav nav").classList.toggle("show"));
document.querySelectorAll(".nav nav a").forEach(a=>a.addEventListener("click",()=>document.querySelector(".nav nav").classList.remove("show")));

const photoInput=document.getElementById("photoInput");
const editablePhoto=document.getElementById("editablePhoto");
if(photoInput && editablePhoto){
  photoInput.addEventListener("change",e=>{
    const file=e.target.files && e.target.files[0];
    if(file && file.type.startsWith("image/")){
      editablePhoto.src=URL.createObjectURL(file);
    }
  });
}
