#!/usr/bin/env python3
# Premium v2 - GSAP + Tailwind + Bento Grid + Custom Cursor
# Run: python build2.py

HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Apoorva Chandanshive — Data Engineer</title>
  <meta name="description" content="Data Engineer crafting production ELT pipelines on AWS and GCP." />

  <!-- GSAP -->
  <script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/ScrollTrigger.min.js"></script>

  <!-- Tailwind -->
  <script src="https://cdn.tailwindcss.com"></script>
  <script>
    tailwind.config = {
      theme: {
        extend: {
          colors: {
            bg:      '#020817',
            surface: '#080f1f',
          },
          fontFamily: {
            sans: ['Inter','system-ui','sans-serif'],
            mono: ['"JetBrains Mono"','monospace'],
          }
        }
      }
    }
  </script>

  <!-- Fonts -->
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet" />

  <link rel="stylesheet" href="styles.css" />
</head>
<body class="bg-bg text-slate-200 font-sans overflow-x-hidden">

  <!-- NOISE OVERLAY -->
  <div class="noise" aria-hidden="true"></div>

  <!-- CUSTOM CURSOR -->
  <div id="cursor" class="cursor" aria-hidden="true">
    <div class="cursor-ball"></div>
  </div>

  <!-- SCROLL PROGRESS -->
  <div id="progress" aria-hidden="true"></div>

  <!-- ── NAVBAR ── -->
  <nav id="navbar">
    <div class="nav-inner">
      <a href="#home" class="nav-logo">AC<span>.</span></a>
      <ul class="nav-links">
        <li><a href="#about">About</a></li>
        <li><a href="#skills">Skills</a></li>
        <li><a href="#experience">Experience</a></li>
        <li><a href="#projects">Projects</a></li>
        <li><a href="#contact">Contact</a></li>
      </ul>
      <a href="mailto:apoorvchandanshive.data@gmail.com" class="nav-cta hidden md:inline-flex items-center gap-2">
        <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,12 2,6"/></svg>
        Hire Me
      </a>
      <button id="burger" class="burger" aria-label="Open menu">
        <span></span><span></span><span></span>
      </button>
    </div>
  </nav>

  <!-- MOBILE MENU -->
  <div id="mobile-menu" aria-hidden="true">
    <a href="#about">About</a>
    <a href="#skills">Skills</a>
    <a href="#experience">Experience</a>
    <a href="#projects">Projects</a>
    <a href="#contact">Contact</a>
  </div>

  <!-- ── HERO ── -->
  <section id="home">
    <div class="hero-bg" aria-hidden="true"></div>
    <div class="hero-grid-overlay" aria-hidden="true"></div>

    <div class="relative z-10 flex flex-col items-center text-center w-full max-w-5xl mx-auto">

      <!-- Badge -->
      <div class="hero-badge">
        <span class="badge-dot" aria-hidden="true"></span>
        Available for Opportunities
      </div>

      <!-- Name -->
      <h1 class="hero-name" id="heroName">
        <span class="hero-name-outline">APOORVA</span>
        <span class="hero-name-fill">CHANDANSHIVE</span>
      </h1>

      <!-- Role chips -->
      <div class="hero-role-row">
        <span class="role-chip highlight">Data Engineer</span>
        <span class="role-chip">1.9+ yrs exp</span>
        <span class="role-chip">AWS</span>
        <span class="role-chip">GCP</span>
        <span class="role-chip">PySpark</span>
      </div>

      <!-- Description -->
      <p class="hero-desc">
        Building production ELT pipelines that process
        <strong class="text-slate-300">millions of records daily</strong> — turning
        raw API data into business insights that actually move the needle.
      </p>

      <!-- CTAs -->
      <div class="hero-ctas">
        <a href="#experience" class="btn-glow magnetic">
          <span>View My Work</span>
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg>
        </a>
        <a href="mailto:apoorvchandanshive.data@gmail.com" class="btn-outline magnetic">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,12 2,6"/></svg>
          Get In Touch
        </a>
      </div>

      <!-- Stats strip -->
      <div class="hero-stats">
        <div class="hero-stat">
          <div class="hero-stat-num" data-count="1.9" data-dec="1" data-suffix="+">0</div>
          <div class="hero-stat-label">Yrs Experience</div>
        </div>
        <div class="hero-stat">
          <div class="hero-stat-num" data-count="70" data-suffix="%">0</div>
          <div class="hero-stat-label">Effort Reduced</div>
        </div>
        <div class="hero-stat">
          <div class="hero-stat-num" data-count="99.7" data-dec="1" data-suffix="%">0</div>
          <div class="hero-stat-label">Data Quality</div>
        </div>
        <div class="hero-stat">
          <div class="hero-stat-num" data-count="250" data-suffix="K+">0</div>
          <div class="hero-stat-label">Records / Day</div>
        </div>
      </div>

    </div>

    <!-- Scroll cue -->
    <div class="scroll-cue" aria-hidden="true">
      <span class="scroll-cue-line"></span>
    </div>
  </section>

  <!-- ── ABOUT ── -->
  <section id="about" class="bg-surface">
    <div class="container">
      <div class="sec-eyebrow">
        <span class="sec-eyebrow-num">01 /</span>
        <span class="sec-eyebrow-line"></span>
      </div>
      <h2 class="sec-title reveal">About <span class="grad-text">Me</span></h2>

      <div class="bento-grid">

        <!-- Bio card (wide) -->
        <div class="bento-card bento-wide reveal">
          <p class="text-slate-500 text-xs font-mono uppercase tracking-widest mb-4">Bio</p>
          <p class="text-slate-300 leading-relaxed text-[0.95rem] mb-3">
            Data Engineer with <strong class="text-white">1.9 years</strong> building production
            ELT pipelines on <strong class="text-white">AWS and GCP</strong>. At Vhub.ai, reduced
            pipeline runtime from <strong class="text-white">3 hours to 80 minutes</strong> and
            eliminated <strong class="text-white">6 hours of weekly manual reporting</strong> for
            marketing teams through BigQuery automation.
          </p>
          <p class="text-slate-400 leading-relaxed text-[0.93rem] mb-5">
            Focused on social media analytics infrastructure — ingestion, transformation,
            and dimensional modelling at scale. Experienced in
            <strong class="text-slate-300">Medallion Architecture</strong>,
            REST API integration, and CI/CD automation.
          </p>
          <div class="flex flex-wrap gap-2">
            <a href="mailto:apoorvchandanshive.data@gmail.com" class="tag-bubble">
              <svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,12 2,6"/></svg>
              apoorvchandanshive.data@gmail.com
            </a>
            <a href="tel:+919284028847" class="tag-bubble">
              <svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 16.92v3a2 2 0 01-2.18 2 19.79 19.79 0 01-8.63-3.07A19.5 19.5 0 013.95 14.68a19.79 19.79 0 01-3.07-8.67A2 2 0 012.86 4h3a2 2 0 012 1.72c.127.96.361 1.903.7 2.81a2 2 0 01-.45 2.11L7.09 11.91a16 16 0 006 6l1.27-1.27a2 2 0 012.11-.45c.907.339 1.85.573 2.81.7A2 2 0 0122 16.92z"/></svg>
              +91-9284028847
            </a>
          </div>
        </div>

        <!-- Status card -->
        <div class="bento-card reveal" style="transition-delay:.1s">
          <p class="text-slate-500 text-xs font-mono uppercase tracking-widest mb-4">Status</p>
          <div class="flex items-center gap-2 mb-4">
            <span class="status-dot" aria-hidden="true"></span>
            <span class="text-emerald-400 font-semibold text-sm">Open to Work</span>
          </div>
          <p class="text-slate-500 text-xs mb-5 leading-relaxed">Full-time &amp; contract Data Engineering roles</p>
          <div class="flex items-center gap-2 text-slate-500 text-xs">
            <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0118 0z"/><circle cx="12" cy="10" r="3"/></svg>
            Pune, Maharashtra, India
          </div>
        </div>

        <!-- Pipeline metric -->
        <div class="bento-card reveal" style="transition-delay:.15s">
          <p class="text-slate-500 text-xs font-mono uppercase tracking-widest mb-3">Pipeline Speed</p>
          <div class="qw-num">3h→80m</div>
          <p class="qw-label">Runtime optimization</p>
          <p class="text-slate-600 text-xs mt-3 leading-relaxed">
            Parallelized REST API pulls, S3 date partitioning, PySpark optimizations
          </p>
        </div>

        <!-- Effort metric -->
        <div class="bento-card reveal" style="transition-delay:.2s">
          <p class="text-slate-500 text-xs font-mono uppercase tracking-widest mb-3">Manual Effort</p>
          <div class="qw-num">↓70%</div>
          <p class="qw-label">Analyst hours / week</p>
          <p class="text-slate-600 text-xs mt-3 leading-relaxed">
            Cron + GitHub Actions CI/CD, from ~11 hrs to ~3 hrs / week
          </p>
        </div>

        <!-- Quality metric -->
        <div class="bento-card reveal" style="transition-delay:.25s">
          <p class="text-slate-500 text-xs font-mono uppercase tracking-widest mb-3">Data Completeness</p>
          <div class="qw-num">99.7%</div>
          <p class="qw-label">Up from 96%</p>
          <p class="text-slate-600 text-xs mt-3 leading-relaxed">
            Schema checks, null handling, API retry logic in Python
          </p>
        </div>

      </div>
    </div>
  </section>

  <!-- ── SKILLS ── -->
  <section id="skills">
    <div class="container">
      <div class="sec-eyebrow">
        <span class="sec-eyebrow-num">02 /</span>
        <span class="sec-eyebrow-line"></span>
      </div>
      <h2 class="sec-title reveal">Technical <span class="grad-text">Stack</span></h2>

      <!-- Marquee row 1 -->
      <div class="marquee-wrapper mb-3 reveal">
        <div class="marquee-track" id="marq1">
          <!-- duplicated in JS for seamless loop -->
          <span class="tech-badge"><span class="dot" aria-hidden="true"></span>Python</span>
          <span class="tech-badge"><span class="dot" aria-hidden="true"></span>SQL</span>
          <span class="tech-badge"><span class="dot" aria-hidden="true"></span>PySpark</span>
          <span class="tech-badge"><span class="dot" aria-hidden="true"></span>AWS Glue</span>
          <span class="tech-badge"><span class="dot" aria-hidden="true"></span>Amazon S3</span>
          <span class="tech-badge"><span class="dot" aria-hidden="true"></span>Amazon Redshift</span>
          <span class="tech-badge"><span class="dot" aria-hidden="true"></span>Google BigQuery</span>
          <span class="tech-badge"><span class="dot" aria-hidden="true"></span>EC2 / Lambda</span>
          <span class="tech-badge"><span class="dot" aria-hidden="true"></span>GitHub Actions</span>
          <span class="tech-badge"><span class="dot" aria-hidden="true"></span>Medallion Architecture</span>
          <span class="tech-badge"><span class="dot" aria-hidden="true"></span>REST APIs</span>
          <span class="tech-badge"><span class="dot" aria-hidden="true"></span>Pandas</span>
        </div>
      </div>

      <!-- Marquee row 2 -->
      <div class="marquee-wrapper mb-12 reveal">
        <div class="marquee-track reverse" id="marq2">
          <span class="tech-badge"><span class="dot" aria-hidden="true"></span>ETL / ELT Pipelines</span>
          <span class="tech-badge"><span class="dot" aria-hidden="true"></span>Star Schema</span>
          <span class="tech-badge"><span class="dot" aria-hidden="true"></span>Data Modeling</span>
          <span class="tech-badge"><span class="dot" aria-hidden="true"></span>Data Quality</span>
          <span class="tech-badge"><span class="dot" aria-hidden="true"></span>Power BI</span>
          <span class="tech-badge"><span class="dot" aria-hidden="true"></span>Firestore</span>
          <span class="tech-badge"><span class="dot" aria-hidden="true"></span>Oracle DB</span>
          <span class="tech-badge"><span class="dot" aria-hidden="true"></span>MySQL</span>
          <span class="tech-badge"><span class="dot" aria-hidden="true"></span>PL/SQL</span>
          <span class="tech-badge"><span class="dot" aria-hidden="true"></span>Cron Jobs</span>
          <span class="tech-badge"><span class="dot" aria-hidden="true"></span>Parquet</span>
          <span class="tech-badge"><span class="dot" aria-hidden="true"></span>JSON Flattening</span>
        </div>
      </div>

      <!-- Skill detail cards -->
      <div class="skill-grid">

        <div class="skill-card reveal">
          <div class="flex items-center gap-2 mb-4">
            <span class="text-lg" aria-hidden="true">💻</span>
            <p class="sk-title">Core Languages</p>
          </div>
          <div class="skill-bars">
            <div>
              <div class="sb-row"><span class="sb-name">Python</span><span class="sb-pct">95%</span></div>
              <div class="sb-track"><div class="sb-fill" data-w="95"></div></div>
            </div>
            <div>
              <div class="sb-row"><span class="sb-name">SQL</span><span class="sb-pct">90%</span></div>
              <div class="sb-track"><div class="sb-fill" data-w="90"></div></div>
            </div>
            <div>
              <div class="sb-row"><span class="sb-name">Shell Script</span><span class="sb-pct">75%</span></div>
              <div class="sb-track"><div class="sb-fill" data-w="75"></div></div>
            </div>
          </div>
        </div>

        <div class="skill-card reveal" style="transition-delay:.07s">
          <div class="flex items-center gap-2 mb-4">
            <span class="text-lg" aria-hidden="true">⚡</span>
            <p class="sk-title">Big Data &amp; ETL</p>
          </div>
          <div class="skill-bars">
            <div>
              <div class="sb-row"><span class="sb-name">PySpark / Spark</span><span class="sb-pct">88%</span></div>
              <div class="sb-track"><div class="sb-fill" data-w="88"></div></div>
            </div>
            <div>
              <div class="sb-row"><span class="sb-name">AWS Glue</span><span class="sb-pct">85%</span></div>
              <div class="sb-track"><div class="sb-fill" data-w="85"></div></div>
            </div>
            <div>
              <div class="sb-row"><span class="sb-name">Medallion Architecture</span><span class="sb-pct">90%</span></div>
              <div class="sb-track"><div class="sb-fill" data-w="90"></div></div>
            </div>
          </div>
        </div>

        <div class="skill-card reveal" style="transition-delay:.14s">
          <div class="flex items-center gap-2 mb-4">
            <span class="text-lg" aria-hidden="true">☁️</span>
            <p class="sk-title">Cloud &amp; Databases</p>
          </div>
          <div class="skill-bars">
            <div>
              <div class="sb-row"><span class="sb-name">AWS (S3, Glue, EC2)</span><span class="sb-pct">87%</span></div>
              <div class="sb-track"><div class="sb-fill" data-w="87"></div></div>
            </div>
            <div>
              <div class="sb-row"><span class="sb-name">Google BigQuery</span><span class="sb-pct">85%</span></div>
              <div class="sb-track"><div class="sb-fill" data-w="85"></div></div>
            </div>
            <div>
              <div class="sb-row"><span class="sb-name">Amazon Redshift</span><span class="sb-pct">82%</span></div>
              <div class="sb-track"><div class="sb-fill" data-w="82"></div></div>
            </div>
          </div>
        </div>

        <div class="skill-card reveal" style="transition-delay:.21s">
          <div class="flex items-center gap-2 mb-4">
            <span class="text-lg" aria-hidden="true">🔧</span>
            <p class="sk-title">CI/CD &amp; Tools</p>
          </div>
          <div class="skill-bars">
            <div>
              <div class="sb-row"><span class="sb-name">GitHub Actions</span><span class="sb-pct">85%</span></div>
              <div class="sb-track"><div class="sb-fill" data-w="85"></div></div>
            </div>
            <div>
              <div class="sb-row"><span class="sb-name">Git / Cron</span><span class="sb-pct">90%</span></div>
              <div class="sb-track"><div class="sb-fill" data-w="90"></div></div>
            </div>
            <div>
              <div class="sb-row"><span class="sb-name">Power BI</span><span class="sb-pct">78%</span></div>
              <div class="sb-track"><div class="sb-fill" data-w="78"></div></div>
            </div>
          </div>
        </div>

      </div>
    </div>
  </section>

  <!-- ── EXPERIENCE ── -->
  <section id="experience" class="bg-surface">
    <div class="container">
      <div class="sec-eyebrow">
        <span class="sec-eyebrow-num">03 /</span>
        <span class="sec-eyebrow-line"></span>
      </div>
      <h2 class="sec-title reveal">Work <span class="grad-text">Experience</span></h2>

      <div class="tl-container">
        <div class="tl-vline" id="tlLine" aria-hidden="true"></div>

        <!-- Vhub.ai -->
        <div class="tl-entry reveal">
          <div class="tl-dot-outer" aria-hidden="true"><div class="tl-dot-inner"></div></div>
          <div class="exp-card">
            <div class="exp-header">
              <div>
                <div class="exp-role">Data Engineer</div>
                <div class="exp-company">Vhub.ai</div>
              </div>
              <span class="exp-period">Dec 2024 – Present</span>
            </div>
            <ul class="ach-list">
              <li class="ach-row">
                <span class="ach-kpi">3h → 80min</span>
                <span class="ach-text">Built ELT pipelines ingesting <strong>5,000–7,000 daily REST API calls</strong> from YouTube &amp; Instagram (500MB–1GB / ~250K records/day) by parallelizing pulls, pagination, and S3 date/platform partitioning.</span>
              </li>
              <li class="ach-row">
                <span class="ach-kpi">↓40% latency</span>
                <span class="ach-text">Engineered PySpark ETL jobs to flatten nested JSON, reducing downstream query latency by 40% on high-cardinality social engagement data.</span>
              </li>
              <li class="ach-row">
                <span class="ach-kpi">6h/week saved</span>
                <span class="ach-text">Designed <strong>Star Schema</strong> in BigQuery — 3 fact + 6 dimension tables consolidating 3 sources, serving 12–15 brands. Eliminated manual weekly Excel reporting per analyst.</span>
              </li>
              <li class="ach-row">
                <span class="ach-kpi">96 → 99.7%</span>
                <span class="ach-text">Built Python validation scripts with schema checks, null handling, and API retry logic — improved data completeness consistently above 99.7%.</span>
              </li>
              <li class="ach-row">
                <span class="ach-kpi">↓70% effort</span>
                <span class="ach-text">Automated ingestion via Cron + GitHub Actions CI/CD — cut analyst manual effort from ~11 hrs/week to ~3 hrs/week.</span>
              </li>
              <li class="ach-row">
                <span class="ach-kpi">45s → 12s</span>
                <span class="ach-text">Optimized SQL with date partitioning, brand-id clustering, and pre-aggregated tables — dashboard loads 73% faster during live marketing calls.</span>
              </li>
            </ul>
            <div class="tech-row">
              <span class="tech-pill">Python</span>
              <span class="tech-pill">PySpark</span>
              <span class="tech-pill">AWS S3</span>
              <span class="tech-pill">BigQuery</span>
              <span class="tech-pill">GitHub Actions</span>
              <span class="tech-pill">REST API</span>
              <span class="tech-pill">Star Schema</span>
              <span class="tech-pill">Cron</span>
            </div>
          </div>
        </div>

        <!-- VOIS -->
        <div class="tl-entry reveal" style="transition-delay:.12s">
          <div class="tl-dot-outer" aria-hidden="true"><div class="tl-dot-inner"></div></div>
          <div class="exp-card">
            <div class="exp-header">
              <div>
                <div class="exp-role">Graduate Engineer Trainee</div>
                <div class="exp-company">Vodafone Intelligent Solutions (VOIS)</div>
              </div>
              <span class="exp-period">Aug 2023 – Mar 2024</span>
            </div>
            <ul class="ach-list">
              <li class="ach-row">
                <span class="ach-kpi">↓45% failures</span>
                <span class="ach-text">Automated CSV ingestion into Oracle databases using Python + PL/SQL; implemented file-level schema validation and pre-load sanity checks, reducing monthly pipeline failures by 45% (3–4 to 1–2 per month).</span>
              </li>
            </ul>
            <div class="tech-row">
              <span class="tech-pill">Python</span>
              <span class="tech-pill">PL/SQL</span>
              <span class="tech-pill">Oracle DB</span>
              <span class="tech-pill">Data Validation</span>
              <span class="tech-pill">CSV Ingestion</span>
            </div>
          </div>
        </div>

      </div>
    </div>
  </section>

  <!-- ── PROJECTS ── -->
  <section id="projects">
    <div class="container">
      <div class="sec-eyebrow">
        <span class="sec-eyebrow-num">04 /</span>
        <span class="sec-eyebrow-line"></span>
      </div>
      <h2 class="sec-title reveal">Featured <span class="grad-text">Projects</span></h2>

      <div class="proj-grid">

        <div class="proj-card reveal">
          <div class="proj-card-glow" aria-hidden="true"></div>
          <div class="proj-top">
            <span class="proj-icon" aria-label="Ship">🛳️</span>
            <a href="https://github.com/Apoorv888/" target="_blank" rel="noopener noreferrer" class="proj-link-icon" aria-label="View on GitHub">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M12 0c-6.626 0-12 5.373-12 12 0 5.302 3.438 9.8 8.207 11.387.599.111.793-.261.793-.577v-2.234c-3.338.726-4.033-1.416-4.033-1.416-.546-1.387-1.333-1.756-1.333-1.756-1.089-.745.083-.729.083-.729 1.205.084 1.839 1.237 1.839 1.237 1.07 1.834 2.807 1.304 3.492.997.107-.775.418-1.305.762-1.604-2.665-.305-5.467-1.334-5.467-5.931 0-1.311.469-2.381 1.236-3.221-.124-.303-.535-1.524.117-3.176 0 0 1.008-.322 3.301 1.23.957-.266 1.983-.399 3.003-.404 1.02.005 2.047.138 3.006.404 2.291-1.552 3.297-1.23 3.297-1.23.653 1.653.242 2.874.118 3.176.77.84 1.235 1.911 1.235 3.221 0 4.609-2.807 5.624-5.479 5.921.43.372.823 1.102.823 2.222v3.293c0 .319.192.694.801.576 4.765-1.589 8.199-6.086 8.199-11.386 0-6.627-5.373-12-12-12z"/></svg>
            </a>
          </div>
          <h3 class="proj-title">AIS Data Lake Implementation</h3>
          <p class="proj-desc">Implemented a <strong class="text-slate-300">Medallion Architecture</strong> Bronze/Silver/Gold ELT pipeline using AWS Glue, PySpark, and Redshift to ingest <strong class="text-slate-300">~6 GB / 1.2M records</strong> of daily TV viewership data from S3/SFTP, end-to-end runtime ~90 minutes.</p>
          <div class="proj-kpis">
            <span class="proj-kpi">6 GB / day</span>
            <span class="proj-kpi">1.2M records</span>
            <span class="proj-kpi">~90 min E2E</span>
            <span class="proj-kpi">Bronze → Gold</span>
          </div>
          <div class="tech-row">
            <span class="tech-pill">AWS Glue</span>
            <span class="tech-pill">PySpark</span>
            <span class="tech-pill">Redshift</span>
            <span class="tech-pill">S3 / SFTP</span>
            <span class="tech-pill">Medallion Arch.</span>
          </div>
        </div>

        <!-- Placeholder card -->
        <div class="proj-card reveal flex flex-col items-center justify-center text-center py-10 border-dashed" style="transition-delay:.1s">
          <div class="proj-card-glow" aria-hidden="true"></div>
          <div class="w-10 h-10 rounded-full border border-violet-500/30 bg-violet-500/10 flex items-center justify-center mb-3">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#8b5cf6" stroke-width="2"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>
          </div>
          <p class="text-slate-500 text-sm font-semibold">More projects coming soon</p>
          <p class="text-slate-700 text-xs mt-1 font-mono">Building in public…</p>
        </div>

      </div>
    </div>
  </section>

  <!-- ── EDUCATION ── -->
  <section id="education" class="bg-surface">
    <div class="container">
      <div class="sec-eyebrow">
        <span class="sec-eyebrow-num">05 /</span>
        <span class="sec-eyebrow-line"></span>
      </div>
      <h2 class="sec-title reveal">Education</h2>

      <div class="edu-card reveal">
        <div class="edu-gradient-bar"></div>
        <div class="edu-body">
          <span class="text-3xl mt-1 shrink-0" aria-hidden="true">🎓</span>
          <div>
            <h3 class="text-base font-extrabold text-white tracking-tight mb-1">B.E. in Computer Engineering</h3>
            <p class="text-violet-400 font-mono font-semibold text-sm">Sinhgad Academy of Engineering</p>
            <p class="text-slate-600 text-xs mt-0.5">Pune, Maharashtra</p>
            <div class="flex flex-wrap gap-2 mt-3">
              <span class="exp-period">2020 – 2023</span>
              <span class="exp-period" style="border-color:rgba(244,114,182,0.3);background:rgba(244,114,182,0.07);color:#f9a8d4;">CGPA: 8.40 / 10</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- ── CONTACT ── -->
  <section id="contact">
    <div class="container">
      <div class="sec-eyebrow" style="justify-content:center">
        <span class="sec-eyebrow-num">06 /</span>
        <span class="sec-eyebrow-line"></span>
      </div>
      <h2 class="contact-cta-title reveal">
        Let's Build<br />
        <span class="grad-text">Something Great</span>
      </h2>
      <p class="text-slate-500 max-w-md mx-auto mb-10 leading-relaxed text-sm reveal">
        Open to Data Engineering roles and technical collaborations. I reply within 24 hours.
      </p>

      <div class="contact-cards reveal">
        <a href="mailto:apoorvchandanshive.data@gmail.com" class="c-card">
          <div class="c-icon-wrap">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,12 2,6"/></svg>
          </div>
          <p class="c-label">Email</p>
          <p class="c-value">apoorvchandanshive<br/>.data@gmail.com</p>
        </a>

        <a href="tel:+919284028847" class="c-card">
          <div class="c-icon-wrap">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 16.92v3a2 2 0 01-2.18 2 19.79 19.79 0 01-8.63-3.07A19.5 19.5 0 013.95 14.68a19.79 19.79 0 01-3.07-8.67A2 2 0 012.86 4h3a2 2 0 012 1.72c.127.96.361 1.903.7 2.81a2 2 0 01-.45 2.11L7.09 11.91a16 16 0 006 6l1.27-1.27a2 2 0 012.11-.45c.907.339 1.85.573 2.81.7A2 2 0 0122 16.92z"/></svg>
          </div>
          <p class="c-label">Phone</p>
          <p class="c-value">+91-9284028847</p>
        </a>

        <a href="https://github.com/Apoorv888/" target="_blank" rel="noopener noreferrer" class="c-card">
          <div class="c-icon-wrap">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor"><path d="M12 0c-6.626 0-12 5.373-12 12 0 5.302 3.438 9.8 8.207 11.387.599.111.793-.261.793-.577v-2.234c-3.338.726-4.033-1.416-4.033-1.416-.546-1.387-1.333-1.756-1.333-1.756-1.089-.745.083-.729.083-.729 1.205.084 1.839 1.237 1.839 1.237 1.07 1.834 2.807 1.304 3.492.997.107-.775.418-1.305.762-1.604-2.665-.305-5.467-1.334-5.467-5.931 0-1.311.469-2.381 1.236-3.221-.124-.303-.535-1.524.117-3.176 0 0 1.008-.322 3.301 1.23.957-.266 1.983-.399 3.003-.404 1.02.005 2.047.138 3.006.404 2.291-1.552 3.297-1.23 3.297-1.23.653 1.653.242 2.874.118 3.176.77.84 1.235 1.911 1.235 3.221 0 4.609-2.807 5.624-5.479 5.921.43.372.823 1.102.823 2.222v3.293c0 .319.192.694.801.576 4.765-1.589 8.199-6.086 8.199-11.386 0-6.627-5.373-12-12-12z"/></svg>
          </div>
          <p class="c-label">GitHub</p>
          <p class="c-value">Apoorv888</p>
        </a>

        <a href="https://www.linkedin.com/in/apoorva-chandanshive/" target="_blank" rel="noopener noreferrer" class="c-card">
          <div class="c-icon-wrap" style="background:rgba(34,211,238,0.1);border-color:rgba(34,211,238,0.25);color:#22d3ee;">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor"><path d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433a2.062 2.062 0 01-2.063-2.065 2.064 2.064 0 112.063 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"/></svg>
          </div>
          <p class="c-label">LinkedIn</p>
          <p class="c-value">apoorva-chandanshive</p>
        </a>
      </div>
    </div>
  </section>

  <!-- ── FOOTER ── -->
  <footer>
    <div class="flex flex-wrap justify-center gap-2 mb-4">
      <span class="tech-pill">Python</span>
      <span class="tech-pill">PySpark</span>
      <span class="tech-pill">AWS</span>
      <span class="tech-pill">BigQuery</span>
      <span class="tech-pill">Redshift</span>
      <span class="tech-pill">GitHub Actions</span>
    </div>
    <p class="text-slate-500 text-sm">Designed &amp; Built by <span class="grad-text font-semibold">Apoorva Chandanshive</span></p>
    <p class="text-slate-700 font-mono text-xs mt-1">Data Engineer &middot; AWS &middot; GCP &middot; PySpark &middot; Medallion Architecture</p>
    <p class="text-slate-800 text-xs mt-1">&copy; 2026 &middot; Open to full-time &amp; contract Data Engineering roles</p>
  </footer>

  <script src="script.js"></script>
</body>
</html>
"""

CSS = r"""
/* ── VARIABLES ── */
:root {
  --bg:          #020817;
  --surface:     #080f1f;
  --card:        rgba(255,255,255,0.02);
  --border:      rgba(255,255,255,0.07);
  --accent:      #8b5cf6;
  --cyan:        #22d3ee;
  --pink:        #f472b6;
  --green:       #34d399;
  --text:        #e2e8f0;
  --muted:       #64748b;
}

/* ── BASE ── */
*, *::before, *::after { margin:0; padding:0; box-sizing:border-box; }
html { font-size:16px; scroll-behavior:smooth; }
body {
  background: var(--bg);
  color: var(--text);
  font-family: 'Inter', system-ui, sans-serif;
  overflow-x: hidden;
  cursor: none;
}
::selection { background: rgba(139,92,246,0.3); color: white; }

/* ── NOISE ── */
.noise {
  position: fixed; inset: 0;
  pointer-events: none; z-index: 100; opacity: 0.035;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='300'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.75' numOctaves='4' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E");
  background-repeat: repeat;
  background-size: 200px 200px;
}

/* ── CUSTOM CURSOR ── */
.cursor {
  position: fixed; top: 0; left: 0;
  pointer-events: none; z-index: 9999;
  mix-blend-mode: difference;
}
.cursor-ball {
  width: 36px; height: 36px;
  background: white; border-radius: 50%;
  transform: translate(-50%, -50%) scale(0.3);
  transition: transform 0.25s cubic-bezier(0.4,0,0.2,1), background 0.3s;
}
body:hover .cursor-ball            { transform: translate(-50%, -50%) scale(1); }
.cursor.hovering .cursor-ball      { transform: translate(-50%, -50%) scale(2.2); }
.cursor.clicking .cursor-ball      { transform: translate(-50%, -50%) scale(0.7); }
@media (hover: none) {
  .cursor { display: none; }
  body    { cursor: auto; }
}

/* ── SCROLL PROGRESS ── */
#progress {
  position: fixed; top: 0; left: 0; z-index: 9000;
  height: 2px; width: 0%;
  background: linear-gradient(90deg, var(--accent), var(--cyan));
  transition: width 0.08s linear;
}

/* ── SCROLLBAR ── */
::-webkit-scrollbar { width: 4px; }
::-webkit-scrollbar-track { background: var(--bg); }
::-webkit-scrollbar-thumb { background: rgba(139,92,246,0.3); border-radius: 10px; }
::-webkit-scrollbar-thumb:hover { background: var(--accent); }

/* ── NAVBAR ── */
#navbar {
  position: fixed; inset-inline: 0; top: 0; z-index: 1000;
  padding: 1.5rem 2.5rem;
  transition: all 0.4s cubic-bezier(0.4,0,0.2,1);
}
#navbar.scrolled {
  background: rgba(2,8,23,0.88);
  backdrop-filter: blur(22px);
  -webkit-backdrop-filter: blur(22px);
  padding: 0.8rem 2.5rem;
  border-bottom: 1px solid rgba(255,255,255,0.05);
  box-shadow: 0 8px 40px rgba(0,0,0,0.5);
}
.nav-inner {
  max-width: 1100px; margin: 0 auto;
  display: flex; align-items: center; justify-content: space-between;
}
.nav-logo {
  font-family: 'JetBrains Mono', monospace; font-weight: 700; font-size: 1.15rem;
  color: white; text-decoration: none; letter-spacing: -0.02em;
}
.nav-logo span { color: var(--accent); }
.nav-links { display: flex; gap: 2.5rem; list-style: none; }
.nav-links a {
  font-size: 0.82rem; font-weight: 500; color: var(--muted);
  text-decoration: none; position: relative; padding-bottom: 2px; transition: color 0.2s;
}
.nav-links a::after {
  content: ''; position: absolute; bottom: 0; left: 0;
  width: 0; height: 1px; background: var(--accent); transition: width 0.3s;
}
.nav-links a:hover, .nav-links a.active { color: var(--text); }
.nav-links a:hover::after, .nav-links a.active::after { width: 100%; }
.nav-cta {
  padding: 0.5rem 1.2rem; border-radius: 8px;
  border: 1px solid rgba(139,92,246,0.35); color: var(--accent);
  font-size: 0.82rem; font-weight: 600; text-decoration: none;
  background: rgba(139,92,246,0.05); transition: all 0.25s;
}
.nav-cta:hover {
  background: rgba(139,92,246,0.14); border-color: var(--accent);
  box-shadow: 0 0 20px rgba(139,92,246,0.25);
}
.burger {
  display: none; flex-direction: column; gap: 5px;
  background: none; border: none; cursor: none; padding: 4px;
}
.burger span {
  display: block; width: 22px; height: 2px;
  background: white; border-radius: 2px; transition: all 0.3s;
}
@media (max-width: 768px) {
  .nav-links { display: none; }
  .nav-cta   { display: none !important; }
  .burger    { display: flex; }
}

/* ── MOBILE MENU ── */
#mobile-menu {
  position: fixed; inset: 0;
  background: rgba(2,8,23,0.97); backdrop-filter: blur(24px);
  z-index: 500; display: none;
  flex-direction: column; align-items: center; justify-content: center; gap: 2.5rem;
}
#mobile-menu.open { display: flex; }
#mobile-menu a {
  font-size: 1.5rem; font-weight: 700; color: var(--muted);
  text-decoration: none; transition: color 0.2s;
}
#mobile-menu a:hover { color: var(--text); }

/* ── HERO ── */
#home {
  min-height: 100vh;
  display: flex; flex-direction: column; justify-content: center; align-items: center;
  text-align: center; padding: 7rem 2rem 5rem; position: relative; overflow: hidden;
}
.hero-bg {
  position: absolute; inset: 0;
  background:
    radial-gradient(ellipse 90% 60% at 50% -10%, rgba(139,92,246,0.20) 0%, transparent 55%),
    radial-gradient(ellipse 55% 50% at 85% 60%,  rgba(34,211,238,0.10) 0%, transparent 55%),
    radial-gradient(ellipse 55% 55% at 15% 80%,  rgba(244,114,182,0.08) 0%, transparent 55%),
    #020817;
  animation: heroShift 18s ease-in-out infinite alternate;
}
@keyframes heroShift {
  0%   { transform: scale(1)    rotate(0deg); }
  50%  { transform: scale(1.02) rotate(0.3deg); }
  100% { transform: scale(1)    rotate(0deg); }
}
.hero-grid-overlay {
  position: absolute; inset: 0;
  background-image:
    linear-gradient(rgba(255,255,255,0.022) 1px, transparent 1px),
    linear-gradient(90deg, rgba(255,255,255,0.022) 1px, transparent 1px);
  background-size: 80px 80px;
  mask-image: radial-gradient(ellipse 80% 80% at 50% 50%, black 30%, transparent 100%);
  -webkit-mask-image: radial-gradient(ellipse 80% 80% at 50% 50%, black 30%, transparent 100%);
}
.hero-badge {
  display: inline-flex; align-items: center; gap: 0.5rem;
  padding: 0.4rem 1rem; border-radius: 50px;
  border: 1px solid rgba(52,211,153,0.3);
  background: rgba(52,211,153,0.06);
  color: #34d399; font-family: 'JetBrains Mono', monospace;
  font-size: 0.72rem; letter-spacing: 0.12em; text-transform: uppercase;
  margin-bottom: 2rem; opacity: 0;
}
.badge-dot {
  width: 6px; height: 6px; border-radius: 50%;
  background: #34d399;
  animation: badgePulse 2s ease-in-out infinite;
  box-shadow: 0 0 0 0 rgba(52,211,153,0.5);
}
@keyframes badgePulse {
  0%,100% { box-shadow: 0 0 0 0 rgba(52,211,153,0.4); }
  50%     { box-shadow: 0 0 0 7px rgba(52,211,153,0); }
}
.hero-name {
  line-height: 0.9; letter-spacing: -0.03em;
  margin-bottom: 1.5rem; opacity: 0;
}
.hero-name-outline {
  display: block;
  font-size: clamp(3.5rem, 11vw, 10.5rem);
  font-weight: 900;
  color: transparent;
  -webkit-text-stroke: 1.5px rgba(255,255,255,0.5);
}
.hero-name-fill {
  display: block;
  font-size: clamp(3.5rem, 11vw, 10.5rem);
  font-weight: 900;
  background: linear-gradient(135deg, #a78bfa 0%, #22d3ee 50%, #f472b6 100%);
  background-size: 200% 200%;
  -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;
  animation: gradFlow 6s ease-in-out infinite alternate;
}
@keyframes gradFlow {
  0%   { background-position: 0% 50%; }
  100% { background-position: 100% 50%; }
}
.hero-role-row {
  display: flex; flex-wrap: wrap; gap: 0.5rem; justify-content: center;
  margin-bottom: 1.5rem; opacity: 0;
}
.role-chip {
  padding: 0.3rem 0.9rem; border-radius: 50px;
  border: 1px solid rgba(255,255,255,0.1);
  background: rgba(255,255,255,0.03);
  font-size: 0.78rem; font-family: 'JetBrains Mono', monospace; color: var(--muted);
}
.role-chip.highlight {
  border-color: rgba(139,92,246,0.4);
  background: rgba(139,92,246,0.08); color: #c4b5fd;
}
.hero-desc {
  max-width: 480px; color: var(--muted); line-height: 1.75;
  margin-bottom: 2.5rem; font-size: 1rem; opacity: 0;
}
.hero-ctas {
  display: flex; gap: 1rem; justify-content: center;
  flex-wrap: wrap; margin-bottom: 4rem; opacity: 0;
}

/* Buttons */
.btn-glow {
  display: inline-flex; align-items: center; gap: 0.5rem;
  padding: 0.85rem 2rem; border-radius: 10px; font-weight: 700; font-size: 0.88rem;
  text-decoration: none; background: var(--accent); color: white;
  border: 1px solid transparent; position: relative; overflow: hidden;
  transition: transform 0.3s, box-shadow 0.3s;
}
.btn-glow::before {
  content: ''; position: absolute; inset: 0;
  background: linear-gradient(135deg, #8b5cf6, #22d3ee);
  opacity: 0; transition: opacity 0.3s; z-index: 0;
}
.btn-glow > * { position: relative; z-index: 1; }
.btn-glow span { position: relative; z-index: 1; }
.btn-glow:hover { transform: translateY(-3px); box-shadow: 0 16px 45px rgba(139,92,246,0.45); }
.btn-glow:hover::before { opacity: 1; }
.btn-outline {
  display: inline-flex; align-items: center; gap: 0.5rem;
  padding: 0.85rem 2rem; border-radius: 10px; font-weight: 700; font-size: 0.88rem;
  text-decoration: none; border: 1px solid rgba(255,255,255,0.12);
  color: var(--text); background: rgba(255,255,255,0.03);
  transition: all 0.3s;
}
.btn-outline:hover {
  border-color: rgba(139,92,246,0.5); background: rgba(139,92,246,0.08);
  transform: translateY(-3px); box-shadow: 0 8px 25px rgba(139,92,246,0.2);
}

/* Hero stats strip */
.hero-stats {
  display: grid; grid-template-columns: repeat(4, 1fr);
  gap: 1px; max-width: 680px; width: 100%;
  background: rgba(255,255,255,0.06);
  border-radius: 16px; overflow: hidden;
  border: 1px solid rgba(255,255,255,0.06); opacity: 0;
}
.hero-stat {
  background: rgba(2,8,23,0.85); padding: 1.2rem 0.75rem;
  text-align: center; backdrop-filter: blur(10px);
}
.hero-stat-num {
  font-size: 1.9rem; font-weight: 800; line-height: 1;
  background: linear-gradient(135deg, #fff 30%, rgba(139,92,246,0.85));
  -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;
  font-variant-numeric: tabular-nums;
}
.hero-stat-label {
  font-size: 0.6rem; text-transform: uppercase; letter-spacing: 0.1em;
  color: var(--muted); margin-top: 0.3rem;
}
@media (max-width: 600px) {
  .hero-stats { grid-template-columns: repeat(2, 1fr); }
  .hero-name-outline, .hero-name-fill { font-size: clamp(2.8rem, 16vw, 10.5rem); }
}

/* Scroll cue */
.scroll-cue {
  position: absolute; bottom: 2.5rem; left: 50%; transform: translateX(-50%);
  display: flex; flex-direction: column; align-items: center; gap: 0.3rem; opacity: 0.4;
}
.scroll-cue-line {
  display: block; width: 1px; height: 50px;
  background: linear-gradient(to bottom, var(--accent), transparent);
  animation: scrollCue 2s ease-in-out infinite;
}
@keyframes scrollCue {
  0%,100% { transform: scaleY(1); opacity: 0.5; }
  50%     { transform: scaleY(0.5); opacity: 0.2; }
}

/* ── SECTION COMMON ── */
section { padding: 7rem 2rem; position: relative; }
.container { max-width: 1100px; margin: 0 auto; }
.sec-eyebrow {
  display: flex; align-items: center; gap: 0.75rem; margin-bottom: 1rem;
}
.sec-eyebrow-num {
  font-family: 'JetBrains Mono', monospace; font-size: 0.72rem;
  color: var(--accent); letter-spacing: 0.18em;
}
.sec-eyebrow-line {
  width: 40px; height: 1px;
  background: linear-gradient(90deg, rgba(139,92,246,0.6), transparent);
}
.sec-title {
  font-size: clamp(2rem, 3.5vw, 3rem); font-weight: 800;
  letter-spacing: -0.025em; line-height: 1.1; margin-bottom: 3.5rem;
}
.grad-text {
  background: linear-gradient(135deg, var(--accent), var(--cyan));
  -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;
}

/* ── BENTO GRID ── */
.bento-grid {
  display: grid; grid-template-columns: repeat(3, 1fr);
  grid-auto-rows: minmax(170px, auto); gap: 1rem;
}
.bento-card {
  background: var(--card); border: 1px solid var(--border);
  border-radius: 18px; padding: 1.6rem; position: relative; overflow: hidden;
  transition: border-color 0.3s, background 0.3s, transform 0.3s;
}
.bento-card::before {
  content: ''; position: absolute; inset: 0;
  background: linear-gradient(135deg, rgba(139,92,246,0.04), transparent);
  opacity: 0; transition: opacity 0.3s;
}
.bento-card:hover {
  border-color: rgba(139,92,246,0.3);
  background: rgba(139,92,246,0.03); transform: translateY(-2px);
}
.bento-card:hover::before { opacity: 1; }
.bento-wide { grid-column: span 2; }
@media (max-width: 700px) {
  .bento-grid { grid-template-columns: 1fr; }
  .bento-wide { grid-column: span 1; }
}
.qw-num {
  font-size: 2.6rem; font-weight: 900; letter-spacing: -0.04em; line-height: 1;
  background: linear-gradient(135deg, white 30%, var(--accent));
  -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;
}
.qw-label {
  font-size: 0.68rem; color: var(--muted); text-transform: uppercase;
  letter-spacing: 0.1em; margin-top: 0.35rem;
}
.status-dot {
  width: 8px; height: 8px; border-radius: 50%; background: #34d399;
  box-shadow: 0 0 0 0 rgba(52,211,153,0.4);
  animation: statusPulse 2.2s ease-in-out infinite;
}
@keyframes statusPulse {
  0%,100% { box-shadow: 0 0 0 0 rgba(52,211,153,0.4); }
  50%     { box-shadow: 0 0 0 8px rgba(52,211,153,0); }
}
.tag-bubble {
  display: inline-flex; align-items: center; gap: 0.4rem;
  padding: 0.35rem 0.8rem; border-radius: 50px;
  border: 1px solid rgba(255,255,255,0.07);
  background: rgba(255,255,255,0.03); font-size: 0.75rem; color: var(--muted);
  text-decoration: none; transition: all 0.25s;
}
.tag-bubble:hover { border-color: rgba(139,92,246,0.35); color: #c4b5fd; }

/* ── MARQUEE ── */
.marquee-wrapper {
  overflow: hidden;
  mask-image: linear-gradient(90deg, transparent 0%, black 8%, black 92%, transparent 100%);
  -webkit-mask-image: linear-gradient(90deg, transparent 0%, black 8%, black 92%, transparent 100%);
}
.marquee-track {
  display: flex; gap: 0.75rem; width: max-content;
  animation: marquee 28s linear infinite;
}
.marquee-track.reverse { animation-direction: reverse; animation-duration: 22s; }
.marquee-wrapper:hover .marquee-track { animation-play-state: paused; }
@keyframes marquee {
  from { transform: translateX(0); }
  to   { transform: translateX(-50%); }
}
.tech-badge {
  display: inline-flex; align-items: center; gap: 0.5rem;
  padding: 0.55rem 1.1rem; border-radius: 50px;
  border: 1px solid var(--border); background: rgba(255,255,255,0.02);
  font-size: 0.8rem; white-space: nowrap; color: var(--muted); transition: all 0.3s;
}
.tech-badge:hover {
  border-color: rgba(139,92,246,0.4);
  color: #c4b5fd; background: rgba(139,92,246,0.06);
}
.tech-badge .dot {
  width: 5px; height: 5px; border-radius: 50%;
  background: var(--accent); opacity: 0.5;
}

/* ── SKILL CARDS ── */
.skill-grid {
  display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 1rem;
}
.skill-card {
  background: var(--card); border: 1px solid var(--border);
  border-radius: 16px; padding: 1.6rem; position: relative; overflow: hidden;
  transition: all 0.35s;
}
.skill-card::after {
  content: ''; position: absolute; top: 0; left: 0; width: 100%; height: 2px;
  background: linear-gradient(90deg, var(--accent), var(--cyan)); opacity: 0; transition: opacity 0.3s;
}
.skill-card:hover {
  border-color: rgba(139,92,246,0.3); background: rgba(139,92,246,0.03);
  transform: translateY(-4px); box-shadow: 0 20px 60px rgba(0,0,0,0.5);
}
.skill-card:hover::after { opacity: 1; }
.sk-title { font-size: 0.85rem; font-weight: 700; color: var(--text); }
.skill-bars { display: flex; flex-direction: column; gap: 0.8rem; }
.sb-row { display: flex; justify-content: space-between; align-items: center; }
.sb-name { font-size: 0.74rem; color: var(--muted); }
.sb-pct  { font-size: 0.66rem; font-family: monospace; color: #2e4a60; }
.sb-track {
  height: 3px; background: rgba(255,255,255,0.05);
  border-radius: 50px; overflow: hidden; margin-top: 0.2rem;
}
.sb-fill {
  height: 100%; width: 0; border-radius: 50px;
  background: linear-gradient(90deg, var(--accent), var(--cyan));
  transition: width 1.3s cubic-bezier(0.4,0,0.2,1);
}

/* ── EXPERIENCE TIMELINE ── */
.tl-container { position: relative; padding-left: 2.25rem; }
.tl-vline {
  position: absolute; left: 0; top: 12px;
  width: 1px; height: 0;
  background: linear-gradient(#8b5cf6, rgba(139,92,246,0.1));
  transition: height 1.5s ease;
}
.tl-entry { position: relative; margin-bottom: 2.5rem; }
.tl-entry:last-child { margin-bottom: 0; }
.tl-dot-outer {
  position: absolute; left: -2.6rem; top: 1.15rem;
  width: 14px; height: 14px; border-radius: 50%;
  border: 1px solid rgba(139,92,246,0.4); background: var(--bg);
  display: flex; align-items: center; justify-content: center;
}
.tl-dot-inner {
  width: 6px; height: 6px; border-radius: 50%;
  background: var(--accent); box-shadow: 0 0 10px var(--accent);
}
.exp-card {
  background: rgba(255,255,255,0.02); border: 1px solid var(--border);
  border-radius: 16px; padding: 1.75rem 2rem; position: relative; overflow: hidden;
  transition: all 0.35s;
}
.exp-card::before {
  content: ''; position: absolute; left: 0; top: 0;
  width: 2px; height: 0;
  background: linear-gradient(var(--accent), var(--cyan));
  transition: height 0.5s cubic-bezier(0.4,0,0.2,1);
}
.exp-card:hover { border-color: rgba(139,92,246,0.25); background: rgba(139,92,246,0.03); }
.exp-card:hover::before { height: 100%; }
.exp-header {
  display: flex; flex-wrap: wrap; gap: 1rem; align-items: flex-start;
  justify-content: space-between; margin-bottom: 1.25rem;
}
.exp-role    { font-size: 1.05rem; font-weight: 700; color: var(--text); }
.exp-company { font-size: 0.8rem; font-family: 'JetBrains Mono', monospace; color: var(--accent); margin-top: 0.2rem; font-weight: 500; }
.exp-period  {
  padding: 0.25rem 0.8rem; border-radius: 50px;
  border: 1px solid rgba(139,92,246,0.25); background: rgba(139,92,246,0.07);
  font-family: 'JetBrains Mono', monospace; font-size: 0.7rem; color: #a78bfa;
  white-space: nowrap; flex-shrink: 0;
}
.ach-list { display: flex; flex-direction: column; gap: 0.6rem; margin-bottom: 1.25rem; }
.ach-row {
  display: flex; gap: 0.75rem; align-items: flex-start;
  padding: 0.6rem 0.75rem; border-radius: 8px;
  background: rgba(255,255,255,0.015); border: 1px solid transparent;
  transition: all 0.2s;
}
.ach-row:hover { background: rgba(139,92,246,0.05); border-color: rgba(139,92,246,0.15); }
.ach-kpi {
  flex-shrink: 0; padding: 0.15rem 0.6rem; border-radius: 5px;
  background: rgba(139,92,246,0.12); border: 1px solid rgba(139,92,246,0.25);
  font-family: 'JetBrains Mono', monospace; font-size: 0.67rem; font-weight: 700;
  color: #c4b5fd; white-space: nowrap; margin-top: 1px;
}
.ach-text { font-size: 0.82rem; color: var(--muted); line-height: 1.55; }
.ach-text strong { color: #94a3b8; font-weight: 600; }
.tech-row { display: flex; flex-wrap: wrap; gap: 0.35rem; }
.tech-pill {
  padding: 0.2rem 0.6rem; border-radius: 4px;
  background: rgba(255,255,255,0.03); border: 1px solid rgba(255,255,255,0.07);
  font-family: 'JetBrains Mono', monospace; font-size: 0.68rem; color: #475569;
  transition: all 0.2s;
}
.tech-pill:hover { color: #94a3b8; border-color: rgba(255,255,255,0.14); }

/* ── PROJECT CARDS ── */
.proj-grid {
  display: grid; grid-template-columns: repeat(auto-fit, minmax(340px, 1fr)); gap: 1.25rem;
}
@media (max-width: 500px) { .proj-grid { grid-template-columns: 1fr; } }
.proj-card {
  background: rgba(255,255,255,0.02); border: 1px solid var(--border);
  border-radius: 18px; padding: 2rem; position: relative; overflow: hidden;
  transition: all 0.4s cubic-bezier(0.4,0,0.2,1);
}
.proj-card-glow {
  position: absolute; inset: 0;
  background: radial-gradient(circle at var(--mx, 50%) var(--my, 50%), rgba(139,92,246,0.09) 0%, transparent 65%);
  opacity: 0; transition: opacity 0.3s;
}
.proj-card:hover {
  border-color: rgba(139,92,246,0.45);
  transform: translateY(-7px);
  box-shadow: 0 35px 90px rgba(0,0,0,0.6), 0 0 0 1px rgba(139,92,246,0.12);
}
.proj-card:hover .proj-card-glow { opacity: 1; }
.proj-top {
  display: flex; align-items: flex-start; justify-content: space-between; margin-bottom: 1rem;
}
.proj-icon { font-size: 2rem; }
.proj-link-icon { color: #334155; transition: color 0.2s; }
.proj-link-icon:hover { color: var(--accent); }
.proj-title { font-size: 1rem; font-weight: 700; color: var(--text); margin-bottom: 0.5rem; letter-spacing: -0.01em; }
.proj-desc  { font-size: 0.83rem; color: var(--muted); line-height: 1.65; margin-bottom: 1rem; }
.proj-kpis  { display: flex; flex-wrap: wrap; gap: 0.5rem; margin-bottom: 1.25rem; }
.proj-kpi   {
  padding: 0.22rem 0.65rem; border-radius: 50px;
  background: rgba(34,211,238,0.07); border: 1px solid rgba(34,211,238,0.22);
  font-family: 'JetBrains Mono', monospace; font-size: 0.7rem;
  color: #22d3ee; font-weight: 600;
}

/* ── EDUCATION ── */
.edu-card {
  background: rgba(255,255,255,0.02); border: 1px solid var(--border);
  border-radius: 18px; overflow: hidden; max-width: 500px;
  transition: all 0.3s;
}
.edu-card:hover { border-color: rgba(139,92,246,0.3); transform: translateY(-3px); }
.edu-gradient-bar { height: 2px; background: linear-gradient(90deg, var(--accent), var(--cyan), var(--pink)); }
.edu-body { padding: 1.75rem; display: flex; gap: 1.25rem; }

/* ── CONTACT ── */
#contact { text-align: center; }
.contact-cta-title {
  font-size: clamp(2.5rem, 5vw, 4.5rem); font-weight: 900;
  letter-spacing: -0.03em; line-height: 1.05; margin-bottom: 1.25rem;
}
.contact-cards {
  display: grid; grid-template-columns: repeat(auto-fit, minmax(170px, 1fr));
  gap: 0.75rem; max-width: 730px; margin: 0 auto;
}
.c-card {
  background: rgba(255,255,255,0.02); border: 1px solid var(--border);
  border-radius: 14px; padding: 1.25rem 1rem;
  text-decoration: none; display: flex; flex-direction: column; align-items: center; gap: 0.75rem;
  text-align: center; transition: all 0.3s; position: relative; overflow: hidden;
}
.c-card::after {
  content: ''; position: absolute; bottom: 0; left: 0; right: 0; height: 2px;
  background: linear-gradient(90deg, var(--accent), var(--cyan));
  transform: scaleX(0); transition: transform 0.3s;
}
.c-card:hover {
  border-color: rgba(139,92,246,0.3); background: rgba(139,92,246,0.05);
  transform: translateY(-4px); box-shadow: 0 14px 40px rgba(139,92,246,0.14);
}
.c-card:hover::after { transform: scaleX(1); }
.c-icon-wrap {
  width: 44px; height: 44px; border-radius: 12px;
  background: rgba(139,92,246,0.1); border: 1px solid rgba(139,92,246,0.22);
  display: flex; align-items: center; justify-content: center;
  color: var(--accent); transition: background 0.3s, border-color 0.3s;
}
.c-card:hover .c-icon-wrap { background: rgba(139,92,246,0.2); border-color: rgba(139,92,246,0.5); }
.c-label { font-size: 0.65rem; text-transform: uppercase; letter-spacing: 0.1em; color: var(--muted); }
.c-value { font-size: 0.77rem; font-weight: 600; color: var(--text); word-break: break-all; }

/* ── FOOTER ── */
footer {
  padding: 2.5rem 2rem; border-top: 1px solid rgba(255,255,255,0.05);
  background: var(--surface); text-align: center;
}

/* ── REVEAL ── */
.reveal { opacity: 0; transform: translateY(28px); }
"""

JS = r"""
/* ── GSAP SETUP ── */
gsap.registerPlugin(ScrollTrigger);

/* ── CURSOR ── */
const cursorEl = document.getElementById('cursor');
if (cursorEl && matchMedia('(pointer: fine)').matches) {
  gsap.set(cursorEl, { xPercent: -50, yPercent: -50 });
  let mouseX = 0, mouseY = 0;
  window.addEventListener('mousemove', e => {
    mouseX = e.clientX; mouseY = e.clientY;
    gsap.to(cursorEl, { x: mouseX, y: mouseY, duration: 0.08, ease: 'none' });
  });
  const hoverEls = document.querySelectorAll('a, button, .bento-card, .proj-card, .skill-card, .exp-card, .c-card, .edu-card');
  hoverEls.forEach(el => {
    el.addEventListener('mouseenter', () => cursorEl.classList.add('hovering'));
    el.addEventListener('mouseleave', () => cursorEl.classList.remove('hovering'));
  });
  window.addEventListener('mousedown', () => cursorEl.classList.add('clicking'));
  window.addEventListener('mouseup',   () => cursorEl.classList.remove('clicking'));
}

/* ── SCROLL PROGRESS ── */
const progressBar = document.getElementById('progress');
window.addEventListener('scroll', () => {
  const scrolled = (window.scrollY / (document.body.scrollHeight - window.innerHeight)) * 100;
  progressBar.style.width = scrolled + '%';
}, { passive: true });

/* ── NAVBAR ── */
const navbar = document.getElementById('navbar');
window.addEventListener('scroll', () => {
  navbar.classList.toggle('scrolled', window.scrollY > 60);
}, { passive: true });

/* ── ACTIVE NAV LINK ── */
const sections = document.querySelectorAll('section[id]');
const navLinks = document.querySelectorAll('.nav-links a');
const sObs = new IntersectionObserver(entries => {
  entries.forEach(e => {
    if (e.isIntersecting)
      navLinks.forEach(a => a.classList.toggle('active', a.getAttribute('href') === '#' + e.target.id));
  });
}, { rootMargin: '-40% 0px -55% 0px' });
sections.forEach(s => sObs.observe(s));

/* ── MOBILE MENU ── */
const burger     = document.getElementById('burger');
const mobileMenu = document.getElementById('mobile-menu');
const bars       = burger ? burger.querySelectorAll('span') : [];
burger && burger.addEventListener('click', () => {
  const open = mobileMenu.classList.toggle('open');
  if (bars[0]) bars[0].style.transform = open ? 'translateY(7px) rotate(45deg)' : '';
  if (bars[1]) bars[1].style.opacity   = open ? '0' : '1';
  if (bars[2]) bars[2].style.transform = open ? 'translateY(-7px) rotate(-45deg)' : '';
  document.body.style.overflow = open ? 'hidden' : '';
  mobileMenu.setAttribute('aria-hidden', String(!open));
});
mobileMenu && mobileMenu.querySelectorAll('a').forEach(l => {
  l.addEventListener('click', () => {
    mobileMenu.classList.remove('open');
    if (bars[0]) bars[0].style.transform = '';
    if (bars[1]) bars[1].style.opacity   = '1';
    if (bars[2]) bars[2].style.transform = '';
    document.body.style.overflow = '';
    mobileMenu.setAttribute('aria-hidden', 'true');
  });
});

/* ── HERO ENTRANCE (GSAP timeline) ── */
const heroTl = gsap.timeline({ delay: 0.25 });
heroTl
  .to('.hero-badge',    { opacity:1, y:0, duration:0.7, ease:'power3.out' })
  .to('.hero-name',     { opacity:1, y:0, duration:0.9, ease:'power3.out' }, '-=0.35')
  .to('.hero-role-row', { opacity:1, y:0, duration:0.6, ease:'power3.out' }, '-=0.45')
  .to('.hero-desc',     { opacity:1, y:0, duration:0.6, ease:'power3.out' }, '-=0.35')
  .to('.hero-ctas',     { opacity:1, y:0, duration:0.6, ease:'power3.out' }, '-=0.3')
  .to('.hero-stats',    { opacity:1, y:0, duration:0.6, ease:'power3.out' }, '-=0.25');

/* ── SCROLL REVEALS ── */
gsap.utils.toArray('.reveal').forEach(el => {
  const delay = parseFloat(el.style.transitionDelay || '0') * 1000;
  gsap.fromTo(el,
    { opacity: 0, y: 28 },
    {
      opacity: 1, y: 0, duration: 0.75, ease: 'power3.out',
      delay: delay / 1000,
      scrollTrigger: { trigger: el, start: 'top 88%', toggleActions: 'play none none none' }
    }
  );
});

/* ── SKILL BARS ── */
document.querySelectorAll('.sb-fill').forEach(bar => {
  ScrollTrigger.create({
    trigger: bar, start: 'top 90%',
    onEnter: () => { bar.style.width = bar.dataset.w + '%'; }
  });
});

/* ── COUNTER ANIMATION ── */
document.querySelectorAll('.hero-stat-num[data-count]').forEach(el => {
  ScrollTrigger.create({
    trigger: el, start: 'top 90%',
    onEnter: () => {
      const target   = parseFloat(el.dataset.count);
      const decimals = parseInt(el.dataset.dec || '0');
      const suffix   = el.dataset.suffix || '';
      const dur      = 1800;
      const t0       = performance.now();
      const tick = now => {
        const t   = Math.min((now - t0) / dur, 1);
        const ease = 1 - Math.pow(1 - t, 3);
        el.textContent = (target * ease).toFixed(decimals) + suffix;
        if (t < 1) requestAnimationFrame(tick);
      };
      requestAnimationFrame(tick);
    }
  });
});

/* ── TIMELINE LINE DRAW ── */
const tlLine = document.getElementById('tlLine');
if (tlLine) {
  const container = tlLine.parentElement;
  ScrollTrigger.create({
    trigger: container,
    start: 'top 80%',
    end: 'bottom 30%',
    onEnter: () => {
      const h = container.scrollHeight - 24;
      tlLine.style.height = h + 'px';
    }
  });
}

/* ── MARQUEE CLONE (seamless loop) ── */
['marq1','marq2'].forEach(id => {
  const track = document.getElementById(id);
  if (!track) return;
  const clone = track.cloneNode(true);
  clone.setAttribute('aria-hidden', 'true');
  track.parentElement.appendChild(clone);
});

/* ── PROJECT CARD GLOW (mouse follow) ── */
document.querySelectorAll('.proj-card').forEach(card => {
  card.addEventListener('mousemove', e => {
    const r = card.getBoundingClientRect();
    card.style.setProperty('--mx', ((e.clientX - r.left) / r.width  * 100) + '%');
    card.style.setProperty('--my', ((e.clientY - r.top ) / r.height * 100) + '%');
  });
});

/* ── MAGNETIC BUTTONS ── */
document.querySelectorAll('.magnetic').forEach(el => {
  el.addEventListener('mousemove', e => {
    const r = el.getBoundingClientRect();
    const x = (e.clientX - r.left - r.width  / 2) * 0.28;
    const y = (e.clientY - r.top  - r.height / 2) * 0.28;
    gsap.to(el, { x, y, duration: 0.35, ease: 'power2.out' });
  });
  el.addEventListener('mouseleave', () => {
    gsap.to(el, { x: 0, y: 0, duration: 0.6, ease: 'elastic.out(1.1,0.5)' });
  });
});
"""

import os
os.chdir(r'F:\Personal\Portfolio')

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(HTML)
print('index.html written:', len(HTML), 'chars')

with open('styles.css', 'w', encoding='utf-8') as f:
    f.write(CSS)
print('styles.css written:', len(CSS), 'chars')

with open('script.js', 'w', encoding='utf-8') as f:
    f.write(JS)
print('script.js written:', len(JS), 'chars')

print('\nAll files written successfully!')
