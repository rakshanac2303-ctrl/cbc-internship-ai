# day-08/prompts.py  - run:  python day-08/prompts.py
# Builds 3 good prompts, saves them to prompts.md, and checks a model's JSON reply.
import json

TEXT = "Asha from Chennai knows Python and SQL and wants a data analyst job."

prompts = {
    "summarise": f"You are a career coach.\nTask: summarise the text in one sentence of under 15 words.\nText: {TEXT}",
    "extract_json": ("You are a data assistant.\nTask: extract name, city and skills.\n"
                     "Return JSON only, like {\"name\": \"\", \"city\": \"\", \"skills\": []}.\n"
                     f"Text: {TEXT}"),
    "explain_like_10": "You are a friendly teacher.\nTask: explain what a database is to a 10-year-old in 3 short sentences, with one example from school.",
}

with open("day-08/prompts.md", "w") as f:
    for name, p in prompts.items():
        f.write(f"## {name}\n\n```\n{p}\n```\n\nReply:\n\n(paste the model reply here)\n\n")
print("Saved", len(prompts), "prompts to day-08/prompts.md")

# Paste the reply you got for the JSON prompt here and check it:
reply = '{"name": "Asha", "city": "Chennai", "skills": ["Python", "SQL"]}'
data = json.loads(reply)                     # fails loudly if the reply is not valid JSON
missing = [k for k in ("name", "city", "skills") if k not in data]
print("Valid JSON:", True, "| missing keys:", missing or "none")
print("Skills found:", ", ".join(data["skills"]))
