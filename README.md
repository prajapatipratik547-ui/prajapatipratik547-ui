<div align="center">

<a href="https://pratik-prajapati.vercel.app"><img src="assets/hero.svg" width="100%" alt="Pratik Prajapati — AI/ML Engineer · Applied AI · LLMs & RAG · Data Science"/></a>

<a href="https://pratik-prajapati.vercel.app"><img src="https://img.shields.io/badge/Portfolio-pratik--prajapati.vercel.app-22D3EE?style=for-the-badge&logo=vercel&logoColor=white&labelColor=0B1020" alt="Portfolio"/></a>
<a href="https://www.linkedin.com/in/pratikprajapati-ai"><img src="https://img.shields.io/badge/LinkedIn-pratikprajapati--ai-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white&labelColor=0B1020" alt="LinkedIn"/></a>
<a href="mailto:prajapatipratik547@gmail.com"><img src="https://img.shields.io/badge/Email-prajapatipratik547%40gmail.com-34D399?style=for-the-badge&logo=gmail&logoColor=white&labelColor=0B1020" alt="Email"/></a>

<sub><b>Jump to</b> &nbsp;→&nbsp; <a href="#30-second-scan">30-second scan</a> · <a href="#results">Results</a> · <a href="#architecture">Architecture</a> · <a href="#projects">Projects</a> · <a href="#engineering-quality">Quality</a> · <a href="#tech-stack">Tech stack</a> · <a href="#education">Education</a> · <a href="#hackathons--achievements">Hackathons</a></sub>

</div>

## 30-second scan

<table>
<tr><td><b>Looking for</b></td><td>AI/ML Engineer · Forward Deployed Engineer · Data Science <b>internships</b></td></tr>
<tr><td><b>What I do</b></td><td>Ship LLM applications end to end: RAG pipelines, tool-calling AI agents, LLM evaluation, APIs, tests and CI/CD</td></tr>
<tr><td><b>Best proof</b></td><td>Hybrid retrieval (dense + BM25 via Reciprocal Rank Fusion) lifted <b>Hit@5 from 84% to 95%</b> and <b>MRR from 0.695 to 0.804</b>, confirmed with paired bootstrap 95% confidence intervals</td></tr>
<tr><td><b>Shipped</b></td><td><b>5 deployed products</b> built from loosely defined real-world problems, each with automated tests</td></tr>
<tr><td><b>Education</b></td><td>B.Tech CSE (AI/DS & ML), NIAT – NxtWave Institute of Advanced Technologies · CGPA <b>8.36/10</b> · 2025–2029</td></tr>
<tr><td><b>Based in</b></td><td>Pune, India</td></tr>
</table>

I'm an AI/ML engineering undergraduate who builds LLM systems the way they're built in production: retrieval that is measured, answers that cite their sources (or admit they can't), agents that never guess numbers, and a test suite behind every project.

## Results

<img src="assets/results.svg" width="100%" alt="Evaluation report: Hit@5 rose from 84% to 95% and MRR from 0.695 to 0.804; 0.957 faithfulness and 0.90 answer accuracy with ragas; a 0.13 GB reranker matched the 1 GB default at about 4x lower latency, halving app memory from about 2.2 GB to about 1 GB"/>

## Architecture

<img src="assets/pipeline.svg" width="100%" alt="Robotics Hybrid RAG pipeline: question, dense retrieval (FastEmbed bge-small in Qdrant) and BM25, fused with Reciprocal Rank Fusion, reranked by a cross-encoder, answered by a Groq LLM with the exact page cited, evaluated with ragas"/>

<details>
<summary><b>Why it's built this way</b> (click to expand)</summary>
<br/>

- **Dense + BM25, not dense alone.** Datasheets are full of part numbers, register names and units that embeddings blur together. BM25 catches exact terms, dense retrieval catches meaning, and Reciprocal Rank Fusion merges the two rankings without score tuning.
- **Measured, not eyeballed.** A hand-built 85-question evaluation set, Hit@k and MRR, and paired bootstrap 95% confidence intervals to make sure the gain is real.
- **Right-sized reranker.** Benchmarked 5 cross-encoders. A 0.13 GB model matched the 1 GB default at ~4x lower latency, cutting app memory from ~2.2 GB to ~1 GB.
- **Grounded answers.** Every answer cites the exact page, or the assistant says it cannot answer. Judged with ragas using a separate LLM: 0.90 answer accuracy, 0.957 faithfulness.

</details>

## Projects

<a href="https://github.com/prajapatipratik547-ui/robotics-rag"><img src="assets/card-robotics-rag.svg" width="100%" alt="Robotics Hybrid RAG"/></a>

<a href="https://github.com/prajapatipratik547-ui/researchlens-ai"><img src="assets/card-researchlens.svg" width="49%" alt="ResearchLens AI"/></a>
<a href="https://github.com/prajapatipratik547-ui/Satark-ai"><img src="assets/card-satark.svg" width="49%" alt="Satark AI"/></a>
<a href="https://github.com/prajapatipratik547-ui/hawasaathi"><img src="assets/card-hawasaathi.svg" width="49%" alt="HawaSaathi"/></a>
<a href="https://github.com/prajapatipratik547-ui/gupt-pii-sanitizer"><img src="assets/card-gupt.svg" width="49%" alt="Gupt"/></a>

<sub>Click a card to open its repository, or expand a project below for details and live links.</sub>

<details>
<summary><b>Robotics Hybrid RAG</b> · hybrid-search RAG over technical documentation</summary>
<br/>

**Tech:** Python, Qdrant, BM25, FastEmbed (bge-small), Cross-Encoder Reranking, ragas, Groq, Streamlit, pytest

- Built a RAG assistant over 32 hardware datasheets and ROS 2 Nav2 docs (906 chunks) that cites the exact page per answer or says it cannot.
- Improved retrieval by fusing dense embeddings with BM25 through Reciprocal Rank Fusion: Hit@5 rose from 84% to 95% and MRR from 0.695 to 0.804 on a hand-built 85-question evaluation set, confirmed with paired bootstrap 95% confidence intervals.
- Benchmarked 5 cross-encoder rerankers; a 0.13 GB model matched the 1 GB default at ~4x lower latency, halving app memory (~2.2 to ~1 GB).
- Achieved 0.90 answer accuracy and 0.957 faithfulness with ragas (separate LLM as judge); 24 pytest tests run in CI.

[Repository](https://github.com/prajapatipratik547-ui/robotics-rag) · [Streamlit app](https://robotics-rag.streamlit.app/)

</details>

<details>
<summary><b>ResearchLens AI</b> · multi-document RAG research platform</summary>
<br/>

**Tech:** Google Gemini, BM25 Retrieval, Node.js, Express, React, TypeScript, MongoDB Atlas, Vitest

- Built and deployed a full-stack RAG platform answering strictly from uploaded PDF, DOCX and TXT files, citing the exact file and page.
- Reduced hallucinations with verbatim quote verification, server-side citations, confidence caps and an "insufficient evidence" fallback.
- Ranked chunks with BM25 under a 60K-character, per-document-capped context budget; surfaces findings, contradictions and gaps.
- Covered the REST API with 158 Vitest tests; deployed on Vercel, Render and MongoDB Atlas.

[Live demo](https://researchlens-ai-frontend.vercel.app) · [Repository](https://github.com/prajapatipratik547-ui/researchlens-ai)

</details>

<details>
<summary><b>Satark AI</b> · multilingual LLM scam-message detector · PromptWars × Kick To Tech 2026</summary>
<br/>

**Tech:** Google Gemini 2.5 Flash, TypeScript, React, Express, Zod, Docker

- Merged a 31-rule engine (English, Hindi, Hinglish) with Gemini structured JSON into a 0–100 scam-risk score, explained in 8 languages.
- Hardened against prompt injection (per-request boundaries, schema-only output); masks OTP, Aadhaar, PAN and card numbers before API calls.
- Shipped with 208 tests (~82% line coverage), CI and Docker; Lighthouse accessibility score of 100.

[Live demo](https://satark-ai-k8f6.onrender.com) · [Repository](https://github.com/prajapatipratik547-ui/Satark-ai)

</details>

<details>
<summary><b>HawaSaathi</b> · multilingual AI air-quality agent · Code for a Billion 2026</summary>
<br/>

**Tech:** Python, FastAPI, Groq (gpt-oss-120b) Tool Calling, Whisper, Supabase, Telegram Bot API

- Built a Telegram bot sending personalised daily and spike air-quality alerts; answers in English, Hindi and Marathi by text or voice.
- Built a 4-tool LLM agent (AQI, forecast, place lookup, profile) that never guesses numbers; rule-based fallback after 15 s or rate limits.
- Uses the nearest CPCB station within 10 km (reported in the last 4 h), else a labelled satellite estimate; 83 end-to-end checks.

[Try it](https://hawasaathi.vercel.app) · [Repository](https://github.com/prajapatipratik547-ui/hawasaathi)

</details>

<details>
<summary><b>Gupt</b> · private, browser-only PII sanitizer · PromptWars × NIAT Pune</summary>
<br/>

**Tech:** TypeScript, Vite, Web Workers, Vitest

- Redacts Aadhaar, PAN, cards, phones, emails, IPs and API keys fully in-browser, with Luhn/Verhoeff checks; no dependencies, CSP blocks network calls.
- Tested with 234 unit tests (~97% line coverage) and 41 end-to-end checks in headless Chrome.

[Live demo](https://prajapatipratik547-ui.github.io/gupt-pii-sanitizer/) · [Repository](https://github.com/prajapatipratik547-ui/gupt-pii-sanitizer)

</details>

## Engineering quality

<img src="assets/quality.svg" width="100%" alt="Automated tests per project: Gupt 234 unit and 41 end-to-end, Satark AI 208, ResearchLens AI 158, HawaSaathi 83 end-to-end checks, Robotics Hybrid RAG 24"/>

## Tech stack

<p align="center">
<img src="https://skillicons.dev/icons?i=python,ts,js,bash,pytorch,tensorflow,sklearn,opencv,react,nodejs,express,fastapi&perline=12" alt="Python, TypeScript, JavaScript, Bash, PyTorch, TensorFlow, scikit-learn, OpenCV, React, Node.js, Express, FastAPI"/>
<br/>
<img src="https://skillicons.dev/icons?i=postgres,mongodb,redis,supabase,docker,kubernetes,aws,vercel,githubactions,git,github,vscode&perline=12" alt="PostgreSQL, MongoDB, Redis, Supabase, Docker, Kubernetes, AWS, Vercel, GitHub Actions, Git, GitHub, VS Code"/>
</p>

| Area | Skills |
| :-- | :-- |
| **Languages** | Python, SQL, TypeScript, JavaScript, Bash |
| **Generative AI & LLMs** | LLMs, RAG, Hybrid Search (Dense + BM25), Reranking, Embeddings, Semantic Search, Prompt Engineering, AI Agents, Tool Calling, Structured Outputs, LLM Evaluation (ragas, LLM-as-Judge), Hallucination Mitigation, Prompt-Injection Defense |
| **Machine Learning & Data Science** | Machine Learning, Deep Learning, NLP, Computer Vision, Transformers, Data Preprocessing, Feature Engineering, Model Evaluation, Statistical Analysis, Retrieval Metrics (Hit@k, MRR) |
| **Frameworks & Libraries** | PyTorch, TensorFlow, Scikit-learn, XGBoost, Hugging Face Transformers, Sentence Transformers, FastEmbed, LangChain, LangGraph, OpenCV, NumPy, Pandas, Streamlit, React |
| **Databases & Vector Stores** | PostgreSQL, MongoDB, Supabase, Redis, Qdrant, FAISS |
| **MLOps, Backend & Deployment** | Docker, Docker Compose, Kubernetes, MLflow, Experiment Tracking, Model Serving, CI/CD, GitHub Actions, FastAPI, Node.js, Express, REST APIs, Pydantic, Zod, pytest, Vitest, End-to-End Testing |
| **Cloud & Tools** | AWS, Vercel, Render, Google Gemini API, Groq API, Telegram Bot API, Git, GitHub, Jupyter Notebook, VS Code |

## Education

**NIAT – NxtWave Institute of Advanced Technologies**<br/>
B.Tech, Computer Science & Engineering (AI/DS & ML) · CGPA **8.36/10** · 2025–2029

## Hackathons & Achievements

- **Participant:** Kharagpur Data Science Hackathon (KDSH) 2026, IIT Kharagpur · Build and Grow AI Hackathon 2.0, GDG Cloud Mumbai
- **PromptWars (GDG) and Code for a Billion 2026:** built and shipped Satark AI, Gupt and HawaSaathi
- **Prompt Wars × ADYPU:** shipped a working project in a 4-hour build; appreciation certificate, PromptWars Virtual Challenge 2

## Certifications

| Certification | Issuer | Date |
| :-- | :-- | :-- |
| Get Started with SQL Analytics and BI on Databricks | Databricks | Dec 2025 |
| Introduction to Generative AI Studio | Google | Dec 2025 |
| Introduction to Prompt Engineering with GitHub Copilot | Microsoft / GitHub | Dec 2025 |

## Contributions

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/prajapatipratik547-ui/prajapatipratik547-ui/output/github-contribution-grid-snake-dark.svg"/>
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/prajapatipratik547-ui/prajapatipratik547-ui/output/github-contribution-grid-snake.svg"/>
  <img src="https://raw.githubusercontent.com/prajapatipratik547-ui/prajapatipratik547-ui/output/github-contribution-grid-snake-dark.svg" width="100%" alt="Contribution graph being eaten by a snake"/>
</picture>

<div align="center">

**Open to AI/ML Engineer, Forward Deployed Engineer and Data Science internships.**<br/>
The quickest way to reach me is [email](mailto:prajapatipratik547@gmail.com) or [LinkedIn](https://www.linkedin.com/in/pratikprajapati-ai).

</div>
