from svg import box, store, arrow, text, svg


def hrms():
    b = []
    b.append('<rect class="d-l dash" x="356" y="8" width="410" height="374" rx="12"/>')
    b.append(text(368, 372, "AWS: ECS Fargate · ALB · RDS · SQS · S3 · Secrets Manager"))
    b.append(box(10, 150, 130, 58, "Employee / HR", "browser"))
    b.append(box(180, 150, 140, 58, "Next.js UI", "React"))
    b.append(box(370, 60, 170, 58, "LangGraph agent", "75 role-scoped tools", cls="d-box hl"))
    b.append(box(370, 240, 170, 58, "FastAPI services", "leave · payroll · notifications"))
    b.append(box(600, 20, 150, 58, "LLM providers", "OpenAI · Claude · Gemini"))
    b.append(box(600, 110, 150, 58, "Policy RAG", "page-cited answers"))
    b.append(store(600, 232, 150, 58, "PostgreSQL (RDS)", "chunks · app data"))
    b.append(box(600, 302, 150, 46, "SQS · S3", "async jobs · files"))
    b.append(store(790, 110, 120, 58, "Google Drive", "policy PDFs"))
    b.append(arrow([(140, 179), (180, 179)]))
    b.append(arrow([(320, 170), (345, 170), (345, 89), (370, 89)], "ask", (333, 130), anchor="end"))
    b.append(arrow([(320, 190), (345, 190), (345, 269), (370, 269)], "forms", (333, 232), anchor="end"))
    b.append(arrow([(455, 118), (455, 240)], "tool calls", (464, 170), anchor="start"))
    b.append(text(464, 186, "writes need user OK"))
    b.append(arrow([(540, 75), (570, 75), (570, 49), (600, 49)]))
    b.append(arrow([(540, 100), (570, 100), (570, 139), (600, 139)]))
    b.append(arrow([(675, 232), (675, 168)], "retrieve", (684, 205), anchor="start"))
    b.append(arrow([(540, 262), (600, 262)]))
    b.append(arrow([(540, 285), (570, 285), (570, 325), (600, 325)]))
    b.append(arrow([(850, 168), (850, 262), (750, 262)], "sync + chunk", (842, 222), anchor="end"))
    return svg(920, 390, "\n".join(b), "HR platform AI layer architecture")


def llm_gateway():
    b = []
    y, h, w = 130, 58, 120
    stages = [(10, "Client", "OpenAI SDK"), (170, "Auth", "tenant API keys"), (330, "Rate limiter", "req/min + tokens/min"),
              (490, "Cache", "exact → semantic"), (650, "Router", "retry · backoff")]
    for x, t, s in stages:
        b.append(box(x, y, w, h, t, s, cls="d-box hl" if t == "Cache" else "d-box"))
    for i in range(len(stages) - 1):
        x = stages[i][0] + w
        b.append(arrow([(x, y + 29), (x + 40, y + 29)]))
    b.append(text(630, y + 21, "miss", anchor="middle"))
    b.append(box(800, 60, 110, 58, "Provider A", "circuit breaker"))
    b.append(box(800, 200, 110, 58, "Provider B", "circuit breaker"))
    b.append(arrow([(770, 150), (785, 150), (785, 89), (800, 89)]))
    b.append(arrow([(770, 170), (785, 170), (785, 229), (800, 229)], "fallback", (855, 276), dash=True))
    b.append(arrow([(550, 130), (550, 42), (70, 42), (70, 130)], "cache hit (similarity ≥ 0.95): answer without calling a provider", (310, 34), acc=True))
    b.append(store(330, 250, 120, 50, "Redis", "Lua token buckets"))
    b.append(arrow([(390, 188), (390, 250)], dash=True))
    b.append(store(650, 250, 120, 50, "Prometheus", "cost · hits · breakers"))
    b.append(arrow([(710, 188), (710, 250)], dash=True))
    return svg(920, 310, "\n".join(b), "LLM Gateway request path")


def ragbench():
    b = []
    b.append(box(10, 20, 120, 50, "Documents"))
    b.append(box(170, 20, 130, 50, "Chunker", "sentence-aware"))
    b.append(store(170, 110, 130, 76, "Indexes", ("BM25 · from scratch", "Dense · bge-small")))
    b.append(box(10, 122, 120, 50, "Question"))
    b.append(box(340, 122, 120, 50, "RRF fusion", "k = 60", cls="d-box hl"))
    b.append(box(500, 122, 120, 50, "Generator", "numbered sources"))
    b.append(box(660, 122, 120, 50, "Citation check", "flags uncited claims"))
    b.append(box(810, 122, 100, 50, "Answer", "+ sources"))
    b.append(box(410, 210, 160, 46, "Cross-encoder rerank", "optional · off by default", dashed=True))
    b.append(arrow([(130, 45), (170, 45)]))
    b.append(arrow([(235, 70), (235, 110)]))
    b.append(arrow([(130, 147), (170, 147)]))
    b.append(arrow([(300, 147), (340, 147)], "top 100", (320, 139)))
    b.append(arrow([(460, 147), (500, 147)], "top k", (480, 140)))
    b.append(arrow([(620, 147), (660, 147)]))
    b.append(arrow([(780, 147), (810, 147)]))
    b.append(arrow([(390, 172), (390, 233), (410, 233)], dash=True))
    b.append(arrow([(570, 233), (590, 233), (590, 172)], dash=True))
    return svg(920, 265, "\n".join(b), "RAGBench retrieval pipeline")


def voiceforge():
    b = []
    y, h, w = 70, 58, 118
    st = [(10, "Caller", "browser mic"), (160, "EnergyVAD", "end of turn"), (310, "Speech-to-text", "per utterance"),
          (460, "LangGraph agent", "tool calls"), (610, "Sentence buffer", "streams sentences"), (760, "Text-to-speech", "per sentence")]
    for x, t, s in st:
        b.append(box(x, y, w, h, t, s, cls="d-box hl" if t == "Sentence buffer" else "d-box"))
    for i in range(len(st) - 1):
        x = st[i][0] + w
        b.append(arrow([(x, y + 29), (x + 32, y + 29)]))
    b.append(arrow([(819, 128), (819, 180), (69, 180), (69, 128)], "audio plays while the next sentence is generated", (444, 198), acc=True))
    b.append(arrow([(219, 70), (219, 36), (669, 36), (669, 70)], "barge-in: caller speaks → cancel LLM + TTS, rewrite memory to what was heard", (444, 28), dash=True))
    return svg(890, 210, "\n".join(b), "VoiceForge streaming pipeline")


def voiceforge_bars():
    rows = [("Sequential (full reply → full TTS)", 1615, 2364, False), ("VoiceForge (sentence-streamed)", 1186, 1593, True)]
    scale = 360 / 2400
    b = []
    for i, (name, p50, p95, win) in enumerate(rows):
        y = 18 + i * 62
        b.append(f'<text class="d-t" x="0" y="{y}">{name}</text>')
        b.append(f'<rect class="{"d-box hl" if win else "d-box"}" x="0" y="{y + 10}" width="{p50 * scale:.0f}" height="20" rx="4"/>')
        b.append(f'<text class="d-s" x="{p50 * scale + 8:.0f}" y="{y + 25}">p50 {p50:,} ms · p95 {p95:,} ms</text>')
    return svg(640, 140, "\n".join(b), "Time to first audio: sequential vs sentence-streamed")


def quantforge():
    b = []
    y, h = 70, 62
    st = [(10, 130, "GitHub Actions", "weekdays after US close"), (170, 120, "Prices", "12 ETFs since 2007"),
          (320, 120, "Covariance", "Ledoit-Wolf"), (470, 120, "6 allocators", "HRP · ERC · MVO …"),
          (620, 120, "Backtest + risk", "walk-forward · CVaR"), (770, 140, "Static dashboard", "GitHub Pages")]
    for x, w, t, s in st:
        b.append(box(x, y, w, h, t, s, cls="d-box hl" if t == "6 allocators" else "d-box"))
    for i in range(len(st) - 1):
        x = st[i][0] + st[i][1]
        b.append(arrow([(x, y + 31), (st[i + 1][0], y + 31)]))
    b.append(store(170, 180, 120, 50, "prices.csv", "committed snapshot"))
    b.append(arrow([(230, 180), (230, 132)], "fallback", (238, 160), dash=True, anchor="start"))
    b.append(box(770, 180, 140, 50, "Portfolio builder", "in-browser Monte Carlo"))
    b.append(arrow([(840, 132), (840, 180)]))
    b.append(text(395, 40, "dashboard.json (~220 KB) rebuilt every weekday; no server, no paid infra", anchor="middle"))
    return svg(920, 240, "\n".join(b), "QuantForge nightly build pipeline")
