"""All case-study and project content. Numbers come from each repo's README / benchmark files and the resume."""


def table(head, rows, win=None, num_from=1):
    th = "".join(f'<th{" class=num" if i >= num_from else ""}>{h}</th>' for i, h in enumerate(head))
    trs = []
    for r in rows:
        cls = ' class="win"' if win is not None and r[0] == win else ""
        tds = "".join(f'<td{" class=num" if i >= num_from else ""}>{c}</td>' for i, c in enumerate(r))
        trs.append(f"<tr{cls}>{tds}</tr>")
    return f'<div class="table-wrap"><table><thead><tr>{th}</tr></thead><tbody>{"".join(trs)}</tbody></table></div>'


HRMS_BODY = """
<h2>The problem</h2>
<p>HR platforms are mostly forms. Applying for leave, checking a payslip or finding the right clause in a 40-page policy PDF all take more clicks and reading than the question deserves. This one is an AI-native HRMS, and the goal was to make the assistant genuinely useful <strong>without letting it do anything the user isn't allowed to do</strong>.</p>

<h2>My part</h2>
<p>This was shared work in a small team. I worked on:</p>
<ul>
<li><strong>HR and manager actions in chat</strong>, including the approval cards managers use to decide requests.</li>
<li><strong>Answer accuracy</strong>: fixing wrong or unclear replies found in testing, including payslip and policy questions.</li>
<li><strong>Security and load testing</strong> of the platform, and fixing what the tests found.</li>
</ul>

<h2>What the team built</h2>
<h3>An agent that acts with the user's permissions, not more</h3>
<ul>
<li>A <strong>LangGraph agent with 75 role-scoped tools</strong> that call the same FastAPI services as the UI. Tools are filtered by the signed-in user's role before the model sees them, so an employee's assistant can't reach what only HR can.</li>
<li>It runs across <strong>OpenAI, Claude and Gemini</strong>, so the provider can change without rewriting tools.</li>
<li><strong>Human-in-the-loop on every write.</strong> The agent proposes an action, such as a leave request, and the user confirms it. Reads are instant; changes are never silent.</li>
<li>Conversation memory is <strong>PII-filtered</strong> before it is stored.</li>
</ul>
<h3>Policy answers with page citations</h3>
<ul>
<li>Company policies live in Google Drive. A sync job brings them into <strong>PostgreSQL</strong>, chunked by page and section with <strong>pdfplumber</strong>, keeping tables intact so leave and allowance tables stay readable.</li>
<li>Retrieval boosts annexures, where the specific numbers usually are. Answers are grounded in the retrieved passages and <strong>cite the page</strong>, so an employee can check the source instead of trusting the model.</li>
</ul>
<h3>The platform around it</h3>
<ul>
<li>FastAPI services for leave, payroll and notifications with <strong>650+ tests</strong>, a React/Next.js UI and S3 file storage.</li>
<li>Deployed to production on <strong>AWS</strong>: ECS Fargate behind an ALB, RDS PostgreSQL, SQS for background work and Secrets Manager.</li>
</ul>

<h2>Decisions worth calling out</h2>
<ul>
<li><strong>Permission checks live in the tools, not the prompt.</strong> A prompt can be talked around; a tool that isn't offered can't be called.</li>
<li><strong>Confirmation is a product feature.</strong> Asking before writes costs one click and removes the biggest risk of letting an LLM act on HR data.</li>
<li><strong>Citations over confidence.</strong> Policy questions have right answers. Showing the page lets people verify, which is what builds trust in the assistant.</li>
</ul>
"""

LLM_GATEWAY_BODY = """
<h2>The problem</h2>
<p>Teams calling LLMs in production hit the same three issues: they pay for the same answer many times, one provider's outage takes their product down, and one noisy tenant can burn the whole token budget. A gateway in front of the providers fixes all three without changing client code: point any OpenAI SDK at it by changing <code>base_url</code>.</p>

<h2>Precision matters more than hit rate</h2>
<p>A semantic cache that answers "capital of <strong>Germany</strong>" with the cached answer for <strong>France</strong> is worse than no cache. So the benchmark replays 1,500 Zipf-distributed requests over 70 questions, many of them deliberate near-misses, and counts <strong>wrong answers served</strong>, not just hits.</p>
""" + table(
    ["Similarity threshold", "Hit rate", "Wrong answers served", "Upstream calls", "p50 latency"],
    [["no cache", "0%", "0", "1,500", "655 ms"], ["0.80", "93.4%", "259", "99", "63 ms"], ["0.90", "87.3%", "80", "190", "66 ms"],
     ["0.95", "82.2%", "0", "267", "67 ms"], ["1.00", "79.9%", "0", "301", "69 ms"]], win="0.95") + """
<p class="source">Source: <a href="https://github.com/Valgha/llm-gateway/blob/main/bench/RESULTS.md">bench/RESULTS.md</a>. Rerun with <code>uv run python bench/run_benchmark.py</code>.</p>
<div class="callout"><p>Lower thresholds look better on hit rate but quietly serve wrong answers: 259 of them at 0.80. <strong>0.95 is the highest hit rate with zero wrong answers</strong>, so it's the default.</p></div>

<h2>Design decisions</h2>
<ul>
<li><strong>Only deterministic requests are cached.</strong> High temperature, <code>n &gt; 1</code> and tool calls bypass the cache, because callers asking for sampling expect different answers.</li>
<li><strong>Namespaces, not filters.</strong> The system prompt and sampling parameters are hashed into the cache namespace, so a lookup physically cannot return an answer generated under a different system prompt.</li>
<li><strong>Rate limits on requests and tokens, atomically.</strong> A Redis Lua script checks and debits both buckets at once; a rejected request consumes neither. Real usage is reconciled afterwards, so a tenant can't game it with a small <code>max_tokens</code>.</li>
<li><strong>Brute-force vector search, on purpose.</strong> One matrix multiply over up to 100k vectors takes milliseconds and is exact. An ANN index is the next step past that scale, not before.</li>
<li><strong>Streaming fallback stops at the first token.</strong> Once bytes reach the client the provider can't change, so mid-stream failures are reported in-band.</li>
<li><strong>Non-retryable errors don't trip breakers.</strong> A 401 moves to the next provider immediately; only 429, 5xx and network errors count towards opening a circuit.</li>
<li><strong>Missing secrets fail fast.</strong> An unset <code>${VAR}</code> in config never silently becomes the literal string, which would be a guessable API key.</li>
</ul>

<h2>Quality</h2>
<p>35 tests (cache, rate limiter on memory and Redis/Lua, breaker, router, API, streaming), ruff and <code>mypy --strict</code>. CI also runs a benchmark smoke test, a Docker build and a container smoke test.</p>

<h2>What's next</h2>
<ul>
<li>A Redis-backed shared cache (RediSearch vector index) for multi-replica deployments.</li>
<li>Per-tenant USD budgets on top of token limits.</li>
<li>OpenTelemetry traces across gateway and provider spans.</li>
</ul>
"""

RAGBENCH_BODY = """
<h2>The problem</h2>
<p>Dense retrieval misses exact identifiers (product codes, error numbers, rare names), and keyword search misses paraphrases. Most RAG demos pick one and tune by eye on a few examples. I wanted a pipeline where <strong>every retrieval choice is measured</strong> on hundreds of human-judged queries before it ships.</p>

<h2>Results on BEIR SciFact</h2>
<p>5,183 documents and 300 queries with human relevance judgements, CPU only.</p>
""" + table(
    ["Method", "nDCG@10", "Recall@100", "MRR@10", "p50 latency"],
    [["BM25 (from scratch)", "0.683", "0.922", "0.648", "0.7 ms"], ["Dense (bge-small, ONNX)", "0.720", "0.953", "0.685", "19 ms"],
     ["Hybrid (BM25 + dense, RRF)", "0.733", "0.965", "0.702", "21 ms"], ["BM25 + cross-encoder rerank", "0.689", "0.922", "0.659", "4.7 s"],
     ["Hybrid + cross-encoder rerank", "0.699", "0.965", "0.666", "3.9 s"]], win="Hybrid (BM25 + dense, RRF)") + """
<p class="source">Source: <a href="https://github.com/Valgha/ragbench/blob/main/results/scifact.md">results/scifact.md</a>. Reproduce with <code>uv run python -m ragbench.eval.run --dataset scifact</code>.</p>
<div class="callout"><p><strong>The finding that mattered:</strong> the off-the-shelf cross-encoder reranker <em>lowered</em> hybrid quality from 0.733 to 0.699, at about 200× the latency. It was trained on web search queries; SciFact queries are scientific claims. Without an evaluation harness that would have shipped as an "improvement". The API defaults to hybrid without reranking.</p></div>

<h2>Design decisions</h2>
<ul>
<li><strong>BM25 written from scratch</strong> (numpy inverted index, Snowball stemming, k1=0.9, b=0.4). It scores 0.683 where the BEIR paper reports 0.665 for Elasticsearch BM25, so the harness reproduces the published baseline.</li>
<li><strong>Reciprocal Rank Fusion (k=60).</strong> It merges rankings, not scores, so BM25 scores and cosine similarities combine without normalisation or weight tuning: +0.050 over BM25 and +0.013 over dense, for about 1 ms more than dense alone.</li>
<li><strong>Chunk on sentence boundaries.</strong> Chunks are what get cited, so they must be quotable; a one-sentence overlap keeps answers that span a boundary retrievable.</li>
<li><strong>Citations are verified, not trusted.</strong> Each answer reports citations to sources that weren't shown and sentences with no citation. Questions the corpus can't answer get an explicit refusal instead of a guess.</li>
<li><strong>No PyTorch in the image.</strong> Embeddings run through ONNX (fastembed), which keeps the container small.</li>
</ul>

<h2>CI as a quality gate</h2>
<p>Every push re-evaluates BM25 on SciFact and fails if nDCG@10 drops below 0.67. A weekly workflow re-embeds the corpus and fails if hybrid fusion stops beating both single retrievers.</p>
"""

VOICEFORGE_BODY = """
<h2>The problem</h2>
<p>In a phone conversation, the number that decides whether an agent feels human is <strong>time from the end of the caller's speech to the first audio back</strong>. A naive pipeline waits for the full LLM reply and then synthesises all of it. I've shipped voice agents in production (80%+ containment at work), and latency and interruptions are where they usually feel robotic.</p>

<h2>Result</h2>
<figure class="diagram">{{BARS}}<figcaption>Provider latencies are simulated (STT 250 ms, LLM first token 400 ms at 60 tokens/s, TTS first byte 200 ms) to isolate the architecture. Source: <a href="https://github.com/Valgha/voiceforge/blob/main/bench/RESULTS.md">bench/RESULTS.md</a>.</figcaption></figure>
<p>The gap grows with reply length: the sequential pipeline's wait grows with every sentence, while the streamed one only waits for the first.</p>

<h2>Barge-in done properly</h2>
<p>Stopping audio when the caller talks over the agent is the easy half. The agent's <strong>memory</strong> must also reflect what the caller actually heard. If the agent was cut off after its first sentence, the conversation state is rewritten to that sentence plus <code>[interrupted by caller]</code>. Otherwise the model later refers to things the caller never heard ("as I mentioned, we're open evenings…"). The test suite checks that unplayed sentences are dropped from memory.</p>

<h2>Design decisions</h2>
<ul>
<li><strong>Voice activity detection tuned for calls:</strong> an adaptive noise floor, 60 ms onset debounce, 500 ms end-of-turn hangover and 200 ms pre-roll so the first syllable isn't clipped.</li>
<li><strong>A sentence buffer that understands speech:</strong> it releases speakable sentences from the token stream, holds back abbreviations like "Dr.", and splits run-on clauses at commas.</li>
<li><strong>Producer and consumer tasks in an asyncio TaskGroup</strong> (LLM to sentences, sentences to TTS to socket), so cancellation on barge-in is clean.</li>
<li><strong>Per-turn telemetry:</strong> STT time, first token, first audio, total and tools used are shown live in the browser and logged per call.</li>
<li><strong>Tests without API keys:</strong> a scripted chat model streams tokens and emits tool calls like a real one, so CI covers VAD, streaming, tool calls, barge-in and the WebSocket end to end.</li>
</ul>
"""

QUANTFORGE_BODY = """
<h2>The problem</h2>
<p>Portfolio-optimisation demos usually show a single in-sample efficient frontier, which flatters every method. I wanted an honest comparison: the same 12 ETFs (equities, rates, credit, real estate, gold and commodities) since 2007, six allocation methods, <strong>walk-forward with no look-ahead</strong>, monthly rebalancing, drifting weights and transaction costs.</p>

<h2>Results</h2>
<p>Backtest June 2008 to December 2026, net of 5 bps costs. The live dashboard updates these every weekday.</p>
""" + table(
    ["Strategy", "CAGR", "Volatility", "Sharpe", "Max drawdown", "Turnover/yr"],
    [["60/40 benchmark (SPY/IEF)", "8.3%", "11.1%", "0.77", "−30.7%", "17%"], ["Risk parity (ERC)", "5.3%", "7.7%", "0.71", "−20.3%", "31%"],
     ["Max Sharpe (MVO, 35% cap)", "6.6%", "9.6%", "0.71", "−20.0%", "234%"], ["Inverse volatility", "5.8%", "9.3%", "0.66", "−26.9%", "26%"],
     ["Minimum variance", "3.7%", "6.0%", "0.64", "−16.8%", "49%"], ["Hierarchical risk parity", "4.0%", "6.8%", "0.60", "−19.1%", "81%"],
     ["Equal weight", "6.8%", "12.4%", "0.59", "−36.7%", "22%"]]) + """
<ul>
<li><strong>The plain 60/40 had the best Sharpe ratio.</strong> US equities and Treasuries were the best two assets of the period, and no optimiser could have known that in advance. I report it rather than tune the methods to beat it.</li>
<li><strong>Risk-based methods buy drawdown protection.</strong> Minimum variance, HRP, ERC and Max Sharpe cut the worst drawdown from about −31% to between −17% and −20%.</li>
<li><strong>Mean-variance is fragile.</strong> Max Sharpe ties risk parity on Sharpe but trades 7.5× as much and has the worst simulated tail, because return estimates are noisy and the optimiser concentrates in them.</li>
</ul>

<h2>Tests that check the maths, not just the code</h2>
<ul>
<li><strong>No look-ahead:</strong> corrupt every return after day <em>t</em> and assert every rebalance decision up to <em>t</em> is unchanged.</li>
<li><strong>Optimiser optimality:</strong> minimum variance must beat 500 random long-only portfolios on variance, and max-Sharpe must beat them on Sharpe.</li>
<li><strong>Risk parity exactness:</strong> risk contributions must be equal to 1e-6.</li>
<li><strong>HRP robustness:</strong> 50/50 across two uncorrelated clusters, and it must survive a singular covariance matrix.</li>
<li><strong>Ledoit-Wolf:</strong> the vectorised implementation must match the paper's per-observation loop.</li>
</ul>

<h2>The dashboard</h2>
<p>Besides the results, the dashboard has a portfolio builder: set weights and it computes expected return, volatility, the risk-contribution split and a 4,000-path one-year Monte Carlo VaR/CVaR in the browser from real daily returns, then plots the portfolio against the efficient frontier.</p>
"""

CASES = [
    {
        "slug": "hrms-ai", "name": "AI layer for an HR platform", "short": "HR platform AI layer", "kind": "Client work",
        "badge": ("prod", "In production"),
        "one": "Co-built the AI assistant of an AI-native HRMS, so employees ask questions and take actions in plain language instead of clicking through forms and reading policy PDFs.",
        "metric": ("75 tools", "role-scoped, across OpenAI, Claude and Gemini, with the user's OK on every write"),
        "tags": ["LangGraph", "RAG", "FastAPI", "PostgreSQL", "Next.js", "AWS"],
        "meta": [("Role", "Forward Deployed AI Engineer, in a small team"), ("Context", "Client of Bespoke Technology"), ("Stack", "LangGraph · FastAPI · Next.js · AWS"), ("Status", "In production")],
        "links": [],
        "note": "Proprietary client codebase, so there's no public repo or demo. Happy to walk through the architecture in an interview.",
        "diagram": "hrms",
        "caption": "Simplified architecture. The agent reaches the same FastAPI services the UI uses, through tools scoped to the signed-in user's role.",
        "body": HRMS_BODY,
    },
    {
        "slug": "llm-gateway", "name": "LLM Gateway", "short": "LLM Gateway", "kind": "Open source", "badge": ("live", "Live demo"),
        "one": "An OpenAI-compatible gateway that makes LLM calls cheaper and more reliable: a two-tier semantic cache benchmarked for precision, multi-provider fallback with circuit breakers, and per-tenant limits on requests and tokens.",
        "metric": ("82% cached, 0 wrong", "on a 1,500-request workload; p50 latency 655 → 67 ms"),
        "tags": ["Python", "FastAPI", "Redis", "Prometheus", "Grafana"],
        "meta": [("Role", "Sole author"), ("Stack", "Python · FastAPI · Redis · Prometheus"), ("Quality", "35 tests · mypy strict · CI"), ("Status", "Live demo · MIT")],
        "links": [("Code", "https://github.com/Valgha/llm-gateway"), ("Live demo", "https://valgha.github.io/llm-gateway/")],
        "note": "The demo runs the gateway's logic in your browser with simulated providers, so it opens instantly and needs no API key. Tests check it against the Python service.",
        "diagram": "llm_gateway",
        "caption": "Request path. Redis holds the token buckets so limits are atomic across replicas; every stage exports Prometheus metrics.",
        "body": LLM_GATEWAY_BODY,
    },
    {
        "slug": "ragbench", "name": "RAGBench", "short": "RAGBench", "kind": "Open source", "badge": ("live", "Live demo"),
        "one": "Hybrid retrieval (BM25 + dense + reciprocal rank fusion) with machine-checked citations, evaluated on a public benchmark with human relevance labels. CI fails if a change makes retrieval worse.",
        "metric": ("0.733 nDCG@10", "on BEIR SciFact, beating BM25 (0.683) and dense (0.720) alone"),
        "tags": ["Python", "BM25", "ONNX", "BEIR", "FastAPI"],
        "meta": [("Role", "Sole author"), ("Stack", "Python · numpy · ONNX · FastAPI"), ("Evaluation", "BEIR SciFact · 300 judged queries"), ("Status", "Live demo · MIT")],
        "links": [("Code", "https://github.com/Valgha/ragbench"), ("Live demo", "https://valgha.github.io/ragbench/")],
        "note": "The demo runs in your browser. Ask about retrieval, or add your own text. Keyword search is instant; the hybrid mode downloads a 34 MB model once.",
        "diagram": "ragbench",
        "caption": "Pipeline. The reranker is supported but off by default, because the benchmark showed it lowers quality on this data.",
        "body": RAGBENCH_BODY,
    },
    {
        "slug": "voiceforge", "name": "VoiceForge", "short": "VoiceForge", "kind": "Open source", "badge": None,
        "one": "A real-time voice agent over WebSockets: streaming voice detection, speech-to-text, a LangGraph tool-calling agent and sentence-streamed text-to-speech, with barge-in that also corrects the agent's memory.",
        "metric": ("25% faster", "to first audio than a sequential pipeline; barge-in stops playback in 3.5 ms (p50)"),
        "tags": ["LangGraph", "WebSockets", "FastAPI", "STT / TTS", "asyncio"],
        "meta": [("Role", "Sole author"), ("Stack", "Python · LangGraph · FastAPI WebSockets"), ("Quality", "mypy strict · end-to-end tests · CI"), ("Status", "Open source · MIT")],
        "links": [("Code", "https://github.com/Valgha/voiceforge")],
        "note": "Runs locally with an OpenAI key. The demo agent is a dental-clinic receptionist that checks availability, books and cancels appointments, and hands emergencies to a human.",
        "diagram": "voiceforge",
        "caption": "The stages overlap: each finished sentence goes to TTS while the agent is still generating the next one.",
        "body": VOICEFORGE_BODY,
    },
    {
        "slug": "quantforge", "name": "QuantForge", "short": "QuantForge", "kind": "Open source", "badge": ("live", "Live dashboard"),
        "one": "A multi-asset portfolio optimisation and risk engine: Ledoit-Wolf covariance, six allocation methods, walk-forward backtests with costs, Monte Carlo CVaR and crisis stress tests. The live dashboard rebuilds itself after every US market close.",
        "metric": ("18 years", "of walk-forward backtests across 12 ETFs, rebuilt every weekday at zero hosting cost"),
        "tags": ["Python", "numpy", "SciPy", "GitHub Actions", "SVG charts"],
        "meta": [("Role", "Sole author"), ("Stack", "Python · numpy · SciPy · static site"), ("Quality", "26 tests · mypy strict · CI"), ("Status", "Live dashboard · MIT")],
        "links": [("Code", "https://github.com/Valgha/quantforge"), ("Live dashboard", "https://valgha.github.io/quantforge/")],
        "note": "Historical simulation only, not investment advice.",
        "diagram": "quantforge",
        "caption": "No server: a scheduled GitHub Actions job rebuilds the data and redeploys a static site. If the price download fails, it falls back to the committed snapshot, so the site never breaks.",
        "body": QUANTFORGE_BODY,
    },
]

OTHER = [
    ("Bhagavad Gita Assistant", "A chat assistant for the Bhagavad Gita that uses no AI: a hand-curated index maps everyday situations (“I'm lost”, “I can't focus”) to the actual verses, shown in Sanskrit with English translation and a Hindi voice recitation. All 700 verses, keyword and phrase matching with a TF-IDF fallback, static and offline.",
     [("Live", "https://valgha.github.io/bhagavad-gita-assistant/"), ("Code", "https://github.com/Valgha/bhagavad-gita-assistant")]),
    ("Dijkstra Playground", "Interactive shortest-path visualiser and JSON API. Zero-dependency Node server with CSP, rate limiting, gzip/ETag and 24 tests, including a randomised check against Floyd–Warshall.",
     [("Live", "https://valgha.github.io/dijkstra-pathfinder/"), ("Code", "https://github.com/Valgha/dijkstra-pathfinder")]),
    ("MCPxconnect", "Event-driven trading engine for Angel One SmartAPI where backtest, paper and live trading share one code path, with risk limits, a kill switch, tick record/replay and a two-lock guard on real orders.",
     [("Code", "https://github.com/Valgha/MCPxconnect")]),
    ("Financial Document Intelligence", "RAG Q&A over scanned financial PDFs: OCR and BERT NER extraction of entities, with chunks embedded in a FAISS index.",
     [("Code", "https://github.com/Valgha/Financial-Document-Reader")]),
    ("Image captioning for accessibility", "CNN-LSTM encoder-decoder that generates natural-language captions from images, built for visually impaired users.",
     [("Code", "https://github.com/Valgha/Image-Caption-Generation-for-specially-abled-people")]),
]
