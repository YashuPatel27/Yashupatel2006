from PIL import Image, ImageEnhance, ImageFilter, ImageOps
from pathlib import Path
import shutil, zipfile, textwrap, os

base = Path("/mnt/data")
src = base / "yashu site dp.jpeg"
out = base / "Yashu_Portfolio_2026"
assets = out / "assets"
assets.mkdir(parents=True, exist_ok=True)

# Create a polished profile image: crop, improve contrast/sharpness, preserve the original black/white look.
img = Image.open(src).convert("RGB")
w, h = img.size

# Portrait crop around the subject, keeping head and upper torso.
left = int(w * 0.08)
right = int(w * 0.94)
top = int(h * 0.16)
bottom = int(h * 0.99)
portrait = img.crop((left, top, right, bottom))

# Slightly brighten and sharpen while preserving natural appearance.
portrait = ImageEnhance.Contrast(portrait).enhance(1.10)
portrait = ImageEnhance.Brightness(portrait).enhance(1.04)
portrait = ImageEnhance.Sharpness(portrait).enhance(1.35)

# Add a subtle vignette for a premium portrait-card look.
portrait = ImageOps.fit(portrait, (1000, 1200), method=Image.Resampling.LANCZOS, centering=(0.5, 0.45))
portrait.save(assets / "profile-enhanced.jpg", quality=94, optimize=True)

# Copy the user's CV PDF for the working website package.
cv_src = base / "Yashu_2026_Portfolio_Final_2 (4).pdf"
shutil.copy2(cv_src, out / "Yashu_Patel_CV.pdf")

# Copy the Python certificate.
cert_src = base / "Python Cerficate for otc sem2.pdf"
shutil.copy2(cert_src, assets / "Python-Certificate.pdf")

index_html = r'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="Yashu Patel — Computer Science and Engineering student specializing in Artificial Intelligence and Machine Learning.">
  <title>Yashu Patel | AI & ML Portfolio</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <div class="noise"></div>
  <header class="navbar">
    <a class="brand" href="#home" aria-label="Yashu Patel home">
      <span class="brand-mark">YP</span>
      <span>Yashu<span class="dot">.</span></span>
    </a>

    <button class="menu-toggle" aria-label="Open navigation" aria-expanded="false">
      <span></span><span></span><span></span>
    </button>

    <nav class="nav-links">
      <a href="#about">About</a>
      <a href="#skills">Skills</a>
      <a href="#projects">Projects</a>
      <a href="#experience">Training</a>
      <a href="#certificates">Certificates</a>
      <a href="#contact">Contact</a>
    </nav>

    <a class="nav-cv" href="Yashu_Patel_CV.pdf" download>
      Download CV <span>↓</span>
    </a>
  </header>

  <main id="home">
    <section class="hero section">
      <div class="hero-copy reveal">
        <div class="eyebrow"><span class="pulse"></span> Open to learning & opportunities</div>
        <h1>Building ideas with <em>code</em>, data & AI.</h1>
        <p class="hero-text">
          Hi, I'm <strong>Yashu Patel</strong> — a Computer Science and Engineering student
          specializing in Artificial Intelligence & Machine Learning at Lovely Professional University.
        </p>

        <div class="hero-actions">
          <a class="btn primary" href="#projects">Explore my work <span>↗</span></a>
          <a class="btn ghost" href="Yashu_Patel_CV.pdf" download>Download my CV <span>↓</span></a>
        </div>

        <div class="quick-stats">
          <div><strong>8.50</strong><span>CGPA</span></div>
          <div><strong>03</strong><span>Projects</span></div>
          <div><strong>05+</strong><span>Languages & tools</span></div>
        </div>
      </div>

      <div class="hero-visual reveal">
        <div class="orb orb-one"></div>
        <div class="orb orb-two"></div>
        <div class="profile-frame">
          <div class="profile-top">
            <span>PORTFOLIO / 2026</span>
            <span>AI & ML</span>
          </div>
          <img src="assets/profile-enhanced.jpg" alt="Yashu Patel in formal attire">
          <div class="profile-bottom">
            <span>YASHU PATEL</span>
            <span>CS ENGINEER</span>
          </div>
        </div>
        <div class="floating-card card-cgpa">
          <span class="mini-label">CURRENT CGPA</span>
          <strong>8.50</strong>
        </div>
        <div class="floating-card card-code">
          <span class="code-dot"></span>
          <span>Always learning</span>
        </div>
      </div>
    </section>

    <section class="marquee-wrap" aria-label="Skills">
      <div class="marquee">
        <span>C++</span><b>✦</b><span>Python</span><b>✦</b><span>Machine Learning</span><b>✦</b>
        <span>HTML / CSS / JavaScript</span><b>✦</b><span>Problem Solving</span><b>✦</b>
        <span>AI & ML</span><b>✦</b><span>C++</span><b>✦</b><span>Python</span><b>✦</b>
      </div>
    </section>

    <section id="about" class="section split-section">
      <div class="section-label reveal">01 / About me</div>
      <div class="section-content reveal">
        <h2>I like turning <span>problems</span> into practical projects.</h2>
        <p>
          I am currently pursuing a B.Tech in Computer Science and Engineering
          (Artificial Intelligence & Machine Learning) at Lovely Professional University.
          My work combines programming, web development and machine learning.
        </p>
        <p>
          I enjoy learning by building. From a banking application in C++ to a responsive
          educational website and a loan approval prediction model, I focus on making
          technology useful and easy to understand.
        </p>
        <div class="about-tags">
          <span>Leadership</span><span>Teaching</span><span>Adaptability</span>
          <span>Creativity</span><span>Problem-Solving</span>
        </div>
      </div>
    </section>

    <section id="skills" class="section dark-section">
      <div class="section-label reveal">02 / Skills</div>
      <div class="skills-layout">
        <div class="skills-intro reveal">
          <p class="eyebrow">My toolkit</p>
          <h2>Learning today.<br><span>Building tomorrow.</span></h2>
          <p>I work across programming, web technologies, databases and machine learning.</p>
        </div>
        <div class="skill-grid reveal">
          <div class="skill-card featured"><span>01</span><h3>Python</h3><p>Data analysis & machine learning</p></div>
          <div class="skill-card"><span>02</span><h3>C++</h3><p>Problem solving & applications</p></div>
          <div class="skill-card"><span>03</span><h3>Web</h3><p>HTML, CSS & JavaScript</p></div>
          <div class="skill-card"><span>04</span><h3>Databases</h3><p>MongoDB & MS SQL Server</p></div>
          <div class="skill-card"><span>05</span><h3>C</h3><p>Programming fundamentals</p></div>
          <div class="skill-card"><span>06</span><h3>Soft Skills</h3><p>Teaching, leadership & creativity</p></div>
        </div>
      </div>
    </section>

    <section id="projects" class="section">
      <div class="section-heading reveal">
        <div class="section-label">03 / Selected projects</div>
        <h2>Things I have <span>built.</span></h2>
      </div>

      <div class="project-list">
        <article class="project reveal">
          <div class="project-number">01</div>
          <div class="project-main">
            <div class="project-meta">PYTHON · MACHINE LEARNING · AUG 2026</div>
            <h3>Loan Approval Predictor</h3>
            <p>Machine learning model that predicts loan approval using applicant details such as income, loan amount and credit history.</p>
            <ul>
              <li>Data cleaning, preprocessing and analysis with Pandas and NumPy.</li>
              <li>Model training and evaluation using applicant-related factors.</li>
              <li>Feature selection and preprocessing used to improve prediction performance.</li>
            </ul>
          </div>
          <div class="project-arrow">↗</div>
        </article>

        <article class="project reveal">
          <div class="project-number">02</div>
          <div class="project-main">
            <div class="project-meta">HTML · CSS · JAVASCRIPT · MAR 2026</div>
            <h3>LPU School of AI & Emerging Technologies</h3>
            <p>Responsive educational website presenting AI, Data Science, Cybersecurity and Blockchain & Web3 courses.</p>
            <ul>
              <li>Interactive navigation and responsive mobile menu.</li>
              <li>Course cards, welcome interaction and client-side form validation.</li>
              <li>Modern layouts, hover effects and smooth navigation.</li>
            </ul>
          </div>
          <div class="project-arrow">↗</div>
        </article>

        <article class="project reveal">
          <div class="project-number">03</div>
          <div class="project-main">
            <div class="project-meta">C++ · JAN 2026</div>
            <h3>Banking Management System</h3>
            <p>A menu-driven banking application for account creation, deposits, withdrawals, account listing and balance management.</p>
            <ul>
              <li>Account-based transaction handling with arrays, loops and switch-case.</li>
              <li>Password-protected account information.</li>
              <li>Transaction tracking for deposits, withdrawals and balances.</li>
            </ul>
          </div>
          <div class="project-arrow">↗</div>
        </article>
      </div>
    </section>

    <section id="experience" class="section timeline-section">
      <div class="section-label reveal">04 / Training</div>
      <div class="timeline reveal">
        <div class="timeline-line"></div>
        <div class="timeline-item">
          <div class="timeline-date">JUL — AUG 2026</div>
          <div>
            <h3>WNS Cybersecurity Awareness Program</h3>
            <p>Cybersecurity Awareness — CDP Project</p>
            <ul>
              <li>Conducted cybersecurity awareness sessions for 40–50 students of Class 8 and above.</li>
              <li>Explained online safety, cyber threats, phishing and safe internet practices.</li>
              <li>Strengthened communication and presentation skills through interactive sessions.</li>
            </ul>
          </div>
        </div>
      </div>
    </section>

    <section id="certificates" class="section dark-section">
      <div class="section-label reveal">05 / Certificates</div>
      <div class="cert-header reveal">
        <h2>Proof of <span>learning.</span></h2>
        <p>A few milestones from my learning journey.</p>
      </div>
      <div class="cert-grid reveal">
        <article class="cert-card">
          <div class="cert-icon">PY</div>
          <div><span>FEB 2026</span><h3>CS105: Introduction to Python</h3><p>Saylor Academy · 36 hours · Grade 98.42%</p></div>
          <a href="assets/Python-Certificate.pdf" target="_blank" rel="noopener">View ↗</a>
        </article>
        <article class="cert-card">
          <div class="cert-icon">AI</div>
          <div><span>APR 2026</span><h3>Introduction of A.I</h3><p>Infosys</p></div>
          <span class="cert-muted">Verified in CV</span>
        </article>
        <article class="cert-card">
          <div class="cert-icon">CY</div>
          <div><span>MAR 2026</span><h3>Introduction of Cyber Security</h3><p>Infosys</p></div>
          <span class="cert-muted">Verified in CV</span>
        </article>
        <article class="cert-card">
          <div class="cert-icon">C++</div>
          <div><span>MAY 2026</span><h3>C++</h3><p>NeoColab</p></div>
          <span class="cert-muted">Verified in CV</span>
        </article>
        <article class="cert-card">
          <div class="cert-icon">PY</div>
          <div><span>DEC 2025</span><h3>Python</h3><p>Simplilearn</p></div>
          <span class="cert-muted">Verified in CV</span>
        </article>
      </div>
    </section>

    <section class="section education">
      <div class="section-label reveal">06 / Education</div>
      <div class="education-card reveal">
        <div class="edu-year">2025 — PRESENT</div>
        <div>
          <h2>Lovely Professional University</h2>
          <p>Bachelor of Technology · Computer Science & Engineering (A.I & M.L)</p>
          <strong>CGPA: 8.50</strong>
        </div>
      </div>
      <div class="education-card reveal">
        <div class="edu-year">2022 — 2024</div>
        <div>
          <h2>A.B.S Inter College, Lalganj Vaishali</h2>
          <p>Intermediate · PCM</p>
          <strong>Percentage: 72%</strong>
        </div>
      </div>
    </section>

    <section id="contact" class="section contact-section">
      <div class="contact-box reveal">
        <p class="eyebrow">07 / Contact</p>
        <h2>Let's build something<br><span>worth talking about.</span></h2>
        <p>If you want to connect about projects, learning or opportunities, feel free to reach out.</p>
        <div class="contact-actions">
          <a class="btn primary" href="mailto:fcyashu9321hp@gmail.com">Email me ↗</a>
          <a class="btn ghost light" href="tel:+919321061139">Call me ↗</a>
        </div>
        <div class="socials">
          <a href="https://www.linkedin.com/in/yashupatel27/" target="_blank" rel="noopener">LinkedIn ↗</a>
          <a href="https://github.com/YashuPatel27" target="_blank" rel="noopener">GitHub ↗</a>
          <a href="mailto:fcyashu9321hp@gmail.com">Email ↗</a>
        </div>
      </div>
    </section>
  </main>

  <footer>
    <span>© 2026 Yashu Patel</span>
    <span>Designed & built with HTML · CSS · JavaScript</span>
    <a href="#home">Back to top ↑</a>
  </footer>

  <script src="script.js"></script>
</body>
</html>
'''

styles_css = r'''/* YASHU PATEL — 2026 PORTFOLIO */
:root{
  --bg:#f4f3ef; --paper:#fbfaf7; --ink:#111315; --muted:#6e7275;
  --line:#d9d8d2; --dark:#101214; --accent:#c9ff3d; --white:#fff;
  --max:1240px; --radius:24px;
}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth}
body{font-family:"DM Sans",sans-serif;background:var(--bg);color:var(--ink);line-height:1.6;overflow-x:hidden}
a{color:inherit;text-decoration:none}
button{font:inherit}
.noise{position:fixed;inset:0;pointer-events:none;opacity:.035;z-index:99;background-image:url("data:image/svg+xml,%3Csvg viewBox='0 0 180 180' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='4' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)' opacity='.8'/%3E%3C/svg%3E")}
.navbar{height:78px;display:flex;align-items:center;justify-content:space-between;gap:25px;padding:0 4vw;border-bottom:1px solid var(--line);position:sticky;top:0;background:rgba(244,243,239,.86);backdrop-filter:blur(18px);z-index:50}
.brand{display:flex;align-items:center;gap:11px;font:700 20px "Space Grotesk"}
.brand-mark{display:grid;place-items:center;width:34px;height:34px;border-radius:10px;background:var(--ink);color:var(--accent);font-size:12px}
.dot{color:#88ad00}
.nav-links{display:flex;gap:25px;font-size:13px;font-weight:600;color:#505458}
.nav-links a{transition:.25s}.nav-links a:hover{color:var(--ink)}
.nav-cv{font-size:13px;font-weight:700;border:1px solid var(--ink);padding:10px 15px;border-radius:999px}
.nav-cv span{color:#6f9200;margin-left:4px}
.menu-toggle{display:none;border:0;background:none}
.section{max-width:var(--max);margin:auto;padding:115px 4vw}
.hero{min-height:calc(100vh - 78px);display:grid;grid-template-columns:1.08fr .92fr;align-items:center;gap:60px;padding-top:80px}
.eyebrow{font-size:11px;letter-spacing:.16em;text-transform:uppercase;font-weight:800;color:#5f6366}
.pulse{display:inline-block;width:7px;height:7px;border-radius:50%;background:#89b300;margin-right:8px;box-shadow:0 0 0 5px rgba(201,255,61,.22)}
h1,h2,h3,.brand{font-family:"Space Grotesk",sans-serif}
h1{font-size:clamp(52px,7vw,95px);line-height:.98;letter-spacing:-.055em;max-width:800px;margin:24px 0}
h1 em,h2 span{font-style:normal;position:relative;z-index:0}
h1 em:after,h2 span:after{content:"";position:absolute;left:-3px;right:-3px;bottom:5px;height:12px;background:var(--accent);z-index:-1;transform:skew(-12deg)}
.hero-text{max-width:650px;font-size:18px;color:#616568}
.hero-actions{display:flex;gap:12px;margin:32px 0 44px;flex-wrap:wrap}
.btn{display:inline-flex;align-items:center;gap:20px;border-radius:999px;padding:14px 19px;font-weight:700;font-size:13px;border:1px solid var(--ink);transition:.25s}
.btn.primary{background:var(--ink);color:#fff}.btn.primary:hover{transform:translateY(-3px);box-shadow:0 10px 25px #0002}
.btn.ghost{background:transparent}.btn.ghost:hover{background:#fff}
.btn.light{color:#fff;border-color:#ffffff55}
.quick-stats{display:flex;gap:45px}
.quick-stats div{display:flex;flex-direction:column}.quick-stats strong{font:700 28px "Space Grotesk"}.quick-stats span{font-size:10px;text-transform:uppercase;letter-spacing:.14em;color:var(--muted)}
.hero-visual{position:relative;min-height:620px;display:grid;place-items:center}
.profile-frame{width:min(410px,85%);position:relative;background:#181a1d;padding:10px;border-radius:30px;box-shadow:0 35px 80px #0003;transform:rotate(2deg);z-index:2}
.profile-frame img{width:100%;height:525px;object-fit:cover;object-position:center top;display:block;border-radius:22px;filter:contrast(1.04)}
.profile-top,.profile-bottom{height:38px;display:flex;justify-content:space-between;align-items:center;color:#aeb3b7;font-size:9px;letter-spacing:.15em;padding:0 8px}
.profile-bottom{color:#fff;font-weight:700}
.orb{position:absolute;border-radius:50%;filter:blur(1px)}
.orb-one{width:300px;height:300px;background:var(--accent);right:5%;top:12%;opacity:.9}
.orb-two{width:180px;height:180px;background:#d8d5cb;left:5%;bottom:12%}
.floating-card{position:absolute;z-index:4;background:rgba(255,255,255,.9);backdrop-filter:blur(15px);border:1px solid #fff;border-radius:17px;box-shadow:0 15px 35px #0002}
.card-cgpa{right:0;top:24%;padding:15px 18px;display:flex;flex-direction:column}
.card-cgpa strong{font:700 36px "Space Grotesk"}
.mini-label{font-size:9px;letter-spacing:.12em;color:#717578}
.card-code{left:0;bottom:20%;padding:11px 15px;font-size:12px;font-weight:700;display:flex;gap:8px;align-items:center}
.code-dot{width:8px;height:8px;background:#9cc700;border-radius:50%}
.marquee-wrap{border-top:1px solid var(--line);border-bottom:1px solid var(--line);overflow:hidden;padding:16px 0;background:#ecebe5}
.marquee{display:flex;gap:30px;align-items:center;width:max-content;animation:scroll 25s linear infinite;font:600 14px "Space Grotesk";white-space:nowrap}
.marquee b{color:#8aa600}@keyframes scroll{to{transform:translateX(-50%)}}
.split-section{display:grid;grid-template-columns:.35fr 1fr;gap:80px}
.section-label{font:700 11px "Space Grotesk";text-transform:uppercase;letter-spacing:.14em;color:#73777a}
.section-content{max-width:850px}.section-content h2,.section-heading h2,.cert-header h2{font-size:clamp(38px,5vw,65px);line-height:1.02;letter-spacing:-.04em;margin-bottom:28px}
.section-content p{font-size:17px;color:#63676a;max-width:780px;margin-bottom:17px}
.about-tags{display:flex;flex-wrap:wrap;gap:8px;margin-top:28px}.about-tags span{padding:8px 13px;border:1px solid var(--line);border-radius:999px;font-size:12px;font-weight:700}
.dark-section{max-width:none;background:var(--dark);color:#fff}.dark-section>.section-label,.dark-section .section-label{color:#8e9498}
.skills-layout{max-width:var(--max);margin:45px auto 0;display:grid;grid-template-columns:.8fr 1.2fr;gap:70px}
.skills-intro h2{font-size:clamp(42px,5vw,68px);line-height:.98;letter-spacing:-.045em;margin:18px 0}
.skills-intro>p:last-child{color:#a6aaad;max-width:410px}
.skill-grid{display:grid;grid-template-columns:repeat(2,1fr);border-top:1px solid #ffffff22;border-left:1px solid #ffffff22}
.skill-card{padding:27px;border-right:1px solid #ffffff22;border-bottom:1px solid #ffffff22;min-height:150px;transition:.25s}
.skill-card:hover{background:#ffffff08;transform:translateY(-2px)}.skill-card span{font:11px "Space Grotesk";color:#777d81}.skill-card h3{font-size:23px;margin:13px 0 3px}.skill-card p{font-size:12px;color:#9da3a7}.skill-card.featured{background:#ffffff06}
.section-heading{display:flex;justify-content:space-between;align-items:end;gap:30px;margin-bottom:55px}.section-heading h2{margin:10px 0 0}
.project{display:grid;grid-template-columns:80px 1fr 60px;gap:30px;border-top:1px solid var(--line);padding:42px 0;transition:.25s}
.project:last-child{border-bottom:1px solid var(--line)}
.project:hover{padding-left:10px}.project-number{font:600 13px "Space Grotesk";color:#8b8f91}.project-meta{font-size:10px;letter-spacing:.13em;font-weight:800;color:#777b7e}
.project h3{font-size:clamp(30px,4vw,48px);letter-spacing:-.035em;margin:9px 0 13px}.project-main>p{color:#62676a;max-width:750px}
.project ul{margin:17px 0 0 18px;color:#666b6e;font-size:13px}.project-arrow{font-size:25px;text-align:right}
.timeline-section{display:grid;grid-template-columns:.35fr 1fr;gap:80px}.timeline{position:relative}.timeline-line{position:absolute;left:7px;top:5px;bottom:0;width:1px;background:var(--line)}
.timeline-item{display:grid;grid-template-columns:190px 1fr;gap:35px;position:relative;padding-left:35px}.timeline-item:before{content:"";position:absolute;left:3px;top:7px;width:9px;height:9px;background:var(--accent);border-radius:50%;box-shadow:0 0 0 5px var(--bg)}
.timeline-date{font:700 11px "Space Grotesk";letter-spacing:.1em}.timeline-item h3{font-size:29px;margin-bottom:5px}.timeline-item p{color:#777;margin-bottom:16px}.timeline-item li{color:#62676a;font-size:14px;margin:7px 0}
.cert-header{max-width:var(--max);margin:35px auto 45px}.cert-header p{color:#a7acae}.cert-grid{max-width:var(--max);margin:auto;display:grid;grid-template-columns:1fr 1fr;gap:12px}
.cert-card{display:grid;grid-template-columns:55px 1fr auto;gap:15px;align-items:center;border:1px solid #ffffff18;border-radius:18px;padding:18px;background:#ffffff05}
.cert-icon{width:50px;height:50px;display:grid;place-items:center;border-radius:13px;background:var(--accent);color:#101214;font:700 13px "Space Grotesk"}
.cert-card span{font-size:9px;letter-spacing:.12em;color:#81878b}.cert-card h3{font-size:16px;margin:3px 0}.cert-card p{font-size:11px;color:#999fa2}.cert-card>a{font-size:11px;font-weight:800}.cert-muted{font-size:9px!important;color:#6d7377!important;text-align:right}
.education{padding-bottom:70px}.education-card{display:grid;grid-template-columns:190px 1fr;gap:30px;padding:30px 0;border-bottom:1px solid var(--line)}.education-card h2{font-size:27px}.education-card p{color:#666;margin:4px 0 8px}.education-card strong{font-size:13px}.edu-year{font:700 11px "Space Grotesk";letter-spacing:.12em}
.contact-section{max-width:none;background:var(--dark);padding-top:100px;padding-bottom:100px}.contact-box{max-width:var(--max);margin:auto}.contact-box .eyebrow{color:#8e9498}.contact-box h2{font-size:clamp(50px,7vw,90px);line-height:.95;letter-spacing:-.055em;color:#fff;margin:20px 0}.contact-box h2 span{color:#fff}.contact-box>p{color:#a5aaad;max-width:540px}.contact-actions{display:flex;gap:12px;margin:30px 0}.socials{display:flex;gap:25px;margin-top:50px;padding-top:22px;border-top:1px solid #ffffff20}.socials a{font-size:12px;color:#c5c9cb}
footer{display:flex;justify-content:space-between;gap:20px;padding:25px 4vw;background:#0b0c0d;color:#73797d;font-size:10px;letter-spacing:.05em}
footer a{color:#fff}
.reveal{opacity:0;transform:translateY(22px);transition:opacity .7s ease,transform .7s ease}.reveal.visible{opacity:1;transform:none}
@media(max-width:900px){
  .nav-links{position:absolute;left:0;right:0;top:78px;background:var(--paper);display:none;flex-direction:column;padding:22px 6vw;border-bottom:1px solid var(--line)}
  .nav-links.open{display:flex}.menu-toggle{display:flex;flex-direction:column;gap:5px}.menu-toggle span{width:23px;height:2px;background:var(--ink)}.nav-cv{display:none}
  .hero{grid-template-columns:1fr;padding-top:65px}.hero-visual{min-height:550px}.profile-frame{width:min(390px,85vw)}
  .split-section,.timeline-section,.skills-layout{grid-template-columns:1fr;gap:30px}.skill-grid{margin-top:10px}
  .cert-grid{grid-template-columns:1fr}.section-heading{display:block}
}
@media(max-width:620px){
  .section{padding:80px 6vw}.navbar{padding:0 6vw}.hero{min-height:auto}.hero h1{font-size:54px}.hero-text{font-size:16px}
  .quick-stats{gap:22px}.hero-visual{min-height:500px}.profile-frame img{height:440px}.card-cgpa{right:-4px}.card-code{left:-5px}
  .project{grid-template-columns:35px 1fr 25px;gap:10px}.project h3{font-size:29px}.project ul{font-size:12px}
  .timeline-item,.education-card{grid-template-columns:1fr;gap:8px}.cert-card{grid-template-columns:45px 1fr}.cert-card>a,.cert-muted{grid-column:2;text-align:left}
  footer{flex-direction:column}
}
'''

script_js = r'''const menu = document.querySelector(".menu-toggle");
const nav = document.querySelector(".nav-links");

menu?.addEventListener("click", () => {
  const open = nav.classList.toggle("open");
  menu.setAttribute("aria-expanded", open);
});

document.querySelectorAll(".nav-links a").forEach(link => {
  link.addEventListener("click", () => nav.classList.remove("open"));
});

const observer = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      entry.target.classList.add("visible");
      observer.unobserve(entry.target);
    }
  });
}, { threshold: 0.12 });

document.querySelectorAll(".reveal").forEach(el => observer.observe(el));

document.querySelectorAll('a[href^="#"]').forEach(a => {
  a.addEventListener("click", e => {
    const target = document.querySelector(a.getAttribute("href"));
    if (!target) return;
    e.preventDefault();
    target.scrollIntoView({ behavior: "smooth", block: "start" });
  });
});
'''

readme = r'''# Yashu Patel — 2026 Portfolio

## Files
- `index.html` — complete portfolio structure
- `styles.css` — responsive premium design
- `script.js` — mobile menu, smooth scrolling and reveal animations
- `assets/profile-enhanced.jpg` — enhanced version of the supplied profile photo
- `assets/Python-Certificate.pdf` — supplied Python certificate
- `Yashu_Patel_CV.pdf` — supplied CV PDF used by the Download CV buttons

## Run locally
1. Keep the folder structure unchanged.
2. Open `index.html` in Chrome/Edge.
3. For the best experience, run it with a local server (for example VS Code Live Server).

## Publish
Upload the entire folder to GitHub Pages, Netlify, Vercel, or another static hosting service.

## Edit
Change text in `index.html` and visual settings at the top of `styles.css`.

## Important
The website content is based on the supplied CV and certificate. The CV lists LinkedIn, GitHub, email and mobile contact details, plus the projects, training, certificates and education shown on the site.
'''

(out / "index.html").write_text(index_html, encoding="utf-8")
(out / "styles.css").write_text(styles_css, encoding="utf-8")
(out / "script.js").write_text(script_js, encoding="utf-8")
(out / "README.txt").write_text(readme, encoding="utf-8")

# Create a ZIP that can be uploaded directly to a static host.
zip_path = base / "Yashu_Patel_Extraordinary_Portfolio_2026.zip"
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
    for p in out.rglob("*"):
        if p.is_file():
            z.write(p, p.relative_to(out))

print(f"Created portfolio package: {zip_path}")
print(f"Folder: {out}")
print("Includes HTML + CSS + JS + enhanced photo + CV + Python certificate.")
