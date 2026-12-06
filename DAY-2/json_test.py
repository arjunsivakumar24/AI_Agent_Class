import json
from pathlib import Path
import llm
from dotenv import load_dotenv
load_dotenv()

model = llm.get_model("groq/openai/gpt-oss-120b")

with open("ticket.json", "r") as f:
    tickets = json.load(f)

json_system = (
    "Classify the support ticket into Billing, Technical, or Account.\n"
    "Examples:\n"
    'Ticket: "I need a refund for last month." -> {"category": "Billing"}\n'
    'Ticket: "The dashboard won\'t load on Safari." -> {"category": "Technical"}\n'
    'Ticket: "I forgot my password and need a reset." -> {"category": "Account"}\n\n'
    'Respond ONLY with valid JSON in this exact format: {"category": "<label>"}'
)

valid_json_count = 0
print("=== JSON Template Test ===")

for t in tickets:
    raw = model.prompt(t["text"], system=json_system, temperature=0).text().strip()
    try:
        parsed = json.loads(raw)
        is_valid = isinstance(parsed, dict) and "category" in parsed
    except json.JSONDecodeError:
        is_valid = False

    if is_valid:
        valid_json_count += 1
    print(f"Ticket {t['id']}: Valid JSON={is_valid} | Raw={raw}")

print(f"\nValid JSON Score: {valid_json_count}/11")