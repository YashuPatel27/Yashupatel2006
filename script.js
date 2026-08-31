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

// Live GitHub repositories: only public repositories returned by GitHub are shown.
const githubUser = "YashuPatel27";
const reposBox = document.getElementById("githubRepos");
const githubStatus = document.getElementById("githubStatus");
const projectRepoCards = document.querySelectorAll("[data-repo-key]");
async function loadGitHubRepos(){
  if(!reposBox) return;
  try{
    const res = await fetch(`https://api.github.com/users/${githubUser}/repos?per_page=100&sort=updated`);
    if(!res.ok) throw new Error("GitHub profile could not be loaded");
    const repos = await res.json();
    const publicRepos = repos.filter(r => !r.private);
    if(!publicRepos.length){
      githubStatus.textContent = "No public repositories were returned by GitHub yet.";
      return;
    }
    githubStatus.textContent = `${publicRepos.length} public repositories found on GitHub.`;
    reposBox.innerHTML = publicRepos.map(r => `
      <a class="github-repo glass" href="${r.html_url}" target="_blank" rel="noopener">
        <div class="repo-lang">${(r.language || "CODE").toUpperCase()}</div>
        <h4>${escapeHtml(r.name)}</h4>
        <p>${escapeHtml(r.description || "Public GitHub repository")}</p>
        <span>Open repository ↗</span>
      </a>`).join("");

    // Connect CV project cards to matching GitHub repositories when a name match exists.
    projectRepoCards.forEach(card=>{
      const key = (card.dataset.repoKey || "").toLowerCase();
      const match = publicRepos.find(r=>{
        const hay = `${r.name} ${r.description || ""}`.toLowerCase();
        return key.split(" ").filter(Boolean).filter(word=>word.length>3).every(word=>hay.includes(word));
      });
      const link = card.querySelector("[data-repo-link]");
      if(match && link){
        link.href = match.html_url;
        link.textContent = "Open matching GitHub repo ↗";
      }
    });
  }catch(err){
    githubStatus.textContent = "GitHub could not be loaded in this preview. Use the Open GitHub button to see the live profile.";
  }
}
function escapeHtml(str){
  return String(str).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#039;'}[c]));
}
loadGitHubRepos();

// Scroll animations
const observer = new IntersectionObserver(entries=>{
  entries.forEach(entry=>{ if(entry.isIntersecting) entry.target.classList.add("visible"); });
},{threshold:.12});
document.querySelectorAll(".reveal").forEach(el=>observer.observe(el));
