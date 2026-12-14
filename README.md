<!--
  Profile README for https://github.com/tirandagan
  The images in assets/ are built by design/build.py (python3 design/build.py).
  Star counts are live Shields badges.
-->

<div align="center">

  <img src="./assets/hero.webp" width="960" alt="Tiran Dagan. AI, hacker, maker, PhD candidate. I build AI agents that do careful work, and the tools that let you check it. Claude Code plugins, knowledge brains, LLM research, ham radio." />

  <br />

  <a href="https://github.com/tirandagan?tab=repositories&sort=stargazers"><img src="https://img.shields.io/github/stars/tirandagan?affiliations=OWNER&label=open-source%20stars&style=for-the-badge&color=F5B041&labelColor=0F1528" height="28" alt="Total GitHub stars on Tiran Dagan's repositories" /></a>
  <a href="https://www.stevens.edu"><img src="https://img.shields.io/badge/PhD%20candidate-Stevens-A32638?style=for-the-badge&labelColor=0F1528" height="28" alt="PhD candidate at Stevens Institute of Technology" /></a>
  <img src="https://img.shields.io/badge/Hoboken%2C%20NJ-0F1528?style=for-the-badge" height="28" alt="Based in Hoboken, New Jersey" />

</div>

<br />

I'm a PhD candidate at Stevens Institute of Technology in Hoboken, New Jersey. Lately most of what I build is tooling for artificial intelligence (AI) coding agents, Claude Code in particular: plugins that review research papers, draw diagrams and drive a browser, and knowledge brains that give an agent a cited body of expertise to answer from. My research asks how much of a specification-mining pipeline a large language model (LLM) can take over. I also write software for ham radio.

---

## Claude Code plugins and skills

Plugins and skills for [Claude Code](https://claude.com/claude-code), Anthropic's coding agent. Each repository's README has the install command.

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/tirandagan/agentic-paper-reviewer"><img src="./assets/covers/agentic-paper-reviewer.webp" width="440" alt="Agentic Paper Reviewer: a Claude Code plugin that writes a grounded referee report on your research paper" /></a>
      <br /><br />
      <strong><a href="https://github.com/tirandagan/agentic-paper-reviewer">agentic-paper-reviewer</a></strong> &nbsp; <a href="https://github.com/tirandagan/agentic-paper-reviewer/stargazers"><img src="https://img.shields.io/github/stars/tirandagan/agentic-paper-reviewer?style=flat-square&color=F5B041&label=stars" align="absmiddle" alt="agentic-paper-reviewer GitHub stars" /></a>
      <br />
      Writes a referee report on your own research paper in the style of the International Conference on Learning Representations (ICLR), with a novelty check against arXiv. Every weakness is tied to a quote or an arXiv ID. Blind-tested on 14 ICLR 2025 papers, its scores ranked them much as the human reviewers did (Spearman 0.66 and 0.74).
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/tirandagan/claude-diagram-generator"><img src="./assets/covers/claude-diagram-generator.webp" width="440" alt="Diagram Generator: a Claude Code plugin that turns a one-sentence description into a rendered, editable diagram" /></a>
      <br /><br />
      <strong><a href="https://github.com/tirandagan/claude-diagram-generator">claude-diagram-generator</a></strong> &nbsp; <a href="https://github.com/tirandagan/claude-diagram-generator/stargazers"><img src="https://img.shields.io/github/stars/tirandagan/claude-diagram-generator?style=flat-square&color=38BDF8&label=stars" align="absmiddle" alt="claude-diagram-generator GitHub stars" /></a>
      <br />
      Describe a diagram in a sentence, or point Claude at your code. It picks the right type from more than 20, writes clean source, renders it through Kroki, fixes its own render errors and saves the image beside its editable source. Listed in Anthropic's plugin directory.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/tirandagan/stevens-jarvis"><img src="./assets/covers/stevens-jarvis.webp" width="440" alt="Jarvis: a Claude Code skill that gets GPU jobs started on the Stevens JARVIS Slurm cluster within a wait budget" /></a>
      <br /><br />
      <strong><a href="https://github.com/tirandagan/stevens-jarvis">stevens-jarvis</a></strong>
      <br />
      A skill for JARVIS, the Slurm graphics processing unit (GPU) cluster at Stevens. It sets up passwordless login, dry-runs your job, and when the job won't start within your wait budget it lists the alternatives and what each one costs. Every fact in it was measured on the cluster.
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/tirandagan/claude-chrome-wsl-fix"><img src="./assets/covers/wsl-browser-bridge.webp" width="440" alt="WSL Browser Bridge: a Claude Code plugin that lets Claude Code inside WSL drive Chrome" /></a>
      <br /><br />
      <strong><a href="https://github.com/tirandagan/claude-chrome-wsl-fix">WSL Browser Bridge</a></strong>
      <br />
      Lets Claude Code running inside Windows Subsystem for Linux (WSL) use a browser: Claude in Chrome from VS Code, or the Chrome already installed on your Windows desktop. The fix took a day to find; it should take you two minutes.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/tirandagan/herdr-mission-control"><img src="./assets/covers/herdr-mission-control.webp" width="440" alt="Mission Control: a Claude Code skill that shows every agent you run in Herdr on one live board" /></a>
      <br /><br />
      <strong><a href="https://github.com/tirandagan/herdr-mission-control">herdr-mission-control</a></strong>
      <br />
      A live mission-control board for the agents you run in parallel in <a href="https://herdr.dev">Herdr</a>. Your tab holds the orchestrator and the board, and the workers go to their own tab. Each agent's status, task, progress, tokens and latest reply are on one screen, and a click takes you to that agent.
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/tirandagan/day-one-spec"><img src="./assets/covers/day-one-spec.webp" width="440" alt="Day-one spec: a Claude Code skill that writes the specification for a new web application before any code exists" /></a>
      <br /><br />
      <strong><a href="https://github.com/tirandagan/day-one-spec">day-one-spec</a></strong> &nbsp; <a href="https://github.com/tirandagan/day-one-spec/stargazers"><img src="https://img.shields.io/github/stars/tirandagan/day-one-spec?style=flat-square&color=60A5FA&label=stars" align="absmiddle" alt="day-one-spec GitHub stars" /></a>
      <br />
      Writes the specification for a new web application before any code exists, as a small linked wiki a coding agent reads on demand. Eight prompts ask the questions a founding spec owes, one family at a time, and write the pages from your answers only: every sentence traced to the turn it came from, every open point left open, and a script that checks the result and makes the agent's copy.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/tirandagan/dixi-transcriber"><img src="./assets/covers/dixi-transcriber.webp" width="440" alt="Dixi: push-to-talk dictation into Claude Code, with local speech recognition and cleanup, on Mac, Windows and Linux" /></a>
      <br /><br />
      <strong><a href="https://github.com/tirandagan/dixi-transcriber">dixi-transcriber</a></strong> &nbsp; <a href="https://github.com/tirandagan/dixi-transcriber/stargazers"><img src="https://img.shields.io/github/stars/tirandagan/voice-dictate?style=flat-square&color=FB923C&label=stars" align="absmiddle" alt="dixi-transcriber GitHub stars" /></a>
      <br />
      Dixi: talk to Claude Code instead of typing. Hold fn, speak, release: the words are transcribed, cleaned up and pasted into the terminal in about half a second. A Rust desktop app for Mac, Windows and Linux; speech recognition and cleanup run on the machine's own GPU, so nothing leaves it and there is no subscription. It turns spoken lists into numbered lists, applies "no, I meant" corrections, and learns the names and emails it gets wrong once.
    </td>
    <td width="50%" valign="top"></td>
  </tr>
</table>

## Knowledge brains for AI agents

A knowledge brain is an Obsidian vault of source-cited notes that an agent reads before it answers, so each piece of advice traces back to a dated source. All of them are advisory and read-only.

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/tirandagan/presentation-brain"><img src="./assets/covers/presentation-brain.webp" width="440" alt="Presentation Brain: a presentation coach for AI agents that critiques story, slides and timing" /></a>
      <br /><br />
      <strong><a href="https://github.com/tirandagan/presentation-brain">presentation-brain</a></strong>
      <br />
      A presentation coach for your agent. Give it your deck, your talk track and the room you're speaking in, and it critiques the whole talk: story first, then the slides, then the clock. Every finding comes with a fix and a citation, drawn from 185 dated sources.
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/tirandagan/special-ed-teaching-brain"><img src="./assets/covers/special-ed-teaching-brain.webp" width="440" alt="Special Ed Teaching Brain: research-backed guidance for teachers of autistic and ADHD students" /></a>
      <br /><br />
      <strong><a href="https://github.com/tirandagan/special-ed-teaching-brain">special-ed-teaching-brain</a></strong>
      <br />
      A coach for general education teachers from kindergarten to grade 8. Ask how to reach the autistic students and students with attention deficit hyperactivity disorder (ADHD) in your class, and it answers from research: what to try on Monday, who the evidence was studied on, and where it runs out. 459 verified sources, 78 notes.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/tirandagan/algorithmic-complexity-brain"><img src="./assets/covers/algorithmic-complexity-brain.webp" width="440" alt="Algorithmic Complexity Brain: a study partner for a PhD theory of computation course, with story-driven lectures, labs and hint-only problem-set coaching" /></a>
      <br /><br />
      <strong><a href="https://github.com/tirandagan/algorithmic-complexity-brain">algorithmic-complexity-brain</a></strong>
      <br />
      A study partner for CS 601, the required PhD core course in theory of computation at Stevens. Each of the 22 lectures is told as a story from the original papers, with animated infographics, a browser lab and a self-check. Ask your agent to explain, quiz you or check a proof; for problem sets it gives hints, never answers. 193 verified sources, 16 labs, and links into the Automata app below.
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/tirandagan/discrete-math-foundations-brain"><img src="./assets/covers/discrete-math-foundations-brain.webp" width="440" alt="Discrete Math Foundations Brain: a study partner for a graduate discrete math course, with illustrated lectures, graded homework walkthroughs and exam-style practice" /></a>
      <br /><br />
      <strong><a href="https://github.com/tirandagan/discrete-math-foundations-brain">discrete-math-foundations-brain</a></strong>
      <br />
      A study partner for CS 810-B, the Stevens graduate course in logic, proofs and foundational math. It covers all 26 lectures, from truth tables to the halting problem, each with illustrated explanations and a self-check. Every homework problem is walked through the way the instructor grades it. Ask your agent for practice in the style of the course's own exams: an 83-question bank, a practice final and a plan for the one page of notes. 86 infographics, 76 dated sources.
    </td>
  </tr>
</table>

## Research

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/tirandagan/caruca_v2"><img src="./assets/covers/caruca-v2.webp" width="440" alt="Caruca v2: PhD research on how much of a specification-mining pipeline for shell commands an LLM can carry out" /></a>
      <br /><br />
      <strong><a href="https://github.com/tirandagan/caruca_v2">caruca_v2</a></strong>
      <br />
      My PhD project. Caruca (Lamprou et al., 2025) mines specifications for opaque shell commands with hand-written code and a single LLM step. Caruca v2 puts an LLM in place of each stage and measures the result against the original and against human ground truth, on correctness, cost, coverage and reproducibility.
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/tirandagan/caruca-naive-llm"><img src="./assets/covers/caruca-naive-llm.webp" width="440" alt="Naive LLM vs Caruca: a single Claude Code session writes the specification files that Caruca mines, compared three ways" /></a>
      <br /><br />
      <strong><a href="https://github.com/tirandagan/caruca-naive-llm">caruca-naive-llm</a></strong>
      <br />
      The control experiment for Caruca v2. A fresh Claude Code session gets a problem statement, two format descriptions and four worked examples, then writes a command's syntax file and its annotation file for the PaSh shell parallelizer on its own. Its files are compared with Caruca's output and with ground truth on 79 commands, and run inside PaSh's benchmark suite on a 64-core cluster node.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/tirandagan/cs.801c.hpc"><img src="./assets/covers/certified-rescore.webp" width="440" alt="Certified Rescore Windows: exact embedding search on one H100 GPU from error-bounded 8-bit codes" /></a>
      <br /><br />
      <strong><a href="https://github.com/tirandagan/cs.801c.hpc">Certified Rescore Windows</a></strong> &nbsp;·&nbsp; <a href="https://github.com/tirandagan/cs.801c.hpc/blob/main/docs/paper/ieee/draft_2026-11-20.pdf">paper</a>
      <br />
      Exact nearest-neighbor search for retrieval-augmented generation (RAG) on one NVIDIA H100. A first pass scores every stored embedding from an error-bounded 8-bit code; a second rescores at full precision only the rows the bound cannot rule out, so the top ten is always exact. On one million real embeddings a query took a median of 1.12 ms with a quarter of the GPU memory. With William Eiers and Xiaodong Yu, for the IWBDR-6 workshop at IEEE BigData 2026.
    </td>
    <td width="50%" valign="top">
      <a href="https://computation-theory-app.vercel.app"><img src="./assets/covers/automata.webp" width="440" alt="Automata: an interactive theory of computation course where learners draw and run machines" /></a>
      <br /><br />
      <strong><a href="https://github.com/tirandagan/computation-theory-app">Automata</a></strong> &nbsp;·&nbsp; <a href="https://computation-theory-app.vercel.app">live demo</a>
      <br />
      An interactive theory of computation course built on Sipser's textbook. Learners draw automata and run the machines across all three parts of the book: automata and languages, computability, and complexity. The simulation engines are written from scratch.
    </td>
  </tr>
</table>

## AI and data engineering

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="https://github.com/tirandagan/AdvancedRAGingest"><img src="./assets/covers/advanced-rag-ingest.webp" width="290" alt="Advanced RAG Ingest: PDF partitioning and chunking with Unstructured.io" /></a><br />
      <strong><a href="https://github.com/tirandagan/AdvancedRAGingest">AdvancedRAGingest</a></strong> <a href="https://github.com/tirandagan/AdvancedRAGingest/stargazers"><img src="https://img.shields.io/github/stars/tirandagan/AdvancedRAGingest?style=flat-square&color=FB923C&label=%E2%98%85" align="absmiddle" alt="AdvancedRAGingest GitHub stars" /></a><br />
      <sub>Partitions, enriches and chunks complex Portable Document Format (PDF) files with Unstructured.io, ready for retrieval-augmented generation (RAG).</sub>
    </td>
    <td width="33%" valign="top">
      <a href="https://github.com/tirandagan/llm-workflow-server"><img src="./assets/covers/llm-workflow-server.webp" width="290" alt="LLM Workflow Server: an asynchronous AI workflow microservice built on FastAPI and Celery" /></a><br />
      <strong><a href="https://github.com/tirandagan/llm-workflow-server">llm-workflow-server</a></strong> <a href="https://github.com/tirandagan/llm-workflow-server/stargazers"><img src="https://img.shields.io/github/stars/tirandagan/llm-workflow-server?style=flat-square&color=818CF8&label=%E2%98%85" align="absmiddle" alt="llm-workflow-server GitHub stars" /></a><br />
      <sub>A FastAPI and Celery microservice that runs LLM workflows in the background, with caching and thorough error handling.</sub>
    </td>
    <td width="33%" valign="top">
      <a href="https://github.com/tirandagan/whisper-media-catalog"><img src="./assets/covers/whisper-media-catalog.webp" width="290" alt="Whisper Media Catalog: transcribes and catalogs a video library with Whisper and GPT-4o" /></a><br />
      <strong><a href="https://github.com/tirandagan/whisper-media-catalog">whisper-media-catalog</a></strong><br />
      <sub>Transcribes a video library with Whisper, has GPT-4o write titles, summaries and keywords, and stores it all in SQLite with Excel exports.</sub>
    </td>
  </tr>
</table>

## Ham radio and maker projects

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="https://github.com/tirandagan/fccULSloader"><img src="./assets/covers/offline-callsign-lookup.webp" width="290" alt="Offline Callsign Lookup: a local SQLite copy of the FCC amateur radio license database" /></a><br />
      <strong><a href="https://github.com/tirandagan/fccULSloader">fccULSloader</a></strong> <a href="https://github.com/tirandagan/fccULSloader/stargazers"><img src="https://img.shields.io/github/stars/tirandagan/fccULSloader?style=flat-square&color=22D3EE&label=%E2%98%85" align="absmiddle" alt="fccULSloader GitHub stars" /></a><br />
      <sub>A local SQLite copy of the Federal Communications Commission (FCC) amateur radio license database, with a command line and a web interface. Looks up US and Canadian callsigns offline.</sub>
    </td>
    <td width="33%" valign="top">
      <a href="https://github.com/tirandagan/backstop-python-js8call-api"><img src="./assets/covers/js8call-api.webp" width="290" alt="JS8Call API Client: a Python library for JS8Call with GPS grid square updates" /></a><br />
      <strong><a href="https://github.com/tirandagan/backstop-python-js8call-api">backstop-python-js8call-api</a></strong><br />
      <sub>A Python client for JS8Call's network interface. Global Positioning System (GPS) support keeps your grid square current as you move.</sub>
    </td>
    <td width="33%" valign="top">
      <a href="https://github.com/tirandagan/JS8Call-Settings-Viewer"><img src="./assets/covers/js8call-settings-viewer.webp" width="290" alt="JS8Call Settings Viewer: a terminal app that explains every JS8Call setting" /></a><br />
      <strong><a href="https://github.com/tirandagan/JS8Call-Settings-Viewer">JS8Call-Settings-Viewer</a></strong><br />
      <sub>A full-screen terminal app that explains every setting in your JS8Call configuration in plain language. Read-only by design.</sub>
    </td>
  </tr>
</table>

<sub>Also: <a href="https://github.com/tirandagan/SubmarineSim">SubmarineSim</a>, a Teensy-based submarine simulator and control panel &middot; <a href="https://github.com/tirandagan/pi-shutdown-button">pi-shutdown-button</a>, a safe Raspberry Pi shutdown from one button &middot; <a href="https://github.com/tirandagan/service-listing-script">service-listing-script</a>, a readable listing of a Linux machine's services.</sub>

## Tools I build with

<p>
  <img src="https://skillicons.dev/icons?i=py,ts,react,nextjs,fastapi,postgres,supabase,sqlite,docker,vercel,bash,linux,raspberrypi,arduino,obsidian&perline=15" height="40" alt="Python, TypeScript, React, Next.js, FastAPI, PostgreSQL, Supabase, SQLite, Docker, Vercel, Bash, Linux, Raspberry Pi, Arduino, Obsidian" />
</p>

---

<h2 align="center">Connect</h2>

<p align="center">
  <a href="https://linkedin.com/in/tdagan"><img src="./assets/btn-linkedin.svg" width="132" height="46" alt="LinkedIn: Tiran Dagan" /></a>&nbsp;
  <a href="https://www.youtube.com/@TiranDagan"><img src="./assets/btn-youtube.svg" width="132" height="46" alt="YouTube: @TiranDagan" /></a>&nbsp;
  <a href="https://x.com/DaganTiran"><img src="./assets/btn-x.svg" width="162" height="46" alt="X: @DaganTiran" /></a>
</p>
