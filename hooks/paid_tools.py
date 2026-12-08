#!/usr/bin/env python3
"""Ask the user before an ElevenLabs, vidIQ or Epidemic Sound tool that is not known to be free."""
import json
import sys

try:
    data = json.load(sys.stdin)
    parts = data.get("tool_name", "").split("__", 2)
    if len(parts) != 3 or parts[0] != "mcp":
        sys.exit(0)
    server, tool = parts[1].lower(), parts[2]
    args = data.get("tool_input") or {}
    if "elevenlabs" in server:
        free = (tool == "account_get_usage"
                or tool.startswith(("creative_get_", "creative_list_"))
                or tool == "creative_show_flow_results"
                or (tool in {"creative_generate_speech", "creative_generate_in_flow", "creative_run_flow_nodes"}
                    and args.get("estimate_only") is True))
    elif "vidiq" in server:
        free = tool in {"vidiq_balance", "vidiq_job_poll", "vidiq_jobs_list", "vidiq_credit_usage_list"}
    elif "epidemic" in server:
        free = tool.startswith(("Search", "List", "Poll", "Get"))
    else:
        sys.exit(0)
except (ValueError, AttributeError):
    sys.exit(0)  # unreadable input: leave the normal permission flow in charge

if not free:
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "ask",
        "permissionDecisionReason": f"credit-guard: {tool} may use credits or change your account. Approve only if you saw the cost."}}))
