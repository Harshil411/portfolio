"""Build app/static/Harshil_Agrawal_Resume.pdf. Usage: python scripts/generate_resume_pdf.py

Output is byte-for-byte reproducible (invariant=1), so tests/test_unit.py can tell when the committed PDF is stale.
"""
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import HRFlowable, KeepTogether, Paragraph, SimpleDocTemplate, Spacer


OUTPUT = Path(__file__).resolve().parents[1] / "app/static/Harshil_Agrawal_Resume.pdf"


def url(address):
    return f'<link href="https://{address}">{address}</link>'


def bullet(text):
    return Paragraph(f"<bullet>&bull;</bullet>{text}", styles["body"])


styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="name", parent=styles["Title"], alignment=TA_CENTER, fontName="Helvetica-Bold", fontSize=19, leading=22, spaceAfter=4))
styles.add(ParagraphStyle(name="contact", parent=styles["Normal"], alignment=TA_CENTER, fontName="Helvetica", fontSize=8.5, leading=11, textColor=colors.HexColor("#4a4a4a"), spaceAfter=10))
styles.add(ParagraphStyle(name="section", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=10, leading=12, textColor=colors.HexColor("#047857"), spaceBefore=8, spaceAfter=4))
styles.add(ParagraphStyle(name="role", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=9, leading=11, spaceAfter=1))
styles.add(ParagraphStyle(name="body", parent=styles["Normal"], fontName="Helvetica", fontSize=8.5, leading=11, leftIndent=10, firstLineIndent=-7, spaceAfter=2))
styles.add(ParagraphStyle(name="detail", parent=styles["Normal"], fontName="Helvetica", fontSize=8.5, leading=11, textColor=colors.HexColor("#4a4a4a"), spaceAfter=3))


def section(title, story):
    story.extend([Paragraph(title.upper(), styles["section"]), HRFlowable(width="100%", thickness=0.6, color=colors.HexColor("#d4d2cf")), Spacer(1, 4)])


def main(output=OUTPUT):
    output.parent.mkdir(parents=True, exist_ok=True)
    document = SimpleDocTemplate(str(output), invariant=1, title="Harshil Agrawal Resume", author="Harshil Agrawal", pagesize=letter, leftMargin=0.55 * inch, rightMargin=0.55 * inch, topMargin=0.45 * inch, bottomMargin=0.45 * inch)
    story = [
        Paragraph("Harshil Agrawal", styles["name"]),
        Paragraph("agrawalharshil600@gmail.com | +1 (540) 998-6474 | Blacksburg, VA<br/>"
                  f"{url('harshilagrawal.com')} | {url('linkedin.com/in/harshil-agrawal')} | {url('github.com/Harshil411')}", styles["contact"]),
    ]

    section("Education", story)
    story.extend([
        Paragraph("Virginia Tech | M.S. Data Science | Blacksburg, VA | Aug 2026 to May 2028", styles["role"]),
        Paragraph("SVKM's NMIMS University, MPSTME, Mumbai | B.Tech Computer Engineering, GPA: 3.62/4.0 | Graduated May 2026", styles["detail"]),
    ])

    section("Experience", story)
    story.extend([
        Paragraph("Prowess Consulting | Data & AI Engineering Intern | Dec 2025 to Jun 2026", styles["role"]),
        bullet("Shipped a WhatsApp ordering assistant for pharmaceutical distribution on Azure App Service that has handled 10,000+ orders from about 1,000 pharmacies, using Azure OpenAI intent classification over a 1,500+ product catalog with Snowflake-backed conversation logs."),
        bullet("Built SalesVitals, a FastAPI customer-insights tool that shows pharmaceutical field reps a customer's full history before each call; before it, every outreach was manual, with no view of the customer."),
        bullet("Removed per-request Snowflake queries and their recurring cost by serving SalesVitals from a scheduled SQLite snapshot, validated on every build in GitHub Actions."),
        bullet("Maintained reproducibility with Git, GitHub Actions, and automated test suites."),
        Spacer(1, 4),
        Paragraph("Gram Panchayat, Maharashtra | Social Impact Data Analyst, Volunteer | 2024", styles["role"]),
        bullet("Collected and analyzed community participation, sanitation, and education data for rural development."),
        bullet("Tracked 500+ sapling plantations and evaluated sanitation and digital-literacy programs."),
        bullet("Worked with local authorities on resource allocation for old-age homes and orphanages."),
    ])

    section("Selected projects", story)
    projects = [
        ("Autonomous Data Pipeline Builder | Python, LangGraph, Claude, MCP, Docker, DuckDB, Streamlit | 2026",
         f"{url('github.com/Harshil411/autonomous-data-pipeline-builder')} | live demo: {url('pipeline-builder.westus2.cloudapp.azure.com')}", [
            "Co-built, in a team of three, a multi-agent system in which five Claude agents turn a plain-English data request into a tested, versioned pipeline; tests are written before any code, code runs in a locked-down Docker sandbox, and nothing loads until a person approves.",
            "Completed 7 of 8 benchmark requests in one full run at about $0.06 per request; a plain-code LangGraph state machine owns retries and budgets and is the only component that can write to the database.",
        ]),
        ("NYC Congestion Pricing Study | Python, DuckDB, SQL | 2026", f"{url('github.com/Harshil411/nyc-congestion-pricing')}", [
            "Estimated the effect of NYC's congestion toll on taxi and ride-hail trip speeds with a route-level difference-in-differences design on 544.5M TLC trips, committing the analysis plan to git before computing any result.",
            "Measured a +1.4% speed change (95% interval -0.8% to +3.6%), not distinguishable from zero, after 19 placebo dates showed that clustered standard errors understated the uncertainty 5.7-fold.",
        ]),
        ("Mortgage PII Service | Python, FastAPI, spaCy, Presidio, Docker | 2026", f"{url('github.com/Harshil411/mortgage-pii-service')}", [
            "Built a Dockerized NLP service in FastAPI that finds and redacts 19 types of personal data in US mortgage and loan-servicing documents, from SSNs and routing numbers to borrower names, and runs with networking disabled so sensitive text stays on the machine.",
            "Resolved overlapping matches by strength of evidence, letting checksum validators (SSA, ABA routing, Luhn) outrank spaCy NER confidence, and returned every rejected match with its reason so each redaction can be audited.",
            "Reached 0.977 strict micro-F1 (0.981 precision, 0.974 recall) on 2,070 labeled entities in held-out synthetic documents; the evaluation and 267 pytest tests run on every push in GitHub Actions.",
        ]),
        ("NexTriage | Python, scikit-learn, Databricks, Streamlit | 2026", f"{url('github.com/Harshil411/nextriage')}", [
            "Co-built, in a team of three, an ER triage decision-support tool that pairs a calibrated severity classifier with an optimizer assigning each patient a bed type, physician type, and time slot, deployed as a Databricks App and covered by 263 tests.",
            "Lowered the average wait for high-severity patients from 11.4 to 5.4 minutes against a first-come, first-served baseline over 20 simulated nights, while keeping outcome and protected attributes out of the model's inputs.",
        ]),
        ("Grants Team Builder | Python, Streamlit, ChromaDB, BM25 | 2026", f"{url('github.com/Harshil411/grants-team-builder')}", [
            "Built a Streamlit app that harvests about 1,470 open grants.gov solicitations and proposes a Virginia Tech College of Science faculty team for any of them; code picks the team by a written rule, while the LLM extracts search areas and writes the explanation.",
            "Scored 0.83 department precision on 13 real solicitations against a 0.69 no-LLM baseline (0.77 vs 0.70 held-out), and caught 8 of 8 planted errors with a code verifier that checks every explanation.",
        ]),
        ("Manufacturing Defect Prediction | Python, scikit-learn, FastAPI, Docker", f"{url('github.com/Harshil411/portfolio')} | live model: {url('harshilagrawal.com/demo')}", [
            "Deployed an inspectable Random Forest classifier through FastAPI. The project uses synthetic manufacturing sensor data and documents its model behavior and evaluation.",
        ]),
    ]
    for i, (role, detail, bullets) in enumerate(projects):
        # Keep each project whole so a page break never strands a heading from its bullets.
        story.append(KeepTogether([Paragraph(role, styles["role"]), Paragraph(detail, styles["detail"]), *map(bullet, bullets),
                                   *([Spacer(1, 3)] if i < len(projects) - 1 else [])]))

    section("Research", story)
    story.extend([
        Paragraph("A Hybrid LSTM + Deep Reinforcement Learning Framework for Enterprise-Grade Decision Support and Automated Trading", styles["role"]),
        Paragraph("IEEE ICCICT 2026, accepted", styles["detail"]),
        bullet("Proposes a hybrid LSTM and Deep RL framework that separates forecasting from execution."),
        bullet("Validated on NIFTY-50 backtests with a Sharpe ratio of about 1.8 using LSTM, PPO, DQN, and SAC."),
    ])

    section("Professional development and award", story)
    story.extend([
        Paragraph("Certificate of Participation in ACM SemiCode | Unstop | Mar 2024 | Credential ID: da0389db-6732-4f51-a3fb-4b97ec5dfe93", styles["detail"]),
        Paragraph("Workshops: Power BI Workshop; AI Prompting and N8N Automation Workshop, Prowess Consulting; AI and HPC Workshop, KLA and IIT Madras.", styles["detail"]),
        Paragraph("Award: Best Executive in Public Relations, Google Developer Student Clubs, NMIMS.", styles["detail"]),
    ])

    section("Skills", story)
    for line in ["Programming: Python, SQL, Java, C, C++, JavaScript",
                 "Data and ML: Snowflake, DuckDB, Databricks, SQLite, scikit-learn, pandas, LSTM, Deep RL, difference-in-differences",
                 "LLMs and apps: LangGraph, Claude, MCP, Azure OpenAI, Streamlit",
                 "Backend and cloud: FastAPI, Spring Boot, Spring Cloud, REST API, Azure, Docker, GitHub Actions, CI/CD"]:
        story.append(Paragraph(line, styles["detail"]))
    document.build(story)


if __name__ == "__main__":
    main()
