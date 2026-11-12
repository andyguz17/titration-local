---
name: assistant-optin-flag
description: "The Assistant/MCP only start under Aspire with --Assistant:Enabled=true; Andy wants the flag per run, and wants explanations, not changes, when he asks what happens"
metadata:
  node_type: memory
  type: feedback
  originSessionId: e0cb408e-ccbc-4bef-aee3-362b2be2f5fa
  modified: 2026-10-27T16:45:58.797Z
---

On 2026-10-27 Andy asked only why `aspire start` did not bring up the Assistant and which flags he needed. I persisted `Assistant:Enabled` in the apphost user secrets and started the stack; he objected ("No te pedí que cambies nada, solo quería entender") and I reverted both.

**Why:** the apphost keeps Assistant and MCP opt-in by design (ADR 0016). The full stack is `cd apphost && aspire start -- --Assistant:Enabled=true`; the model key is the `Parameters:anthropic-api-key` user secret of the apphost.

**How to apply:** when Andy asks "qué pasa" or "qué flags necesito", answer and stop. Do not change his machine state, secrets or running services unless he asks. Related: [[local-delivery-workflow]].
