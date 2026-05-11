"""
Resume Matching Engine
Redrob AI Campus Hackathon — Individual Competition
Language: Python (standard library only — math module)
"""

import math

# ──────────────────────────────────────────────────────────────
# DATA: 10 RESUMES
# ──────────────────────────────────────────────────────────────

RESUMES = [
    {"id": "01", "name": "Arjun Sharma",    "raw": "Pyhton, MachineLearning, SQL, pandas, numpy, Deep-learning"},
    {"id": "02", "name": "Priya Nair",      "raw": "JavaScrpit, Reacts, Node.JS, MongoDb, REST api, HTML/CSS"},
    {"id": "03", "name": "Rahul Gupta",     "raw": "Java, Spring Boot, MySql, Microservices, Docker, kubernates"},
    {"id": "04", "name": "Sneha Patel",     "raw": "Python, TensorFlow, Keras, NLP, BERT, data-viz, matplotlib"},
    {"id": "05", "name": "Vikram Singh",    "raw": "C++, Algoritms, Data Structure, competitive programming, python"},
    {"id": "06", "name": "Ananya Krishnan", "raw": "javascript, vue.js, python, flask, PostgreSQL, AWS, CI/CD"},
    {"id": "07", "name": "Karan Mehta",     "raw": "Python, Sklearn, XGboost, feature engineering, SQL, tableau"},
    {"id": "08", "name": "Deepika Rao",     "raw": "Java, Android, Kotlin, Firebase, REST, UI/UX, figma"},
    {"id": "09", "name": "Aditya Kumar",    "raw": "Reactjs, TypeScrpit, GraphQL, redux, tailwind, nodejs, jest"},
    {"id": "10", "name": "Meera Iyer",      "raw": "python, R, statistics, ML, regression, clustering, Power-BI"},
]

# ──────────────────────────────────────────────────────────────
# DATA: 3 JOB DESCRIPTIONS
# ──────────────────────────────────────────────────────────────

JDS = [
    {
        "id": "JD1",
        "label": "JD-1 — Kakao (ML Engineer)",
        "raw": "Python, Machine Learning, Deep Learning, TensorFlow, PyTorch, SQL, Data Visualization, NLP, BERT, Feature Engineering, Statistics",
    },
    {
        "id": "JD2",
        "label": "JD-2 — Naver (Backend Engineer)",
        "raw": "Java, Spring Boot, MySQL, PostgreSQL, Microservices, Docker, Kubernetes, REST API, CI/CD, Redis",
    },
    {
        "id": "JD3",
        "label": "JD-3 — Line (Frontend Engineer)",
        "raw": "JavaScript, React, Vue, TypeScript, REST API, HTML/CSS, Node.js, GraphQL, Redux, Jest, AWS",
    },
]

# ──────────────────────────────────────────────────────────────
# SKILL_ALIASES  (exactly as provided — do not modify)
# ──────────────────────────────────────────────────────────────

SKILL_ALIASES = {
    # Languages
    "python": "python", "pyhton": "python",
    "java": "java",
    "javascript": "javascript", "javascrpit": "javascript", "js": "javascript",
    "typescript": "typescript", "typescrpit": "typescript",
    "c++": "cpp", "cpp": "cpp",
    "r": "r",
    "kotlin": "kotlin",
    # ML / Data
    "machinelearning": "machine_learning", "machine learning": "machine_learning",
    "ml": "machine_learning", "sklearn": "machine_learning",
    "deeplearning": "deep_learning", "deep learning": "deep_learning",
    "deep-learning": "deep_learning",
    "tensorflow": "tensorflow", "pytorch": "pytorch", "keras": "keras",
    "nlp": "nlp", "bert": "bert", "xgboost": "xgboost",
    "feature engineering": "feature_engineering",
    "statistics": "statistics", "stats": "statistics",
    "regression": "regression", "clustering": "clustering",
    "data-viz": "data_visualization", "data visualization": "data_visualization",
    "data viz": "data_visualization", "matplotlib": "data_visualization",
    "tableau": "data_visualization", "power-bi": "data_visualization",
    "power bi": "data_visualization", "powerbi": "data_visualization",
    "pandas": "pandas", "numpy": "numpy",
    # Web — Frontend
    "react": "react", "reacts": "react", "reactjs": "react",
    "vue": "vue", "vue.js": "vue", "vuejs": "vue",
    "redux": "redux", "tailwind": "tailwind",
    "html/css": "html_css", "html css": "html_css",
    "html": "html_css", "css": "html_css",
    "jest": "jest", "graphql": "graphql",
    # Web — Backend
    "node.js": "nodejs", "nodejs": "nodejs", "node js": "nodejs",
    "flask": "flask",
    "spring boot": "spring_boot", "springboot": "spring_boot",
    "rest api": "rest_api", "rest": "rest_api", "restapi": "rest_api",
    "microservices": "microservices",
    # Databases
    "sql": "sql", "mysql": "mysql", "mysq": "mysql",
    "postgresql": "postgresql", "postgres": "postgresql",
    "mongodb": "mongodb", "redis": "redis",
    # DevOps / Cloud
    "docker": "docker",
    "kubernetes": "kubernetes", "kubernates": "kubernetes", "k8s": "kubernetes",
    "ci/cd": "ci_cd", "cicd": "ci_cd", "ci cd": "ci_cd",
    "aws": "aws",
    # Mobile
    "android": "android", "firebase": "firebase",
    # CS Fundamentals
    "algorithms": "algorithms", "algoritms": "algorithms",
    "data structure": "data_structures", "data structures": "data_structures",
    "competitive programming": "competitive_programming",
    # Design
    "ui/ux": "ui_ux", "ui ux": "ui_ux", "figma": "figma",
}

# Pre-sort multi-word phrases longest-first so they match before single tokens
MULTI_WORD_PHRASES = sorted(
    [k for k in SKILL_ALIASES if " " in k],
    key=lambda x: -len(x)
)

# ──────────────────────────────────────────────────────────────
# STEP 1: SKILL NORMALIZATION
# ──────────────────────────────────────────────────────────────

def normalize(raw_string):
    """
    Split on commas → lowercase → match multi-word phrases first,
    then single tokens → discard unknowns.
    """
    tokens = [t.strip().lower() for t in raw_string.split(",")]
    result = []
    for token in tokens:
        matched = False
        for phrase in MULTI_WORD_PHRASES:
            if token == phrase:
                result.append(SKILL_ALIASES[phrase])
                matched = True
                break
        if not matched and token in SKILL_ALIASES:
            result.append(SKILL_ALIASES[token])
    return result

# ──────────────────────────────────────────────────────────────
# STEP 2: DEDUPLICATION
# ──────────────────────────────────────────────────────────────

def deduplicate(skills):
    seen, out = set(), []
    for s in skills:
        if s not in seen:
            seen.add(s)
            out.append(s)
    return out

# ── Process all resumes ───────────────────────────────────────

for r in RESUMES:
    r["skills"] = deduplicate(normalize(r["raw"]))

# ──────────────────────────────────────────────────────────────
# STEP 3: SHARED VOCABULARY (alphabetical, from resumes only)
# ──────────────────────────────────────────────────────────────

VOCAB = sorted({skill for r in RESUMES for skill in r["skills"]})

# ──────────────────────────────────────────────────────────────
# STEP 4: TF-IDF VECTORS FOR RESUMES
# ──────────────────────────────────────────────────────────────
# TF(skill, resume) = 1 / N          (N = unique skills after dedup)
# IDF(skill)        = ln(10 / df)    natural log, no smoothing
# TF-IDF            = TF × IDF

N_DOCS = 10

# Document frequency
df = {skill: sum(1 for r in RESUMES if skill in r["skills"]) for skill in VOCAB}

# IDF
idf = {skill: math.log(N_DOCS / df[skill]) for skill in VOCAB}

# Build TF-IDF vector for each resume
for r in RESUMES:
    N = len(r["skills"])
    tf = 1.0 / N
    r["vector"] = [
        tf * idf[skill] if skill in r["skills"] else 0.0
        for skill in VOCAB
    ]

# ──────────────────────────────────────────────────────────────
# STEP 5: JD BINARY VECTORS (over same shared VOCAB)
# ──────────────────────────────────────────────────────────────

def build_jd_vector(raw_jd):
    """Normalize JD skills and build binary vector over VOCAB only."""
    jd_skills = set(deduplicate(normalize(raw_jd)))
    return [1 if skill in jd_skills else 0 for skill in VOCAB]

for jd in JDS:
    jd["vector"] = build_jd_vector(jd["raw"])

# ──────────────────────────────────────────────────────────────
# STEP 6: COSINE SIMILARITY & RANKING
# ──────────────────────────────────────────────────────────────
# Cosine(A, B) = (A · B) / (|A| × |B|)
# A = resume TF-IDF vector, B = JD binary vector

def cosine_similarity(A, B):
    dot    = sum(a * b for a, b in zip(A, B))
    norm_a = math.sqrt(sum(a * a for a in A))
    norm_b = math.sqrt(sum(b * b for b in B))
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot / (norm_a * norm_b)

# ──────────────────────────────────────────────────────────────
# FINAL OUTPUT
# ──────────────────────────────────────────────────────────────

print("=" * 50)
print("RESUME MATCHING ENGINE — FINAL RESULTS")
print("=" * 50)

for jd in JDS:
    scores = [
        (r["name"], cosine_similarity(r["vector"], jd["vector"]))
        for r in RESUMES
    ]
    # Sort: descending score (rounded to 2dp), then alphabetical name for ties
    scores.sort(key=lambda x: (-round(x[1], 2), x[0]))
    top3 = scores[:3]
    result = ", ".join(f"{name}({score:.2f})" for name, score in top3)
    print(f"\n{jd['label']}")
    print(result)

print("\n" + "=" * 50)
