import json
from pathlib import Path
import llm
from dotenv import load_dotenv
load_dotenv()

model = llm.get_model("groq/openai/gpt-oss-120b")

ticket_path = Path(__file__).with_name("ticket.json")
with open(ticket_path, "r", encoding="utf-8") as f:
    tickets = json.load(f)

zero_shot_system = (
    "Classify the support ticket into exactly one category: "
    "Billing, Technical, or Account. Reply with only the category name."
)

few_shot_system = (
    "Classify the support ticket into exactly one category: "
    "Billing, Technical, or Account. Reply with only the category name.\n\n"
    "Examples:\n"
    "Ticket: 'I need a refund for last month.' -> Billing\n"
    "Ticket: 'The dashboard won't load on Safari.' -> Technical\n"
    "Ticket: 'I forgot my password and need a reset.' -> Account"
)

def evaluate(name, system_prompt):
    score = 0
    print(f"=== {name} ===")
    for t in tickets:
        resp = model.prompt(t["text"], system=system_prompt, temperature=0).text().strip()
        match = resp.lower() == t["label"].lower()
        if match:
            score += 1
        print(f"Ticket {t['id']}: Expected={t['label']} | Got={resp} | Match={match}")
    print(f"{name} Routing Score: {score}/{len(tickets)}\n")

evaluate("Zero-Shot", zero_shot_system)
evaluate("Few-Shot", few_shot_system)