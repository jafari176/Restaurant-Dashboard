# Al Quds Retell — rollback / change recipe (2026-12-08)

agent_e437be6e2ba3b62dd215cc81e3  "Al Quds Grill Order Assistant"
llm_4122e6e9b983ac6e6c48fb4dbad5
phone +14388391071 -> inbound_agents[0].agent_version = "latest_published"

v0 = pre-transfer (no tools)
v1 = transfer_to_restaurant -> +15146831515 (cold transfer)   <- LIVE

## Roll back to v0
curl -X POST https://api.retellai.com/publish-agent-version/agent_e437be6e2ba3b62dd215cc81e3 \
  -H "Authorization: Bearer $RETELL_KEY" -H "Content-Type: application/json" \
  -d '{"version":0}'
The phone follows latest_published, so no phone change is needed.

## Change the transfer number
1. POST /create-agent-version/{agent_id}  body {"base_version":1}   -> new draft N (+ LLM version N)
2. PATCH /update-retell-llm/{llm_id}?version=N  with general_prompt + general_tools
3. POST /publish-agent-version/{agent_id}  body {"version":N}

## Gotchas learned the hard way
- PATCH /update-retell-llm WITHOUT ?version= hits the published LLM -> 400 "Cannot update published LLM".
- There is NO create-retell-llm-version endpoint. LLM versions are created implicitly
  by create-agent-version; the new agent draft points at a matching new LLM version.
- list-agents / list-phone-numbers now return {"items":[...]}, not a bare array.
- Always json.dump(..., ensure_ascii=True) or the French accents double-encode.
