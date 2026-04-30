#!/usr/bin/env python3
# Run: python build.py  → writes index.html, styles.css, script.js

HTML = r"""<!DOCTYPE html>
<html lang="en" class="scroll-smooth">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Apoorva Chandanshive — Data Engineer</title>
  <meta name="description" content="Data Engineer with 1.9+ years building production ELT pipelines on AWS and GCP." />
  <script src="https://cdn.tailwindcss.com"></script>
  <script>
    tailwind.config = {
      theme: {
        extend: {
          colors: {
            night:   '#04091a',
            surface: '#070e22',
            card:    '#0b1428',
            cardh:   '#0f1c3a',
          },
          fontFamily: {
            sans: ['Inter','system-ui','sans-serif'],
            mono: ['JetBrains Mono','Fira Code','monospace'],
          }
        }
      }
    }
  </script>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="styles.css" />
</head>
<body class="bg-night text-slate-200 font-sans overflow-x-hidden">

  <!-- CANVAS PARTICLES -->
  <canvas id="particles" class="fixed inset-0 pointer-events-none z-0"></canvas>

  <!-- ─── NAVBAR ─── -->
  <nav id="navbar" class="fixed inset-x-0 top-0 z-50 transition-all duration-300 py-5 px-8">
    <div class="max-w-5xl mx-auto flex items-center justify-between">
      <a href="#home" class="font-mono font-bold text-xl text-white">
        AC<span class="text-cyan-400 transition-colors duration-300">.</span>
      </a>
      <ul class="hidden md:flex gap-7">
        <li><a href="#about"      class="nav-link">About</a></li>
        <li><a href="#skills"     class="nav-link">Skills</a></li>
        <li><a href="#experience" class="nav-link">Experience</a></li>
        <li><a href="#projects"   class="nav-link">Projects</a></li>
        <li><a href="#contact"    class="nav-link">Contact</a></li>
      </ul>
      <a href="mailto:apoorvchandanshive.data@gmail.com"
         class="hidden md:inline-flex items-center gap-2 px-4 py-2 rounded-lg border border-cyan-400/30 text-cyan-400 text-sm font-semibold hover:bg-cyan-400/10 hover:border-cyan-400/60 transition-all duration-200">
        <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
          <path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/>
          <polyline points="22,6 12,12 2,6"/>
        </svg>
        Hire Me
      </a>
      <button id="burger" class="md:hidden flex flex-col gap-[5px] p-1 z-[60]" aria-label="Menu">
        <span class="burger-bar"></span>
        <span class="burger-bar"></span>
        <span class="burger-bar"></span>
      </button>
    </div>
  </nav>

  <!-- Mobile Menu -->
  <div id="mobile-menu" class="fixed inset-0 z-50 bg-night/98 backdrop-blur-xl hidden flex-col items-center justify-center gap-9">
    <a href="#about"      class="mob-link">About</a>
    <a href="#skills"     class="mob-link">Skills</a>
    <a href="#experience" class="mob-link">Experience</a>
    <a href="#projects"   class="mob-link">Projects</a>
    <a href="#contact"    class="mob-link">Contact</a>
  </div>

  <!-- ─── HERO ─── -->
  <section id="home" class="relative min-h-screen flex items-center justify-center px-6 pt-20 pb-16 overflow-hidden">
    <div class="hero-grid absolute inset-0 opacity-30 pointer-events-none"></div>
    <div class="glow glow-cyan  absolute top-[-200px] left-1/2 -translate-x-1/2 w-[900px] h-[900px]"></div>
    <div class="glow glow-violet absolute bottom-[-100px] right-[-80px] w-[500px] h-[500px]"></div>
    <div class="glow glow-green  absolute bottom-[80px]  left-[-80px]  w-[350px] h-[350px]"></div>

    <div class="relative z-10 text-center max-w-4xl mx-auto">

      <!-- Badge -->
      <div class="inline-flex items-center gap-2 px-4 py-1.5 rounded-full border border-emerald-400/30 bg-emerald-400/[.06] text-emerald-400 text-xs font-mono tracking-widest mb-8 anim-up" style="animation-delay:.1s">
        <span class="w-2 h-2 rounded-full bg-emerald-400 pulse-dot"></span>
        OPEN TO OPPORTUNITIES
      </div>

      <p class="font-mono text-cyan-400 text-sm tracking-[.22em] uppercase mb-3 anim-up" style="animation-delay:.2s">Hi, I'm</p>

      <h1 class="font-black leading-[1.03] tracking-tight mb-4 anim-up" style="font-size:clamp(2.9rem,8vw,5.8rem);animation-delay:.3s">
        Apoorva<br/>
        <span class="grad-name">Chandanshive</span>
      </h1>

      <div class="font-mono text-slate-400 font-medium mb-6 anim-up" style="font-size:clamp(.95rem,2vw,1.3rem);min-height:2.5em;animation-delay:.4s">
        <span id="typewriter"></span><span class="text-cyan-400 cursor-blink">|</span>
      </div>

      <p class="text-slate-400 max-w-xl mx-auto leading-relaxed mb-10 anim-up" style="animation-delay:.5s">
        Building production ELT pipelines on
        <span class="tag-chip">AWS</span> &amp; <span class="tag-chip">GCP</span>
        &nbsp;·&nbsp; Transforming raw data into business insights at scale
      </p>

      <!-- Stats -->
      <div class="grid grid-cols-2 md:grid-cols-4 gap-3 max-w-2xl mx-auto mb-10 anim-up" style="animation-delay:.6s">
        <div class="stat-card"><span class="stat-num" data-target="1.9" data-decimals="1" data-suffix="+">0</span><span class="stat-label">Yrs Experience</span></div>
        <div class="stat-card"><span class="stat-num" data-target="70" data-suffix="%">0</span><span class="stat-label">Effort Reduced</span></div>
        <div class="stat-card"><span class="stat-num" data-target="99.7" data-decimals="1" data-suffix="%">0</span><span class="stat-label">Data Completeness</span></div>
        <div class="stat-card"><span class="stat-num" data-target="250" data-suffix="K+">0</span><span class="stat-label">Records / Day</span></div>
      </div>

      <!-- CTAs -->
      <div class="flex flex-wrap gap-3 justify-center anim-up" style="animation-delay:.7s">
        <a href="#experience" class="btn-primary">
          <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5">
            <rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 21V5a2 2 0 00-2-2h-4a2 2 0 00-2 2v16"/>
          </svg>
          View My Work
        </a>
        <a href="mailto:apoorvchandanshive.data@gmail.com" class="btn-secondary">
          <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/>
            <polyline points="22,6 12,12 2,6"/>
          </svg>
          Get In Touch
        </a>
      </div>
    </div>

    <div class="absolute bottom-8 left-1/2 -translate-x-1/2 anim-bob opacity-50">
      <div class="w-px h-12 bg-gradient-to-b from-cyan-400 to-transparent mx-auto"></div>
    </div>
  </section>

  <!-- ─── ABOUT ─── -->
  <section id="about" class="py-28 px-6 bg-surface">
    <div class="max-w-5xl mx-auto">
      <div class="sec-header">
        <span class="sec-num">01 /</span>
        <h2 class="sec-title">About Me</h2>
      </div>
      <div class="grid md:grid-cols-5 gap-12 items-start">
        <div class="md:col-span-3 space-y-4 reveal">
          <p class="text-slate-400 leading-relaxed text-[1.05rem]">
            Data Engineer with <strong class="text-white">1.9 years</strong> building production ELT pipelines on
            <strong class="text-white">AWS and GCP</strong>. At Vhub.ai, reduced pipeline runtime from
            <strong class="text-white">3 hours to 80 minutes</strong> and eliminated
            <strong class="text-white">6 hours of weekly manual reporting</strong> for marketing teams.
          </p>
          <p class="text-slate-400 leading-relaxed text-[1.05rem]">
            Focused on social media analytics infrastructure — ingestion, transformation, and BigQuery modelling at scale.
            Experienced in <strong class="text-white">Medallion Architecture</strong> and REST API integration.
          </p>
          <div class="flex flex-wrap gap-2 pt-2">
            <a href="mailto:apoorvchandanshive.data@gmail.com" class="contact-pill">
              <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,12 2,6"/></svg>
              apoorvchandanshive.data@gmail.com
            </a>
            <a href="tel:+919284028847" class="contact-pill">
              <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 16.92v3a2 2 0 01-2.18 2 19.79 19.79 0 01-8.63-3.07A19.5 19.5 0 013.95 14.68a19.79 19.79 0 01-3.07-8.67A2 2 0 012.86 4h3a2 2 0 012 1.72c.127.96.361 1.903.7 2.81a2 2 0 01-.45 2.11L7.09 11.91a16 16 0 006 6l1.27-1.27a2 2 0 012.11-.45c.907.339 1.85.573 2.81.7A2 2 0 0122 16.92z"/></svg>
              +91-9284028847
            </a>
            <a href="https://github.com/Apoorv888/" target="_blank" rel="noopener noreferrer" class="contact-pill">-12 12 0 5.302 3.438 9.8 8.207 11.387.599.111.793-.261.793-.577v-2.234c-3.338.726-4.033-1.416-4.033-1.416-.546-1.387-1.333-1.756-1.333-1.756-1.089-.745.083-.729.083-.729 1.205.084 1.839 1.237 1.839 1.237 1.07 1.834 2.807 1.304 3.492.997.107-.775.418-1.305.762-1.604-2.665-.305-5.467-1.334-5.467-5.931 0-1.311.469-2.381 1.236-3.221-.124-.303-.535-1.524.117-3.176 0 0 1.008-.322 3.301 1.23.957-.266 1.983-.399 3.003-.404 1.02.005 2.047.138 3.006.404 2.291-1.552 3.297-1.23 3.297-1.23.653 1.653.242 2.874.118 3.176.77.84 1.235 1.911 1.235 3.221 0 4.609-2.807 5.624-5.479 5.921.43.372.823 1.102.823 2.222v3.293c0 .319.192.694.801.576 4.765-1.589 8.199-6.086 8.199-11.386 0-6.627-5.373-12-12-12z"/></svg>
              GitHub
            </a>
            <a href="https://www.linkedin.com/in/apoorva-chandanshive/" target="_blank" rel="noopener noreferrer" class="contact-pill">
              <svg width="13" height="13" viewBox="0 0 24 24" fill="currentColor"><path d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433a2.062 2.062 0 01-2.063-2.065 2.064 2.064 0 112.063 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"/></svg>
              LinkedIn
            </a>
          </div>
        </div>

        <div class="md:col-span-2 space-y-3 reveal" style="transition-delay:.15s">
          <div class="glass-card"><div class="w-10 h-10 rounded-lg bg-cyan-400/10 flex items-center justify-center text-xl shrink-0">🚀</div><div><p class="text-white font-semibold text-sm">Pipeline Optimization</p><p class="text-slate-500 text-xs mt-0.5">3h &rarr; 80min runtime (55% faster)</p></div></div>
          <div class="glass-card"><div class="w-10 h-10 rounded-lg bg-violet-400/10 flex items-center justify-center text-xl shrink-0">📊</div><div><p class="text-white font-semibold text-sm">BigQuery Star Schema</p><p class="text-slate-500 text-xs mt-0.5">3 fact + 6 dim tables, 15 brands</p></div></div>
          <div class="glass-card"><div class="w-10 h-10 rounded-lg bg-emerald-400/10 flex items-center justify-center text-xl shrink-0">✅</div><div><p class="text-white font-semibold text-sm">Data Quality</p><p class="text-slate-500 text-xs mt-0.5">96% &rarr; 99.7% completeness</p></div></div>
          <div class="glass-card"><div class="w-10 h-10 rounded-lg bg-cyan-400/10 flex items-center justify-center text-xl shrink-0">⚡</div><div><p class="text-white font-semibold text-sm">Dashboard Speed</p><p class="text-slate-500 text-xs mt-0.5">45s &rarr; 12s load time (73% faster)</p></div></div>
        </div>
      </div>
    </div>
  </section>

  <!-- ─── SKILLS ─── -->
  <section id="skills" class="py-28 px-6">
    <div class="max-w-5xl mx-auto">
      <div class="sec-header"><span class="sec-num">02 /</span><h2 class="sec-title">Technical Skills</h2></div>
      <div class="grid sm:grid-cols-2 lg:grid-cols-3 gap-4">

        <div class="skill-card reveal">
          <div class="sk-head"><span>💻</span><h3>Core Languages</h3></div>
          <div class="bars">
            <div class="bar-row"><span>Python</span><div class="bar-track"><div class="bar-fill" data-w="95"></div></div><b>95%</b></div>
            <div class="bar-row"><span>SQL</span><div class="bar-track"><div class="bar-fill" data-w="90"></div></div><b>90%</b></div>
            <div class="bar-row"><span>Shell Script</span><div class="bar-track"><div class="bar-fill" data-w="75"></div></div><b>75%</b></div>
          </div>
          <div class="pills"><span class="pill">Pandas</span><span class="pill">Requests</span></div>
        </div>

        <div class="skill-card reveal" style="transition-delay:.07s">
          <div class="sk-head"><span>⚙️</span><h3>Big Data &amp; ETL</h3></div>
          <div class="bars">
            <div class="bar-row"><span>PySpark / Spark</span><div class="bar-track"><div class="bar-fill" data-w="88"></div></div><b>88%</b></div>
            <div class="bar-row"><span>AWS Glue</span><div class="bar-track"><div class="bar-fill" data-w="85"></div></div><b>85%</b></div>
            <div class="bar-row"><span>Medallion Arch.</span><div class="bar-track"><div class="bar-fill" data-w="90"></div></div><b>90%</b></div>
          </div>
          <div class="pills"><span class="pill pill-cyan">Batch ETL</span><span class="pill pill-cyan">REST API</span><span class="pill">Parquet</span></div>
        </div>

        <div class="skill-card reveal" style="transition-delay:.14s">
          <div class="sk-head"><span>☁️</span><h3>Cloud Platforms</h3></div>
          <div class="bars">
            <div class="bar-row"><span>AWS (S3, EC2, Lambda)</span><div class="bar-track"><div class="bar-fill" data-w="87"></div></div><b>87%</b></div>
            <div class="bar-row"><span>Google BigQuery</span><div class="bar-track"><div class="bar-fill" data-w="85"></div></div><b>85%</b></div>
            <div class="bar-row"><span>Firestore / GCS</span><div class="bar-track"><div class="bar-fill" data-w="70"></div></div><b>70%</b></div>
          </div>
          <div class="pills"><span class="pill pill-cyan">IAM</span><span class="pill">CloudWatch</span></div>
        </div>

        <div class="skill-card reveal" style="transition-delay:.21s">
          <div class="sk-head"><span>🗄️</span><h3>Databases &amp; DWH</h3></div>
          <div class="bars">
            <div class="bar-row"><span>Amazon Redshift</span><div class="bar-track"><div class="bar-fill" data-w="82"></div></div><b>82%</b></div>
            <div class="bar-row"><span>Google BigQuery</span><div class="bar-track"><div class="bar-fill" data-w="88"></div></div><b>88%</b></div>
            <div class="bar-row"><span>MySQL / Oracle</span><div class="bar-track"><div class="bar-fill" data-w="72"></div></div><b>72%</b></div>
          </div>
        </div>

        <div class="skill-card reveal" style="transition-delay:.28s">
          <div class="sk-head"><span>🔧</span><h3>Orchestration &amp; CI/CD</h3></div>
          <div class="bars">
            <div class="bar-row"><span>GitHub Actions</span><div class="bar-track"><div class="bar-fill" data-w="85"></div></div><b>85%</b></div>
            <div class="bar-row"><span>Git / Cron</span><div class="bar-track"><div class="bar-fill" data-w="90"></div></div><b>90%</b></div>
          </div>
          <div class="pills"><span class="pill pill-cyan">CI/CD</span><span class="pill">Jupyter</span></div>
        </div>

        <div class="skill-card reveal" style="transition-delay:.35s">
          <div class="sk-head"><span>📊</span><h3>Visualization</h3></div>
          <div class="bars">
            <div class="bar-row"><span>Power BI</span><div class="bar-track"><div class="bar-fill" data-w="78"></div></div><b>78%</b></div>
            <div class="bar-row"><span>Matplotlib</span><div class="bar-track"><div class="bar-fill" data-w="72"></div></div><b>72%</b></div>
          </div>
          <div class="pills"><span class="pill">Data Analysis</span></div>
        </div>

      </div>
    </div>
  </section>

  <!-- ─── EXPERIENCE ─── -->
  <section id="experience" class="py-28 px-6 bg-surface">
    <div class="max-w-5xl mx-auto">
      <div class="sec-header"><span class="sec-num">03 /</span><h2 class="sec-title">Work Experience</h2></div>
      <div class="relative pl-8 space-y-8">
        <div class="tl-line"></div>

        <!-- Vhub.ai -->
        <div class="tl-item reveal">
          <div class="tl-dot"></div>
          <div class="exp-card">
            <div class="flex flex-wrap items-start justify-between gap-3 mb-5">
              <div>
                <h3 class="text-lg font-extrabold text-white tracking-tight">Data Engineer</h3>
                <p class="text-cyan-400 font-mono font-semibold text-sm mt-0.5">Vhub.ai</p>
              </div>
              <span class="badge-time">Dec 2024 – Present</span>
            </div>
            <ul class="space-y-2.5 mb-5">
              <li class="ach-item"><span class="kpi-tag">3h → 80min</span><span class="text-slate-400 text-sm leading-relaxed">Built ELT pipelines ingesting <strong class="text-slate-200">5,000–7,000 daily REST API calls</strong> from YouTube &amp; Instagram (500 MB–1 GB / ~250K records/day) by parallelizing pulls, pagination, and S3 date/platform partitioning.</span></li>
              <li class="ach-item"><span class="kpi-tag">↓40% latency</span><span class="text-slate-400 text-sm leading-relaxed">Engineered PySpark ETL jobs to flatten nested JSON, reducing downstream query latency by 40% on high-cardinality social engagement data.</span></li>
              <li class="ach-item"><span class="kpi-tag">6h/week saved</span><span class="text-slate-400 text-sm leading-relaxed">Designed <strong class="text-slate-200">Star Schema</strong> in BigQuery — 3 fact + 6 dimension tables consolidating 3 sources, serving 12–15 brands. Eliminated manual weekly Excel reporting per analyst.</span></li>
              <li class="ach-item"><span class="kpi-tag">96→99.7%</span><span class="text-slate-400 text-sm leading-relaxed">Built Python validation scripts with schema checks, null handling, and API retry logic — improved data completeness consistently above 99.7%.</span></li>
              <li class="ach-item"><span class="kpi-tag">↓70% effort</span><span class="text-slate-400 text-sm leading-relaxed">Automated ingestion via Cron + GitHub Actions CI/CD — cut analyst manual effort from ~11 hrs/week to ~3 hrs/week.</span></li>
              <li class="ach-item"><span class="kpi-tag">45s → 12s</span><span class="text-slate-400 text-sm leading-relaxed">Optimized SQL with date partitioning, brand-id clustering, and pre-aggregated tables — dashboard loads 73% faster during live marketing calls.</span></li>
            </ul>
            <div class="tech-pills">
              <span class="tp">Python</span><span class="tp">PySpark</span><span class="tp">AWS S3</span><span class="tp">BigQuery</span><span class="tp">GitHub Actions</span><span class="tp">REST API</span><span class="tp">Star Schema</span>
            </div>
          </div>
        </div>

        <!-- VOIS -->
        <div class="tl-item reveal" style="transition-delay:.12s">
          <div class="tl-dot"></div>
          <div class="exp-card">
            <div class="flex flex-wrap items-start justify-between gap-3 mb-5">
              <div>
                <h3 class="text-lg font-extrabold text-white tracking-tight">Graduate Engineer Trainee</h3>
                <p class="text-cyan-400 font-mono font-semibold text-sm mt-0.5">Vodafone Intelligent Solutions (VOIS)</p>
              </div>
              <span class="badge-time">Aug 2023 – Mar 2024</span>
            </div>
            <ul class="space-y-2.5 mb-5">
              <li class="ach-item"><span class="kpi-tag">↓45% failures</span><span class="text-slate-400 text-sm leading-relaxed">Automated CSV ingestion into Oracle databases using Python + PL/SQL; implemented file-level schema validation and pre-load sanity checks, reducing monthly failures by 45% (3–4 to 1–2 per month).</span></li>
            </ul>
            <div class="tech-pills">
              <span class="tp">Python</span><span class="tp">PL/SQL</span><span class="tp">Oracle DB</span><span class="tp">Data Validation</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- ─── PROJECTS ─── -->
  <section id="projects" class="py-28 px-6">
    <div class="max-w-5xl mx-auto">
      <div class="sec-header"><span class="sec-num">04 /</span><h2 class="sec-title">Projects</h2></div>
      <div class="grid md:grid-cols-2 gap-5">

        <div class="proj-card reveal">
          <div class="flex items-start justify-between mb-4">
            <span class="text-3xl">🛳️</span>
            <a href="#" class="text-slate-600 hover:text-cyan-400 transition-colors" aria-label="GitHub">
              <svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor"><path d="M12 0c-6.626 0-12 5.373-12 12 0 5.302 3.438 9.8 8.207 11.387.599.111.793-.261.793-.577v-2.234c-3.338.726-4.033-1.416-4.033-1.416-.546-1.387-1.333-1.756-1.333-1.756-1.089-.745.083-.729.083-.729 1.205.084 1.839 1.237 1.839 1.237 1.07 1.834 2.807 1.304 3.492.997.107-.775.418-1.305.762-1.604-2.665-.305-5.467-1.334-5.467-5.931 0-1.311.469-2.381 1.236-3.221-.124-.303-.535-1.524.117-3.176 0 0 1.008-.322 3.301 1.23.957-.266 1.983-.399 3.003-.404 1.02.005 2.047.138 3.006.404 2.291-1.552 3.297-1.23 3.297-1.23.653 1.653.242 2.874.118 3.176.77.84 1.235 1.911 1.235 3.221 0 4.609-2.807 5.624-5.479 5.921.43.372.823 1.102.823 2.222v3.293c0 .319.192.694.801.576 4.765-1.589 8.199-6.086 8.199-11.386 0-6.627-5.373-12-12-12z"/></svg>
            </a>
          </div>
          <h3 class="text-base font-extrabold text-white mb-2 tracking-tight">AIS Data Lake Implementation</h3>
          <p class="text-slate-400 text-sm leading-relaxed mb-4">Implemented a <strong class="text-slate-200">Medallion Architecture</strong> Bronze/Silver/Gold ELT pipeline using AWS Glue, PySpark, and Redshift to ingest <strong class="text-slate-200">~6 GB / 1.2M records</strong> of daily TV viewership data from S3/SFTP, end-to-end runtime ~90 minutes.</p>
          <div class="flex flex-wrap gap-1.5 mb-4">
            <span class="proj-kpi">6 GB / day</span><span class="proj-kpi">1.2M records</span><span class="proj-kpi">~90 min</span><span class="proj-kpi">Bronze → Gold</span>
          </div>
          <div class="tech-pills"><span class="tp">AWS Glue</span><span class="tp">PySpark</span><span class="tp">Redshift</span><span class="tp">S3 / SFTP</span><span class="tp">Medallion Arch.</span></div>
        </div>

        <div class="proj-card reveal flex flex-col items-center justify-center text-center py-10 border-dashed" style="transition-delay:.1s">
          <div class="w-12 h-12 rounded-full bg-cyan-400/10 border border-cyan-400/20 flex items-center justify-center mb-3">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#22d3ee" stroke-width="2"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>
          </div>
          <p class="text-slate-500 text-sm font-semibold">More projects coming soon</p>
          <p class="text-slate-700 text-xs mt-1 font-mono">Building in public...</p>
        </div>
      </div>
    </div>
  </section>

  <!-- ─── EDUCATION ─── -->
  <section id="education" class="py-28 px-6 bg-surface">
    <div class="max-w-5xl mx-auto">
      <div class="sec-header"><span class="sec-num">05 /</span><h2 class="sec-title">Education</h2></div>
      <div class="edu-card reveal max-w-xl">
        <div class="edu-strip"></div>
        <div class="flex gap-5 items-start p-6">
          <span class="text-3xl shrink-0 mt-1">🎓</span>
          <div>
            <h3 class="text-base font-extrabold text-white tracking-tight mb-1">B.E. in Computer Engineering</h3>
            <p class="text-cyan-400 font-mono font-semibold text-sm">Sinhgad Academy of Engineering</p>
            <p class="text-slate-600 text-xs mt-0.5">Pune, Maharashtra</p>
            <div class="flex flex-wrap gap-2 mt-3">
              <span class="badge-time">2020 – 2023</span>
              <span class="badge-violet">CGPA: 8.40 / 10</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- ─── CONTACT ─── -->
  <section id="contact" class="py-28 px-6">
    <div class="max-w-5xl mx-auto">
      <div class="sec-header"><span class="sec-num">06 /</span><h2 class="sec-title">Get In Touch</h2></div>
      <p class="text-slate-400 max-w-md mb-10 leading-relaxed">Open to Data Engineering roles and technical collaborations. Let's build something impactful together.</p>
      <div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-3 max-w-2xl">
        <a href="mailto:apoorvchandanshive.data@gmail.com" class="c-card reveal"><div class="c-icon"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,12 2,6"/></svg></div><p class="text-xs text-slate-500 uppercase tracking-wider mt-2">Email</p><p class="text-white text-xs font-semibold mt-0.5 break-all">apoorvchandanshive.data@gmail.com</p></a>
        <a href="tel:+919284028847" class="c-card reveal" style="transition-delay:.07s"><div class="c-icon"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 16.92v3a2 2 0 01-2.18 2 19.79 19.79 0 01-8.63-3.07A19.5 19.5 0 013.95 14.68a19.79 19.79 0 01-3.07-8.67A2 2 0 012.86 4h3a2 2 0 012 1.72c.127.96.361 1.903.7 2.81a2 2 0 01-.45 2.11L7.09 11.91a16 16 0 006 6l1.27-1.27a2 2 0 012.11-.45c.907.339 1.85.573 2.81.7A2 2 0 0122 16.92z"/></svg></div><p class="text-xs text-slate-500 uppercase tracking-wider mt-2">Phone</p><p class="text-white text-xs font-semibold mt-0.5">+91-9284028847</p></a>
        <a href="https://github.com/Apoorv888/" target="_blank" rel="noopener noreferrer" class="c-card reveal" style="transition-delay:.14s"><div class="c-icon"><svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M12 0c-6.626 0-12 5.373-12 12 0 5.302 3.438 9.8 8.207 11.387.599.111.793-.261.793-.577v-2.234c-3.338.726-4.033-1.416-4.033-1.416-.546-1.387-1.333-1.756-1.333-1.756-1.089-.745.083-.729.083-.729 1.205.084 1.839 1.237 1.839 1.237 1.07 1.834 2.807 1.304 3.492.997.107-.775.418-1.305.762-1.604-2.665-.305-5.467-1.334-5.467-5.931 0-1.311.469-2.381 1.236-3.221-.124-.303-.535-1.524.117-3.176 0 0 1.008-.322 3.301 1.23.957-.266 1.983-.399 3.003-.404 1.02.005 2.047.138 3.006.404 2.291-1.552 3.297-1.23 3.297-1.23.653 1.653.242 2.874.118 3.176.77.84 1.235 1.911 1.235 3.221 0 4.609-2.807 5.624-5.479 5.921.43.372.823 1.102.823 2.222v3.293c0 .319.192.694.801.576 4.765-1.589 8.199-6.086 8.199-11.386 0-6.627-5.373-12-12-12z"/></svg></div><p class="text-xs text-slate-500 uppercase tracking-wider mt-2">GitHub</p><p class="text-white text-xs font-semibold mt-0.5">View Repos</p></a>
        <a href="https://www.linkedin.com/in/apoorva-chandanshive/" target="_blank" rel="noopener noreferrer" class="c-card reveal" style="transition-delay:.21s"><div class="c-icon"><svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433a2.062 2.062 0 01-2.063-2.065 2.064 2.064 0 112.063 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"/></svg></div><p class="text-xs text-slate-500 uppercase tracking-wider mt-2">LinkedIn</p><p class="text-white text-xs font-semibold mt-0.5">Connect</p></a>
      </div>
    </div>
  </section>

  <!-- ─── FOOTER ─── -->
  <footer class="py-10 px-6 border-t border-white/5 bg-surface text-center">
    <div class="flex flex-wrap justify-center gap-2 mb-4">
      <span class="tp">Python</span><span class="tp">PySpark</span><span class="tp">AWS</span><span class="tp">BigQuery</span><span class="tp">Redshift</span><span class="tp">GitHub Actions</span>
    </div>
    <p class="text-slate-500 text-sm">Designed &amp; Built by <span class="text-cyan-400 font-semibold">Apoorva Chandanshive</span></p>
    <p class="text-slate-700 font-mono text-xs mt-1">Data Engineer &middot; AWS &middot; GCP &middot; PySpark &middot; Medallion Architecture</p>
    <p class="text-slate-800 text-xs mt-1">&#169; 2026 &middot; Open to full-time &amp; contract Data Engineering roles</p>
  </footer>

  <script src="script.js"></script>
</body>
</html>
"""

CSS = r"""
/* ─── CUSTOM STYLES (Tailwind handles the rest) ─── */

/* Fonts already loaded via Google Fonts in HTML */

/* Gradient name */
.grad-name {
  background: linear-gradient(135deg, #22d3ee 0%, #a78bfa 55%, #f472b6 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

/* Hero grid */
.hero-grid {
  background-image: radial-gradient(circle, rgba(34,211,238,0.20) 1px, transparent 1px);
  background-size: 42px 42px;
}

/* Glow orbs */
.glow { position: absolute; border-radius: 50%; pointer-events: none; filter: blur(80px); }
.glow-cyan   { background: radial-gradient(circle, rgba(34,211,238,0.12) 0%, transparent 65%); animation: driftA 12s ease-in-out infinite; }
.glow-violet { background: radial-gradient(circle, rgba(167,139,250,0.12) 0%, transparent 65%); animation: driftB 15s ease-in-out infinite reverse; }
.glow-green  { background: radial-gradient(circle, rgba(52,211,153,0.08) 0%, transparent 65%); animation: driftB 18s ease-in-out infinite; }
@keyframes driftA { 0%,100%{transform:translateX(-50%) translate(0,0)} 50%{transform:translateX(-50%) translate(-25px,30px)} }
@keyframes driftB { 0%,100%{transform:translate(0,0)} 50%{transform:translate(-35px,-22px)} }

/* Pulsing dot */
.pulse-dot { animation: ping 2s ease-in-out infinite; box-shadow: 0 0 0 0 rgba(52,211,153,0.7); }
@keyframes ping { 0%,100%{opacity:1;box-shadow:0 0 0 0 rgba(52,211,153,0.4)} 50%{opacity:0.6;box-shadow:0 0 0 6px rgba(52,211,153,0)} }

/* Cursor blink */
.cursor-blink { animation: blink 0.85s step-end infinite; }
@keyframes blink { 0%,100%{opacity:1} 50%{opacity:0} }

/* Scroll bob */
.anim-bob { animation: bob 2.4s ease-in-out infinite; }
@keyframes bob { 0%,100%{transform:translateX(-50%) translateY(0)} 50%{transform:translateX(-50%) translateY(10px)} }

/* Fade-up animations */
.anim-up { opacity:0; transform:translateY(22px); animation: fadeUp 0.75s ease both; }
@keyframes fadeUp { to{opacity:1;transform:translateY(0)} }

/* Navbar stuck */
#navbar.stuck {
  background: rgba(4,9,26,0.92);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  padding-top: 0.6rem !important;
  padding-bottom: 0.6rem !important;
  border-bottom: 1px solid rgba(255,255,255,0.06);
  box-shadow: 0 4px 30px rgba(0,0,0,0.5);
}

/* Nav links */
.nav-link {
  font-size: 0.83rem; font-weight: 500;
  color: rgb(148,163,184);
  position: relative; padding-bottom: 2px;
  transition: color 0.2s;
}
.nav-link::after {
  content:''; position:absolute; bottom:0; left:0;
  width:0; height:2px;
  background: linear-gradient(90deg,#22d3ee,#a78bfa);
  border-radius:2px; transition: width 0.25s;
}
.nav-link:hover, .nav-link.active { color:#22d3ee; }
.nav-link:hover::after, .nav-link.active::after { width:100%; }

/* Burger bars */
.burger-bar { display:block; width:23px; height:2px; background:white; border-radius:2px; transition:transform 0.3s,opacity 0.3s; }

/* Mobile menu */
.mob-link { font-size:1.3rem; font-weight:700; color:rgb(203,213,225); transition:color 0.2s; }
.mob-link:hover { color:#22d3ee; }

/* Chip inline */
.tag-chip {
  display:inline-flex; align-items:center;
  padding:0.12rem 0.55rem; border-radius:6px;
  background:rgba(34,211,238,0.10); border:1px solid rgba(34,211,238,0.25);
  color:#22d3ee; font-family:'JetBrains Mono',monospace; font-size:0.8em;
  vertical-align:middle;
}

/* Stat cards */
.stat-card {
  display:flex; flex-direction:column; align-items:center;
  background:#0b1428; border:1px solid rgba(255,255,255,0.07);
  padding:1rem 0.75rem; border-radius:12px;
  transition:border-color 0.3s,transform 0.3s,background 0.3s;
}
.stat-card:hover { border-color:rgba(34,211,238,0.45); background:#0f1c3a; transform:translateY(-4px); }
.stat-num {
  font-size:1.9rem; font-weight:800; line-height:1;
  background:linear-gradient(135deg,#fff 30%,#22d3ee);
  -webkit-background-clip:text; -webkit-text-fill-color:transparent; background-clip:text;
  font-variant-numeric:tabular-nums;
}
.stat-label { font-size:0.62rem; text-transform:uppercase; letter-spacing:0.1em; color:#3d5166; margin-top:0.3rem; text-align:center; }

/* Buttons */
.btn-primary {
  display:inline-flex; align-items:center; gap:0.5rem;
  padding:0.75rem 1.9rem; border-radius:10px; font-weight:700; font-size:0.9rem;
  background:linear-gradient(135deg,#22d3ee 0%,#06b6d4 100%);
  color:#020a14; transition:transform 0.25s,box-shadow 0.25s;
}
.btn-primary:hover { transform:translateY(-3px); box-shadow:0 10px 35px rgba(34,211,238,0.45); }
.btn-secondary {
  display:inline-flex; align-items:center; gap:0.5rem;
  padding:0.75rem 1.9rem; border-radius:10px; font-weight:700; font-size:0.9rem;
  border:1px solid rgba(34,211,238,0.30); color:#22d3ee; background:transparent;
  transition:transform 0.25s,border-color 0.25s,background 0.25s,box-shadow 0.25s;
}
.btn-secondary:hover { transform:translateY(-3px); border-color:rgba(34,211,238,0.65); background:rgba(34,211,238,0.08); box-shadow:0 6px 20px rgba(34,211,238,0.15); }

/* Section headers */
.sec-header { display:flex; align-items:baseline; gap:0.75rem; margin-bottom:3rem; }
.sec-num { font-family:'JetBrains Mono',monospace; font-size:0.78rem; color:#22d3ee; letter-spacing:0.18em; }
.sec-title {
  font-size:clamp(1.8rem,3.2vw,2.6rem); font-weight:800; letter-spacing:-0.025em;
  display:inline-block; position:relative;
}
.sec-title::after {
  content:''; position:absolute; bottom:-6px; left:0;
  width:45px; height:3px;
  background:linear-gradient(90deg,#22d3ee,#a78bfa); border-radius:3px;
}

/* Contact pills */
.contact-pill {
  display:inline-flex; align-items:center; gap:0.4rem;
  padding:0.45rem 0.9rem; border-radius:8px;
  background:#0b1428; border:1px solid rgba(255,255,255,0.07);
  font-size:0.8rem; color:rgb(148,163,184);
  transition:all 0.25s;
}
.contact-pill:hover { background:rgba(34,211,238,0.08); border-color:rgba(34,211,238,0.35); color:#22d3ee; transform:translateY(-2px); }

/* About quick-win cards */
.glass-card {
  display:flex; align-items:center; gap:1rem;
  padding:1rem 1.1rem; border-radius:12px;
  background:#0b1428; border:1px solid rgba(255,255,255,0.07);
  transition:border-color 0.25s,background 0.25s,transform 0.25s;
}
.glass-card:hover { border-color:rgba(34,211,238,0.30); background:#0f1c3a; transform:translateX(4px); }

/* Skill cards */
.skill-card {
  background:#0b1428; border:1px solid rgba(255,255,255,0.07);
  border-radius:14px; padding:1.5rem 1.6rem;
  transition:border-color 0.3s,background 0.3s,transform 0.3s,box-shadow 0.3s;
  position:relative; overflow:hidden;
}
.skill-card::before {
  content:''; position:absolute; top:0; left:0; width:100%; height:2px;
  background:linear-gradient(90deg,#22d3ee,#a78bfa); opacity:0; transition:opacity 0.3s;
}
.skill-card:hover { border-color:rgba(34,211,238,0.30); background:#0f1c3a; transform:translateY(-4px); box-shadow:0 16px 50px rgba(0,0,0,0.5); }
.skill-card:hover::before { opacity:1; }
.sk-head { display:flex; align-items:center; gap:0.5rem; margin-bottom:1.1rem; }
.sk-head h3 { font-size:0.875rem; font-weight:700; color:white; }
.sk-head span { font-size:1.1rem; }
.bars { display:flex; flex-direction:column; gap:0.6rem; margin-bottom:1rem; }
.bar-row { display:grid; grid-template-columns:1fr auto auto; align-items:center; gap:0.5rem; }
.bar-row > span { font-size:0.71rem; color:rgb(148,163,184); }
.bar-row > b { font-size:0.68rem; color:#3d5166; font-family:monospace; font-weight:600; }
.bar-track { height:5px; background:rgba(255,255,255,0.06); border-radius:50px; overflow:hidden; flex:1; }
.bar-fill { height:100%; width:0; border-radius:50px; background:linear-gradient(90deg,#22d3ee,#a78bfa); transition:width 1.1s cubic-bezier(0.4,0,0.2,1); }
.pills { display:flex; flex-wrap:wrap; gap:0.35rem; }
.pill { padding:0.22rem 0.65rem; border-radius:50px; background:rgba(255,255,255,0.04); border:1px solid rgba(255,255,255,0.08); font-family:monospace; font-size:0.71rem; color:rgb(148,163,184); transition:all 0.2s; }
.pill:hover,.pill.pill-cyan { background:rgba(34,211,238,0.08); border-color:rgba(34,211,238,0.25); color:#22d3ee; }

/* Timeline */
.tl-line {
  position:absolute; left:0; top:14px; bottom:0; width:1px;
  background:linear-gradient(#22d3ee,rgba(34,211,238,0.15),transparent);
}
.tl-item { position:relative; }
.tl-dot {
  position:absolute; left:-1.9rem; top:1.4rem;
  width:12px; height:12px; border-radius:50%;
  background:#22d3ee; border:2px solid #04091a;
  box-shadow:0 0 0 3px rgba(34,211,238,0.2),0 0 18px rgba(34,211,238,0.5);
}
.exp-card {
  background:#0b1428; border:1px solid rgba(255,255,255,0.07);
  border-radius:14px; padding:1.75rem;
  transition:border-color 0.3s,background 0.3s,box-shadow 0.3s;
  position:relative; overflow:hidden;
}
.exp-card::before {
  content:''; position:absolute; top:0; left:0; width:0; height:100%;
  background:linear-gradient(90deg,rgba(34,211,238,0.03),transparent);
  transition:width 0.5s;
}
.exp-card:hover { border-color:rgba(34,211,238,0.30); background:#0f1c3a; box-shadow:0 20px 60px rgba(0,0,0,0.5); }
.exp-card:hover::before { width:40%; }
.badge-time { display:inline-block; padding:0.28rem 0.85rem; border-radius:50px; background:rgba(34,211,238,0.08); border:1px solid rgba(34,211,238,0.25); font-family:monospace; font-size:0.72rem; color:#22d3ee; white-space:nowrap; }
.badge-violet { display:inline-block; padding:0.28rem 0.85rem; border-radius:50px; background:rgba(167,139,250,0.08); border:1px solid rgba(167,139,250,0.25); font-family:monospace; font-size:0.72rem; color:#a78bfa; white-space:nowrap; }
.ach-item { display:flex; gap:0.75rem; align-items:flex-start; padding:0.65rem 0.75rem; border-radius:8px; background:rgba(255,255,255,0.018); border:1px solid rgba(255,255,255,0.03); transition:background 0.2s,border-color 0.2s; }
.ach-item:hover { background:rgba(34,211,238,0.04); border-color:rgba(34,211,238,0.12); }
.kpi-tag { flex-shrink:0; padding:0.16rem 0.6rem; border-radius:6px; background:rgba(167,139,250,0.10); border:1px solid rgba(167,139,250,0.25); font-family:monospace; font-size:0.68rem; font-weight:700; color:#a78bfa; white-space:nowrap; margin-top:0.1rem; }
.tech-pills { display:flex; flex-wrap:wrap; gap:0.35rem; }
.tp { padding:0.2rem 0.6rem; border-radius:4px; background:rgba(255,255,255,0.04); border:1px solid rgba(255,255,255,0.08); font-family:monospace; font-size:0.7rem; color:#3d5166; transition:color 0.2s,border-color 0.2s; }
.tp:hover { color:rgb(148,163,184); border-color:rgba(255,255,255,0.15); }

/* Project cards */
.proj-card {
  background:#0b1428; border:1px solid rgba(255,255,255,0.07);
  border-radius:14px; padding:1.75rem;
  transition:border-color 0.3s,background 0.3s,transform 0.3s,box-shadow 0.3s;
  position:relative; overflow:hidden;
}
.proj-card::after {
  content:''; position:absolute; inset:0;
  background:linear-gradient(135deg,rgba(34,211,238,0.04),transparent 60%);
  opacity:0; transition:opacity 0.3s;
}
.proj-card:hover { border-color:rgba(34,211,238,0.45); background:#0f1c3a; transform:translateY(-6px); box-shadow:0 30px 70px rgba(0,0,0,0.6); }
.proj-card:hover::after { opacity:1; }
.proj-kpi { padding:0.24rem 0.7rem; border-radius:50px; background:rgba(34,211,238,0.08); border:1px solid rgba(34,211,238,0.25); font-family:monospace; font-size:0.71rem; color:#22d3ee; font-weight:600; }

/* Education card */
.edu-card {
  background:#0b1428; border:1px solid rgba(255,255,255,0.07);
  border-radius:14px; overflow:hidden;
  transition:border-color 0.3s,background 0.3s,transform 0.3s;
  position:relative;
}
.edu-card:hover { border-color:rgba(34,211,238,0.30); background:#0f1c3a; transform:translateY(-3px); }
.edu-strip { width:100%; height:3px; background:linear-gradient(90deg,#22d3ee,#a78bfa); }

/* Contact cards */
.c-card {
  display:flex; flex-direction:column;
  padding:1.1rem 1.2rem; border-radius:12px;
  background:#0b1428; border:1px solid rgba(255,255,255,0.07);
  transition:all 0.3s; position:relative; overflow:hidden;
}
.c-card::after {
  content:''; position:absolute; bottom:0; left:0; width:100%; height:2px;
  background:linear-gradient(90deg,#22d3ee,#a78bfa);
  transform:scaleX(0); transform-origin:left; transition:transform 0.3s;
}
.c-card:hover { border-color:rgba(34,211,238,0.35); background:rgba(34,211,238,0.06); transform:translateY(-4px); box-shadow:0 12px 35px rgba(34,211,238,0.10); }
.c-card:hover::after { transform:scaleX(1); }
.c-icon { color:#22d3ee; display:flex; align-items:center; }

/* Reveal animation */
.reveal { opacity:0; transform:translateY(26px); transition:opacity 0.6s ease,transform 0.6s ease; }
.reveal.in { opacity:1; transform:translateY(0); }

/* Canvas particles */
#particles { opacity:0.35; }

/* Custom scrollbar */
::-webkit-scrollbar { width:5px; }
::-webkit-scrollbar-track { background:#04091a; }
::-webkit-scrollbar-thumb { background:rgba(34,211,238,0.25); border-radius:10px; }
::-webkit-scrollbar-thumb:hover { background:#22d3ee; }

/* bg-surface utility */
.bg-surface { background-color: #070e22; }
"""

JS = r"""
/* ─── PARTICLES ─── */
(function() {
  const canvas = document.getElementById('particles');
  const ctx    = canvas.getContext('2d');
  let W, H, particles = [];

  function resize() {
    W = canvas.width  = window.innerWidth;
    H = canvas.height = window.innerHeight;
  }

  function Particle() {
    this.x  = Math.random() * W;
    this.y  = Math.random() * H;
    this.vx = (Math.random() - 0.5) * 0.3;
    this.vy = (Math.random() - 0.5) * 0.3;
    this.r  = Math.random() * 1.5 + 0.5;
    this.a  = Math.random() * 0.5 + 0.1;
  }

  function init() {
    resize();
    particles = Array.from({ length: 90 }, () => new Particle());
  }

  function draw() {
    ctx.clearRect(0, 0, W, H);
    particles.forEach(p => {
      p.x += p.vx; p.y += p.vy;
      if (p.x < 0) p.x = W; if (p.x > W) p.x = 0;
      if (p.y < 0) p.y = H; if (p.y > H) p.y = 0;
      ctx.beginPath();
      ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
      ctx.fillStyle = `rgba(34,211,238,${p.a})`;
      ctx.fill();
    });
    requestAnimationFrame(draw);
  }

  init();
  draw();
  window.addEventListener('resize', () => { resize(); particles = Array.from({length:90},()=>new Particle()); });
})();

/* ─── NAVBAR ─── */
const navbar = document.getElementById('navbar');
window.addEventListener('scroll', () => {
  navbar.classList.toggle('stuck', window.scrollY > 50);
}, { passive: true });

/* ─── ACTIVE NAV LINK ─── */
const sections = document.querySelectorAll('section[id]');
const navLinks = document.querySelectorAll('.nav-link');
const sObs = new IntersectionObserver(entries => {
  entries.forEach(e => {
    if (e.isIntersecting)
      navLinks.forEach(a => a.classList.toggle('active', a.getAttribute('href') === '#' + e.target.id));
  });
}, { rootMargin: '-40% 0px -55% 0px' });
sections.forEach(s => sObs.observe(s));

/* ─── HAMBURGER ─── */
const burger = document.getElementById('burger');
const mobileMenu = document.getElementById('mobile-menu');
const bars = burger.querySelectorAll('.burger-bar');

burger.addEventListener('click', () => {
  const open = mobileMenu.classList.toggle('hidden') === false;
  mobileMenu.style.display = open ? 'flex' : 'none';
  mobileMenu.classList.toggle('hidden', !open);
  bars[0].style.transform = open ? 'translateY(7px) rotate(45deg)' : '';
  bars[1].style.opacity   = open ? '0' : '1';
  bars[2].style.transform = open ? 'translateY(-7px) rotate(-45deg)' : '';
  document.body.style.overflow = open ? 'hidden' : '';
});

document.querySelectorAll('.mob-link').forEach(l => {
  l.addEventListener('click', () => {
    mobileMenu.style.display = 'none';
    mobileMenu.classList.add('hidden');
    bars.forEach(b => { b.style.transform=''; b.style.opacity='1'; });
    document.body.style.overflow = '';
  });
});

/* ─── TYPEWRITER ─── */
const phrases = [
  'Data Engineer',
  'ELT Pipeline Builder',
  'BigQuery & Redshift Expert',
  'AWS · GCP · PySpark'
];
let pi = 0, ci = 0, deleting = false;
const tw = document.getElementById('typewriter');

function typewrite() {
  const word = phrases[pi];
  tw.textContent = deleting ? word.slice(0, ci--) : word.slice(0, ci++);
  let delay = deleting ? 50 : 90;
  if (!deleting && ci > word.length)      { delay = 1800; deleting = true; }
  if (deleting  && ci < 0)               { deleting = false; pi = (pi + 1) % phrases.length; ci = 0; delay = 350; }
  setTimeout(typewrite, delay);
}
setTimeout(typewrite, 900);

/* ─── SCROLL REVEAL ─── */
const revEls = document.querySelectorAll('.reveal');
const revObs = new IntersectionObserver(entries => {
  entries.forEach(entry => {
    if (!entry.isIntersecting) return;
    const siblings = [...entry.target.parentElement.querySelectorAll('.reveal:not(.in)')];
    const idx = siblings.indexOf(entry.target);
    setTimeout(() => entry.target.classList.add('in'), Math.max(0, idx) * 80);
    revObs.unobserve(entry.target);
  });
}, { threshold: 0.08 });
revEls.forEach(el => revObs.observe(el));

/* ─── SKILL BARS ─── */
const barEls = document.querySelectorAll('.bar-fill');
const barObs = new IntersectionObserver(entries => {
  entries.forEach(e => {
    if (e.isIntersecting) {
      e.target.style.width = e.target.dataset.w + '%';
      barObs.unobserve(e.target);
    }
  });
}, { threshold: 0.3 });
barEls.forEach(b => barObs.observe(b));

/* ─── COUNTER ANIMATION ─── */
const statEls = document.querySelectorAll('.stat-num');
const statObs = new IntersectionObserver(entries => {
  entries.forEach(e => {
    if (!e.isIntersecting) return;
    const el       = e.target;
    const target   = parseFloat(el.dataset.target);
    const decimals = parseInt(el.dataset.decimals || '0');
    const suffix   = el.dataset.suffix || '';
    const dur      = 1600;
    const start    = performance.now();

    function tick(now) {
      const t    = Math.min((now - start) / dur, 1);
      const ease = 1 - Math.pow(1 - t, 3);
      const val  = target * ease;
      el.textContent = val.toFixed(decimals) + suffix;
      if (t < 1) requestAnimationFrame(tick);
    }
    requestAnimationFrame(tick);
    statObs.unobserve(el);
  });
}, { threshold: 0.5 });
statEls.forEach(el => statObs.observe(el));
"""

# Write files
with open('index.html', 'w', encoding='utf-8') as f:
    f.write(HTML)
print('index.html written:', len(HTML), 'chars')

with open('styles.css', 'w', encoding='utf-8') as f:
    f.write(CSS)
print('styles.css written:', len(CSS), 'chars')

with open('script.js', 'w', encoding='utf-8') as f:
    f.write(JS)
print('script.js written:', len(JS), 'chars')
