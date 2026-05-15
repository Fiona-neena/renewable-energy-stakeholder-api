from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse

from backend.app.api.router import api_router
from backend.app.core.config import get_settings
from backend.app.db.session import init_db

settings = get_settings()


def create_application(run_startup_db_init: bool = True) -> FastAPI:
    @asynccontextmanager
    async def lifespan(app: FastAPI):
        if run_startup_db_init:
            init_db()
        yield

    app = FastAPI(
        title=settings.app_name,
        version="1.0.0",
        description=(
            "A FastAPI backend for managing renewable energy stakeholders, "
            "companies, authentication, and survey follow-up workflows."
        ),
        lifespan=lifespan,
        docs_url="/docs",
        redoc_url="/redoc",
        openapi_url="/openapi.json",
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.get("/", response_class=HTMLResponse, include_in_schema=False)
    def root():
        return """
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8" />
            <meta name="viewport" content="width=device-width, initial-scale=1.0" />
            <title>Renewable Energy Stakeholder API | Fiona Neena Frimpong</title>

            <style>
                :root {
                    --green: #0f7a4f;
                    --green-dark: #064e3b;
                    --lime: #a3e635;
                    --yellow: #facc15;
                    --blue: #0284c7;
                    --purple: #7c3aed;
                    --ink: #0f172a;
                    --muted: #64748b;
                    --page: #f8fafc;
                    --card: rgba(255, 255, 255, 0.84);
                    --panel: rgba(255, 255, 255, 0.68);
                    --border: rgba(15, 122, 79, 0.14);
                    --shadow: 0 24px 70px rgba(15, 23, 42, 0.12);
                }

                body.dark {
                    --ink: #f8fafc;
                    --muted: #cbd5e1;
                    --page: #020617;
                    --card: rgba(15, 23, 42, 0.84);
                    --panel: rgba(30, 41, 59, 0.72);
                    --border: rgba(148, 163, 184, 0.25);
                    --shadow: 0 24px 70px rgba(0, 0, 0, 0.35);
                }

                * {
                    box-sizing: border-box;
                }

                body {
                    margin: 0;
                    font-family: Inter, Segoe UI, Arial, sans-serif;
                    min-height: 100vh;
                    color: var(--ink);
                    background:
                        radial-gradient(circle at 8% 12%, rgba(163, 230, 53, 0.34), transparent 28%),
                        radial-gradient(circle at 88% 18%, rgba(2, 132, 199, 0.25), transparent 26%),
                        radial-gradient(circle at 72% 88%, rgba(250, 204, 21, 0.20), transparent 30%),
                        linear-gradient(135deg, #ecfdf5 0%, #f8fafc 48%, #e0f2fe 100%);
                    overflow-x: hidden;
                }

                body.dark {
                    background:
                        radial-gradient(circle at 8% 12%, rgba(34, 197, 94, 0.20), transparent 28%),
                        radial-gradient(circle at 88% 18%, rgba(14, 165, 233, 0.18), transparent 26%),
                        radial-gradient(circle at 72% 88%, rgba(124, 58, 237, 0.16), transparent 30%),
                        linear-gradient(135deg, #020617 0%, #0f172a 52%, #052e26 100%);
                }

                .orb {
                    position: fixed;
                    border-radius: 999px;
                    filter: blur(12px);
                    opacity: 0.45;
                    pointer-events: none;
                }

                .orb.one {
                    width: 270px;
                    height: 270px;
                    background: #86efac;
                    top: -90px;
                    left: -90px;
                }

                .orb.two {
                    width: 350px;
                    height: 350px;
                    background: #7dd3fc;
                    bottom: -150px;
                    right: -130px;
                }

                .shell {
                    width: min(1180px, 92vw);
                    margin: 0 auto;
                    padding: 34px 0 54px;
                    position: relative;
                    z-index: 2;
                }

                .nav {
                    display: flex;
                    justify-content: space-between;
                    align-items: center;
                    gap: 18px;
                    margin-bottom: 36px;
                }

                .brand {
                    display: flex;
                    align-items: center;
                    gap: 12px;
                    font-weight: 900;
                    color: var(--green-dark);
                    letter-spacing: -0.02em;
                }

                body.dark .brand {
                    color: #bbf7d0;
                }

                .logo {
                    width: 48px;
                    height: 48px;
                    border-radius: 17px;
                    background: linear-gradient(135deg, var(--green), var(--lime));
                    display: grid;
                    place-items: center;
                    color: white;
                    font-weight: 950;
                    box-shadow: 0 12px 30px rgba(15, 122, 79, 0.28);
                }

                .nav-actions {
                    display: flex;
                    gap: 10px;
                    flex-wrap: wrap;
                    align-items: center;
                    justify-content: flex-end;
                }

                .pill,
                .theme-controls {
                    padding: 10px 14px;
                    border-radius: 999px;
                    background: rgba(255, 255, 255, 0.72);
                    border: 1px solid var(--border);
                    color: var(--green-dark);
                    font-weight: 900;
                    box-shadow: 0 10px 28px rgba(15, 23, 42, 0.08);
                }

                body.dark .pill,
                body.dark .theme-controls {
                    background: rgba(15, 23, 42, 0.76);
                    color: #f8fafc;
                    border-color: rgba(148, 163, 184, 0.3);
                }

                .owner-pill {
                    display: inline-flex;
                    align-items: center;
                    gap: 9px;
                }

                .owner-avatar {
                    width: 28px;
                    height: 28px;
                    border-radius: 50%;
                    background: linear-gradient(135deg, #0f7a4f, #0284c7);
                    color: white;
                    display: grid;
                    place-items: center;
                    font-size: 12px;
                    font-weight: 950;
                }

                .theme-controls {
                    display: flex;
                    gap: 6px;
                    padding: 6px;
                }

                .theme-controls button {
                    border: 0;
                    cursor: pointer;
                    padding: 8px 11px;
                    border-radius: 999px;
                    font-weight: 850;
                    background: transparent;
                    color: inherit;
                }

                .theme-controls button:hover,
                .theme-controls button.active {
                    background: rgba(15, 122, 79, 0.14);
                }

                body.dark .theme-controls button:hover,
                body.dark .theme-controls button.active {
                    background: rgba(148, 163, 184, 0.18);
                }

                .hero {
                    display: grid;
                    grid-template-columns: 1.12fr 0.88fr;
                    gap: 28px;
                    align-items: stretch;
                }

                .hero-card,
                .side-card,
                .metric,
                .feature,
                .signature {
                    background: var(--card);
                    backdrop-filter: blur(18px);
                    border: 1px solid var(--border);
                    box-shadow: var(--shadow);
                }

                .hero-card {
                    border-radius: 36px;
                    padding: 50px;
                    position: relative;
                    overflow: hidden;
                }

                .hero-card::after {
                    content: "";
                    position: absolute;
                    width: 270px;
                    height: 270px;
                    border-radius: 50%;
                    background: linear-gradient(135deg, rgba(15, 122, 79, 0.16), rgba(250, 204, 21, 0.16));
                    right: -90px;
                    top: -90px;
                }

                .hero-inner {
                    position: relative;
                    z-index: 2;
                }

                .eyebrow {
                    display: inline-flex;
                    gap: 8px;
                    align-items: center;
                    padding: 9px 13px;
                    border-radius: 999px;
                    background: #dcfce7;
                    color: #166534;
                    font-size: 13px;
                    font-weight: 950;
                    margin-bottom: 22px;
                    text-transform: uppercase;
                    letter-spacing: 0.08em;
                }

                body.dark .eyebrow {
                    background: rgba(22, 101, 52, 0.34);
                    color: #bbf7d0;
                }

                h1 {
                    margin: 0;
                    font-size: clamp(38px, 6vw, 72px);
                    line-height: 0.94;
                    letter-spacing: -0.06em;
                    color: #052e26;
                    max-width: 780px;
                }

                body.dark h1 {
                    color: #f8fafc;
                }

                .gradient-text {
                    background: linear-gradient(90deg, var(--green), var(--blue));
                    -webkit-background-clip: text;
                    background-clip: text;
                    color: transparent;
                }

                body.dark .gradient-text {
                    background: linear-gradient(90deg, #86efac, #38bdf8);
                    -webkit-background-clip: text;
                    background-clip: text;
                    color: transparent;
                }

                .lead {
                    margin-top: 24px;
                    font-size: 18px;
                    line-height: 1.8;
                    color: var(--muted);
                    max-width: 760px;
                }

                .actions {
                    display: flex;
                    flex-wrap: wrap;
                    gap: 14px;
                    margin-top: 32px;
                }

                a {
                    text-decoration: none;
                }

                .btn {
                    display: inline-flex;
                    align-items: center;
                    justify-content: center;
                    gap: 8px;
                    padding: 15px 20px;
                    border-radius: 16px;
                    font-weight: 950;
                    transition: transform 0.2s ease, box-shadow 0.2s ease;
                }

                .btn:hover {
                    transform: translateY(-2px);
                }

                .btn.primary {
                    color: white;
                    background: linear-gradient(135deg, var(--green), #16a34a);
                    box-shadow: 0 16px 30px rgba(22, 163, 74, 0.28);
                }

                .btn.secondary {
                    color: var(--green-dark);
                    background: rgba(255, 255, 255, 0.74);
                    border: 1px solid var(--border);
                }

                body.dark .btn.secondary {
                    color: #f8fafc;
                    background: rgba(15, 23, 42, 0.64);
                }

                .side {
                    display: grid;
                    gap: 18px;
                }

                .side-card {
                    border-radius: 30px;
                    padding: 28px;
                }

                .side-card h2 {
                    margin: 0 0 16px;
                    font-size: 24px;
                    letter-spacing: -0.03em;
                    color: var(--green-dark);
                }

                body.dark .side-card h2 {
                    color: #bbf7d0;
                }

                .flow {
                    display: grid;
                    gap: 12px;
                }

                .flow-item {
                    display: flex;
                    align-items: flex-start;
                    gap: 12px;
                    padding: 14px;
                    border-radius: 18px;
                    background: var(--panel);
                    border: 1px solid var(--border);
                }

                .flow-icon {
                    width: 36px;
                    height: 36px;
                    border-radius: 13px;
                    background: linear-gradient(135deg, #dcfce7, #e0f2fe);
                    display: grid;
                    place-items: center;
                    flex: 0 0 auto;
                }

                .flow-item strong {
                    display: block;
                    color: var(--ink);
                    margin-bottom: 3px;
                }

                .flow-item span {
                    color: var(--muted);
                    font-size: 14px;
                    line-height: 1.5;
                }

                .signature {
                    border-radius: 30px;
                    padding: 26px;
                    display: flex;
                    gap: 16px;
                    align-items: center;
                }

                .signature-mark {
                    width: 58px;
                    height: 58px;
                    border-radius: 20px;
                    background: linear-gradient(135deg, #0f7a4f, #0284c7, #7c3aed);
                    color: white;
                    display: grid;
                    place-items: center;
                    font-weight: 950;
                    font-size: 18px;
                    box-shadow: 0 14px 28px rgba(2, 132, 199, 0.22);
                }

                .signature small {
                    display: block;
                    color: var(--muted);
                    font-weight: 750;
                    margin-top: 3px;
                }

                .metrics {
                    display: grid;
                    grid-template-columns: repeat(3, 1fr);
                    gap: 18px;
                    margin-top: 28px;
                }

                .metric {
                    border-radius: 26px;
                    padding: 22px;
                }

                .metric .num {
                    font-size: 32px;
                    font-weight: 950;
                    color: var(--green-dark);
                    line-height: 1;
                }

                body.dark .metric .num {
                    color: #86efac;
                }

                .metric .label {
                    color: var(--muted);
                    margin-top: 8px;
                    font-weight: 760;
                }

                .features {
                    display: grid;
                    grid-template-columns: repeat(3, 1fr);
                    gap: 18px;
                    margin-top: 28px;
                }

                .feature {
                    border-radius: 26px;
                    padding: 24px;
                }

                .feature-icon {
                    width: 46px;
                    height: 46px;
                    border-radius: 17px;
                    display: grid;
                    place-items: center;
                    background: linear-gradient(135deg, #dcfce7, #e0f2fe);
                    margin-bottom: 16px;
                    font-size: 21px;
                }

                .feature h3 {
                    margin: 0 0 8px;
                    color: var(--ink);
                    font-size: 18px;
                }

                .feature p {
                    margin: 0;
                    color: var(--muted);
                    line-height: 1.6;
                    font-size: 15px;
                }

                .footer {
                    margin-top: 30px;
                    display: flex;
                    justify-content: center;
                    color: var(--muted);
                    font-weight: 760;
                    text-align: center;
                }

                .footer-chip {
                    display: inline-flex;
                    flex-wrap: wrap;
                    gap: 8px;
                    align-items: center;
                    justify-content: center;
                    padding: 13px 18px;
                    border-radius: 999px;
                    background: var(--card);
                    border: 1px solid var(--border);
                    box-shadow: 0 10px 25px rgba(0, 0, 0, 0.06);
                }

                .footer-chip strong {
                    color: var(--ink);
                }

                @media (max-width: 940px) {
                    .hero {
                        grid-template-columns: 1fr;
                    }

                    .metrics,
                    .features {
                        grid-template-columns: 1fr;
                    }

                    .hero-card {
                        padding: 34px 24px;
                    }

                    .nav {
                        align-items: flex-start;
                        flex-direction: column;
                    }

                    .nav-actions {
                        justify-content: flex-start;
                    }
                }
            </style>
        </head>

        <body>
            <div class="orb one"></div>
            <div class="orb two"></div>

            <div class="shell">
                <nav class="nav">
                    <div class="brand">
                        <div class="logo">RE</div>
                        <div>
                            Renewable Energy<br />
                            Stakeholder API
                        </div>
                    </div>

                    <div class="nav-actions">
                        <div class="pill owner-pill">
                            <span class="owner-avatar">FN</span>
                            Built by Fiona Neena Frimpong
                        </div>

                        <div class="pill">● API Online</div>

                        <div class="theme-controls">
                            <button id="lightBtn" onclick="setTheme('light')">Light</button>
                            <button id="darkBtn" onclick="setTheme('dark')">Dark</button>
                            <button id="systemBtn" onclick="setTheme('system')">System</button>
                        </div>
                    </div>
                </nav>

                <section class="hero">
                    <div class="hero-card">
                        <div class="hero-inner">
                            <div class="eyebrow">FastAPI • PostgreSQL • JWT</div>

                            <h1>
                                Manage renewable energy stakeholders with a
                                <span class="gradient-text">clean operational API.</span>
                            </h1>

                            <p class="lead">
                                A backend system for tracking companies, authenticated users,
                                and survey follow-up workflows across renewable energy stakeholder
                                engagement programs.
                            </p>

                            <div class="actions">
                                <a class="btn primary" href="/docs">Open Swagger Docs →</a>
                                <a class="btn secondary" href="/redoc">View ReDoc</a>
                                <a class="btn secondary" href="/health">Check API Health</a>
                            </div>
                        </div>
                    </div>

                    <div class="side">
                        <div class="side-card">
                            <h2>Workflow Coverage</h2>

                            <div class="flow">
                                <div class="flow-item">
                                    <div class="flow-icon">🔐</div>
                                    <div>
                                        <strong>Authentication</strong>
                                        <span>JWT-based login and protected access for operational users.</span>
                                    </div>
                                </div>

                                <div class="flow-item">
                                    <div class="flow-icon">🏢</div>
                                    <div>
                                        <strong>Company Records</strong>
                                        <span>Manage renewable energy stakeholder profiles and contact details.</span>
                                    </div>
                                </div>

                                <div class="flow-item">
                                    <div class="flow-icon">📋</div>
                                    <div>
                                        <strong>Survey Follow-Ups</strong>
                                        <span>Track due dates, assignees, response status, and next actions.</span>
                                    </div>
                                </div>
                            </div>
                        </div>

                        <div class="signature">
                            <div class="signature-mark">FN</div>
                            <div>
                                <strong>Fiona Neena Frimpong</strong>
                                <small>Backend Engineering • Data Analytics • API Development</small>
                            </div>
                        </div>
                    </div>
                </section>

                <section class="metrics">
                    <div class="metric">
                        <div class="num">5+</div>
                        <div class="label">Core API route groups</div>
                    </div>

                    <div class="metric">
                        <div class="num">JWT</div>
                        <div class="label">Protected authentication flow</div>
                    </div>

                    <div class="metric">
                        <div class="num">CRUD</div>
                        <div class="label">Company and follow-up management</div>
                    </div>
                </section>

                <section class="features">
                    <div class="feature">
                        <div class="feature-icon">⚡</div>
                        <h3>FastAPI Backend</h3>
                        <p>Modern API framework with automatic documentation and schema validation.</p>
                    </div>

                    <div class="feature">
                        <div class="feature-icon">🗄️</div>
                        <h3>Database Ready</h3>
                        <p>SQLAlchemy models structured for PostgreSQL-backed operational workflows.</p>
                    </div>

                    <div class="feature">
                        <div class="feature-icon">📊</div>
                        <h3>Portfolio Grade</h3>
                        <p>Designed to demonstrate backend, data, testing, and reporting skills.</p>
                    </div>
                </section>

                <div class="footer">
                    <div class="footer-chip">
                        Built and engineered by <strong>Fiona Neena Frimpong</strong>
                        <span>•</span>
                        Data Quality ETL Dashboard
                        <span>•</span>
                        Renewable Energy Stakeholder API
                    </div>
                </div>
            </div>

            <script>
                function applyTheme(theme) {
                    const prefersDark = window.matchMedia("(prefers-color-scheme: dark)").matches;
                    const useDark = theme === "dark" || (theme === "system" && prefersDark);

                    document.body.classList.toggle("dark", useDark);
                    localStorage.setItem("theme", theme);

                    document.getElementById("lightBtn").classList.toggle("active", theme === "light");
                    document.getElementById("darkBtn").classList.toggle("active", theme === "dark");
                    document.getElementById("systemBtn").classList.toggle("active", theme === "system");
                }

                function setTheme(theme) {
                    applyTheme(theme);
                }

                applyTheme(localStorage.getItem("theme") || "system");

                window
                    .matchMedia("(prefers-color-scheme: dark)")
                    .addEventListener("change", () => {
                        if ((localStorage.getItem("theme") || "system") === "system") {
                            applyTheme("system");
                        }
                    });
            </script>
        </body>
        </html>
        """

    @app.get("/health", tags=["Health"])
    def health_check() -> dict[str, str]:
        return {"status": "ok"}

    app.include_router(api_router, prefix=settings.api_v1_prefix)

    return app


app = create_application()