"""Generate the fictional CV dataset using only the Python standard library."""
import csv
import random
from collections import Counter
from pathlib import Path

SEED = 42
PER_FAMILY = 50

PROFILES = {
    "Data Science": [
        ("Python, pandas, statsmodels, SQL, Git", "forecasted weekly order volume", "checked whether error increased during holiday weeks"),
        ("Python3, sklearn, matplotlib, SQL, Jupyter", "built a baseline model for inventory demand", "compared errors across product groups"),
        ("Py, scikit-learn, NumPy, Power BI, SQL", "evaluated a churn classifier", "reviewed false positives with service staff"),
    ],
    "Data Engineering": [
        ("Python, SQL, Airflow, PostgreSQL, Docker", "scheduled imports for daily transaction files", "added freshness checks and retry handling"),
        ("PySpark, Databricks, Python3, SQL, Delta Lake", "standardised event feeds from two systems", "isolated malformed records for review"),
        ("dbt, Snowflake, SQL, Git, AWS S3", "built reporting tables for finance and operations", "tested keys and reconciled row counts"),
    ],
    "Software Engineering": [
        ("Java, Spring Boot, SQL, Git, JUnit", "added a returns endpoint to an order service", "wrote tests for failed requests"),
        ("JavaScript, TypeScript, React, REST APIs, Git", "built a product availability screen", "fixed issues found during accessibility testing"),
        ("Python, FastAPI, PostgreSQL, Docker, pytest", "maintained an internal booking service", "added integration tests for concurrent requests"),
    ],
    "Cybersecurity": [
        ("Wireshark, Linux, SIEM, TCP/IP, Python", "triaged unusual login activity", "documented how duplicate alerts were identified"),
        ("Splunk, PowerShell, MFA, Active Directory, Windows", "reviewed sign-in logs after an access policy change", "summarised recurring alerts for the operations team"),
        ("Nmap, Linux, Bash, Nessus, Git", "reviewed scan findings against the asset inventory", "tracked remediation status with system owners"),
    ],
    "Business Analysis": [
        ("Excel, SQL, Power BI, BPMN, Jira", "mapped the order-to-invoice workflow", "agreed reporting definitions with the finance team"),
        ("Excel, Tableau, SQL, Visio, UAT", "documented requirements for a service dashboard", "checked acceptance criteria during pilot testing"),
        ("Power BI, Excel, Confluence, Jira, SQL", "investigated discrepancies in monthly reporting", "validated revised measures with stakeholders"),
    ],
    "IT Support": [
        ("Windows, Active Directory, Microsoft 365, ServiceNow, MFA", "resolved account and device tickets", "wrote a guide for recurring access issues"),
        ("Linux, TCP/IP, DNS, Bash, Jira", "diagnosed office connectivity faults", "recorded escalation steps for the support rota"),
        ("PowerShell, Intune, Windows, Microsoft 365, Active Directory", "supported a laptop rollout", "tracked unresolved setup issues after deployment"),
    ],
}

EDUCATION = {
    "Data Science": ("Statistics", "Mathematics", "Applied Computing"),
    "Data Engineering": ("Information Systems", "Computer Science", "Software Engineering"),
    "Software Engineering": ("Computer Science", "Software Engineering", "Applied Computing"),
    "Cybersecurity": ("Information Security", "Computer Networks", "Computer Science"),
    "Business Analysis": ("Business Administration", "Economics", "Information Systems"),
    "IT Support": ("Information Technology", "Computer Systems", "Computer Networks"),
}

SETTINGS = ("retail operations", "a logistics team", "an education provider", "a subscription service",
            "a regional distributor", "a shared-services department", "a small consultancy",
            "an internal operations team", "a business services group", "a training programme")

FORMATS = (
    "Contributed to a project for {setting} and {work}. Also {follow_up}.",
    "Work for {setting}: {work}. As part of the handover, {follow_up}.",
    "On an assignment with {setting}, {work}; later {follow_up}.",
    "Recent assignment: {setting}. In that role, {work} and {follow_up}.",
    "For {setting}, {work}. To help colleagues use the results, also {follow_up}.",
)

HANDOVERS = (
    "Compiled a checklist for the next review.",
    "Kept a record of unexpected cases and how they were handled.",
    "Presented a short walkthrough to colleagues.",
    "Left examples that colleagues could use for future checks.",
    "Recorded what still needed manual review.",
)

ADJACENT = ("SQL", "Excel", "Python", "Git", "Linux", "Jira", "Power BI", "Docker", "MySQL")

def generate():
    rng = random.Random(SEED)
    records = []
    for family, profiles in PROFILES.items():
        for i in range(PER_FAMILY):
            skill_list, work, follow_up = profiles[i % len(profiles)]
            skills = rng.sample(skill_list.split(", "), rng.choice((3, 4, 5)))
            if rng.random() < 0.40:
                extra = rng.choice(ADJACENT)
                if extra not in skills:
                    skills.append(extra)
            skills_text = ", ".join(skills)
            years = rng.randint(1, 8)
            summary = f"{years} {'year' if years == 1 else 'years'} of project or workplace experience."
            experience = rng.choice(FORMATS).format(
                setting=rng.choice(SETTINGS), work=work, follow_up=follow_up
            )
            if rng.random() < 0.65:
                experience += " " + rng.choice(HANDOVERS)
            education = f"{rng.choice(('Diploma', 'BSc'))} in {rng.choice(EDUCATION[family])}."
            text = (
                f"{summary}\n\nSkills\n{skills_text}\n\nExperience\n{experience}"
                f"\n\nEducation\n{education}"
            )
            records.append(dict(job_family=family, cv_text=text, skills=skills_text,
                                experience=experience, education=education))
    rng.shuffle(records)
    return [dict(candidate_id=f"CV{i:03}", **record) for i, record in enumerate(records, 1)]


if __name__ == "__main__":
    records = generate()
    counts = Counter(record["job_family"] for record in records)
    assert counts == {family: PER_FAMILY for family in PROFILES}
    assert len({record["candidate_id"] for record in records}) == len(records)
    assert len({record["cv_text"] for record in records}) == len(records)
    output = Path(__file__).with_name("synthetic_cvs.csv")
    with output.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(records[0]))
        writer.writeheader()
        writer.writerows(records)
    print(f"Wrote {len(records)} unique CVs. Counts: {dict(counts)}")
