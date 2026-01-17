from fastapi import FastAPI
from matchmaker import match_startup_to_prof
from prototype import generate_prototype_roadmap
import json

app = FastAPI()

@app.get("/")
def home():
    return {"status": "Ziksir AI Consultant running"}

@app.get("/match")
def match():
    with open("../data/professors.json") as f:
        professors = json.load(f)

    startup_problem = "AI-based hiring platform for startups"
    prof, score = match_startup_to_prof(startup_problem, professors)

    return {
        "matched_professor": prof,
        "confidence_score": score
    }

@app.get("/prototype")
def prototype():
    problem = "AI-based hiring platform for startups"
    roadmap = generate_prototype_roadmap(problem)
    return {"roadmap": roadmap}