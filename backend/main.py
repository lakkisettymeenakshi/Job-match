from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import pdfplumber
import requests
from datetime import datetime, timezone

app = FastAPI()

# Enable frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Skills to detect
SKILLS = [
    "Python",
    "Java",
    "React",
    "AWS",
    "Docker",
    "Kubernetes",
    "SQL",
    "JavaScript",
    "TypeScript",
    "FastAPI",
    "Spring Boot",
    "Node.js",
    "MongoDB",
    "PostgreSQL",
    "Redis",
    "GraphQL",
    "Terraform",
    "CI/CD",
    "Git",
]

# Greenhouse companies
GREENHOUSE_COMPANIES = [
    "stripe",
    "airbnb",
    "hubspot",
    "datadog",
    "mongodb",
    "coinbase",
    "reddit",
    "robinhood",
    "discord",
    "notion",
    "cloudflare",
    "openai",
    "scaleai",
    "doordash",
    "brex",
    "affirm",
    "figma"
]

# Lever companies
LEVER_COMPANIES = [
    "netflix",
    "figma",
    "asana",
    "circleci",
    "sourcegraph",
    "robinhood",
    "postman",
    "mixpanel",
    "carta"
]


# Extract text from PDF
def extract_text_from_pdf(file):

    text = ""

    with pdfplumber.open(file.file) as pdf:

        for page in pdf.pages:

            page_text = page.extract_text()

            if page_text:
                text += page_text + " "

    return text


# Extract skills
def extract_skills(text):

    found = []

    for skill in SKILLS:

        if skill.lower() in text.lower():
            found.append(skill)

    return found


# Detect experience level
def detect_experience_level(text):

    text = text.lower()

    if "senior" in text:
        return "senior"

    if "lead" in text:
        return "lead"

    if "manager" in text:
        return "manager"

    return "mid"


# Check if recent (last 7 days)
def is_recent(date_string):

    if not date_string:
        return True

    try:

        posted_date = datetime.fromisoformat(
            date_string.replace("Z", "+00:00")
        )

        now = datetime.now(timezone.utc)

        days_old = (now - posted_date).days

        return days_old <= 7

    except:
        return True


# Fetch Greenhouse jobs
def fetch_greenhouse_jobs():

    jobs = []

    for company in GREENHOUSE_COMPANIES:

        url = f"https://boards-api.greenhouse.io/v1/boards/{company}/jobs"

        try:

            response = requests.get(url)

            data = response.json()

            for job in data.get("jobs", []):

                jobs.append({
                    "company": company.title(),
                    "title": job.get("title"),
                    "link": job.get("absolute_url"),
                    "description": str(job),
                    "date": ""
                })

        except Exception as e:
            print("Greenhouse Error:", e)

    return jobs


# Fetch Lever jobs
def fetch_lever_jobs():

    jobs = []

    for company in LEVER_COMPANIES:

        url = f"https://api.lever.co/v0/postings/{company}?mode=json"

        try:

            response = requests.get(url)

            data = response.json()

            for job in data:

                jobs.append({
                    "company": company.title(),
                    "title": job.get("text"),
                    "link": job.get("hostedUrl"),
                    "description": str(job),
                    "date": job.get("createdAt", "")
                })

        except Exception as e:
            print("Lever Error:", e)

    return jobs


# Fetch RemoteOK jobs
def fetch_remoteok_jobs():

    jobs = []

    url = "https://remoteok.com/api"

    try:

        response = requests.get(
            url,
            headers={"User-Agent": "Mozilla/5.0"}
        )

        data = response.json()

        for job in data[1:]:

            jobs.append({
                "company": job.get("company", "Unknown"),
                "title": job.get("position", ""),
                "link": job.get("url", ""),
                "description": str(job),
                "date": job.get("date", "")
            })

    except Exception as e:
        print("RemoteOK Error:", e)

    return jobs


# Combine all jobs
def fetch_all_jobs():

    greenhouse_jobs = fetch_greenhouse_jobs()

    lever_jobs = fetch_lever_jobs()

    remote_jobs = fetch_remoteok_jobs()

    all_jobs = (
        greenhouse_jobs +
        lever_jobs +
        remote_jobs
    )

    return all_jobs


# Calculate matching score
def calculate_match(resume_skills, description):

    score = 0

    for skill in resume_skills:

        if skill.lower() in description.lower():
            score += 1

    if len(resume_skills) == 0:
        return 0

    return int((score / len(resume_skills)) * 100)


# Main API endpoint
@app.post("/match-jobs")
async def match_jobs(file: UploadFile = File(...)):

    # Extract resume text
    text = extract_text_from_pdf(file)

    # Extract skills
    resume_skills = extract_skills(text)

    # Experience level
    experience_level = detect_experience_level(text)

    # Fetch jobs
    jobs = fetch_all_jobs()

    matched_jobs = []

    for job in jobs:

        title = str(job["title"]).lower()

        description = str(job["description"]).lower()

        # Only recent jobs
        if not is_recent(job.get("date", "")):
            continue

        # Good software job keywords
        good_keywords = [
            "engineer",
            "developer",
            "software",
            "backend",
            "frontend",
            "full stack",
            "python",
            "java",
            "react",
            "cloud",
            "platform",
            "api",
            "devops"
        ]

        # Bad jobs
        bad_keywords = [
            "sales",
            "account",
            "marketing",
            "recruiter",
            "finance",
            "legal",
            "hr",
            "human resources"
        ]

        good_match = any(word in title for word in good_keywords)

        bad_match = any(word in title for word in bad_keywords)

        if not good_match or bad_match:
            continue

        # Remove overly senior jobs
        if experience_level == "mid":

            blocked_titles = [
                "director",
                "senior director",
                "vp",
                "vice president",
                "principal",
                "staff engineer",
                "manager"
            ]

            if any(word in title for word in blocked_titles):
                continue

        # Match score
        score = calculate_match(
            resume_skills,
            description
        )

        # Sponsorship bonus
        sponsorship_keywords = [
            "visa",
            "sponsorship",
            "h1b",
            "opt"
        ]

        if any(word in description for word in sponsorship_keywords):
            score += 10

        # Keep good jobs
        if score >= 10:

            matched_jobs.append({
                "company": job["company"],
                "title": job["title"],
                "link": job["link"],
                "match": min(score, 100)
            })

    # Sort highest match first
    matched_jobs.sort(
        key=lambda x: x["match"],
        reverse=True
    )

    return {
        "skills": resume_skills,
        "experience_level": experience_level,
        "total_jobs_found": len(matched_jobs),
        "jobs": matched_jobs[:50]
    }


# Health check
@app.get("/")
def home():

    return {
        "message": "AI Job Matcher Running"
    }