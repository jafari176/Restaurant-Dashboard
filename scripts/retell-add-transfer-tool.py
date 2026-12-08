# -*- coding: utf-8 -*-
import json, sys, copy

llm_path, out_path = sys.argv[1], sys.argv[2]
d = json.load(open(llm_path, encoding='utf-8'))
prompt = d['general_prompt']

TRANSFER_TARGET = "+15146831515"   # internal line, NOT the forwarded Google number

SECTION = """## SPEAKING TO A PERSON (TRANSFER)

Some calls are not orders. Use the `transfer_to_restaurant` tool when the caller:
* Asks for a manager, the owner, or "a real person"
* Has a complaint about a previous order (wrong, missing, cold, refund)
* Wants catering, a large party order, or an event booking
* Asks something you genuinely cannot answer from this prompt
* Asks to be transferred, twice in a row, for any reason

Before transferring, say ONE short line, then call the tool immediately:
* English: "One moment, I'll put you through to the restaurant."
* French: "Un instant, je vous transfère au restaurant."

**Do NOT transfer for:**
* Normal menu, price, hours, location, or parking questions - answer those yourself
* Delivery questions - give the website answer
* Another location - give the Gouin answer
* A customer who is simply undecided about their order

**If the transfer fails or nobody answers:**
Say: "I'm sorry, I can't reach them right now. They're at the restaurant during opening hours if you'd like to call back."
French: "Desole, je n'arrive pas a les joindre maintenant. Vous pouvez rappeler pendant les heures d'ouverture."

Never transfer mid-order without first asking if they want their order saved. If they
have already given items and then ask for a person, say:
* English: "Did you want me to finish this order first, or put you through now?"
* French: "Voulez-vous que je termine la commande d'abord, ou je vous transfere tout de suite?"

---

"""

anchor = "## WEEKEND SPECIALS"
assert prompt.count(anchor) == 1, "anchor not unique: %d" % prompt.count(anchor)
new_prompt = prompt.replace(anchor, SECTION + anchor)

tool = {
    "type": "transfer_call",
    "name": "transfer_to_restaurant",
    "description": (
        "Transfer the caller to a person at the restaurant. Use for a manager, the owner, "
        "a complaint about a previous order, catering or large party orders, or when the "
        "caller insists on speaking to a human. Do not use for ordinary menu, price, hours "
        "or location questions."
    ),
    "transfer_destination": {"type": "predefined", "number": TRANSFER_TARGET},
    "transfer_option": {
        "type": "cold_transfer",
        "show_transferee_as_caller": False,
    },
}

payload = {
    "general_prompt": new_prompt,
    "general_tools": [tool],
}

json.dump(payload, open(out_path, 'w', encoding='utf-8'), ensure_ascii=True, indent=2)

print("target        :", TRANSFER_TARGET)
print("prompt before :", len(prompt))
print("prompt after  :", len(new_prompt))
print("added         :", len(new_prompt) - len(prompt), "chars")
print("tools         :", len(payload['general_tools']))
print("non-ascii in prompt:", sum(1 for c in new_prompt if ord(c) > 127))
