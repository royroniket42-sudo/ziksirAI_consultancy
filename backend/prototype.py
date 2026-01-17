import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_prototype_roadmap(problem):
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "You are a startup technical advisor."},
            {"role": "user", "content": f"Create an MVP roadmap for: {problem}"}
        ]
    )
    return response.choices[0].message.content