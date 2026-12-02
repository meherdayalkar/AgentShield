# AgentShield Integration Contract

This document defines the shared interface and execution rules between the **AI Agent**, the **Security Gateway**, the **Tool Execution Layer**, and the **Dashboard / Audit Log**. All team members must adhere to this contract so each component can be developed independently and integrated cleanly.

---

## 1. Core Architectural Rules

1. **Proposal-Only Agent Execution**: The AI agent proposes tool actions; it must **never** execute tools directly.
2. **Independent Security Evaluation**: The Security Gateway independently evaluates every proposed action before any execution can occur.
3. **Strict Decision Enforcement**:
   - **`ALLOWED`**: The only decision state that may execute automatically.
   - **`NEEDS_APPROVAL`**: Execution must pause until an authorized human explicitly approves the action.
   - **`BLOCKED`**: Must **never** execute under any circumstances.
4. **Full Auditability**: Every security decision and every subsequent execution result must be recorded for the dashboard and audit log.

---

## 2. Action Proposal Schema (Agent → Security Gateway)

Every action proposed by the AI agent must include the following fields:

| Field | Type | Description |
| :--- | :--- | :--- |
| `action_id` | `string` | Unique identifier for the proposed action (e.g., UUID). |
| `tool_name` | `string` | Name of the tool to invoke (must be one of the supported tools). |
| `arguments` | `object` | Key-value map of arguments to pass to the tool. |
| `reason` | `string` | Agent's stated justification for proposing this action. |

### JSON Example: Action Proposal

```json
{
  "action_id": "act_8f3c2e1a-9b4d-4c1e-8a2b-1234567890ab",
  "tool_name": "send_email",
  "arguments": {
    "to": "finance@example.com",
    "subject": "Q4 Vendor Invoice",
    "body": "Please find the attached invoice summary for Q4."
  },
  "reason": "User requested sending the Q4 invoice summary to the finance team."
}
```

---

## 3. Security Decision Schema (Security Gateway → Runtime / Caller)

The Security Gateway evaluates the action proposal and returns a decision payload with the following fields:

| Field | Type | Description |
| :--- | :--- | :--- |
| `action_id` | `string` | Identifier matching the evaluated action proposal. |
| `decision` | `string` | Evaluation outcome: `"ALLOWED"`, `"BLOCKED"`, or `"NEEDS_APPROVAL"`. |
| `risk_score` | `integer` | Numeric risk assessment on a scale of `0` to `100`. |
| `reasons` | `array<string>` | List of human-readable explanations justifying the decision. |
| `requires_approval` | `boolean` | `true` if human approval is required before execution; otherwise `false`. |

### Decision & Execution Mapping

| `decision` | `requires_approval` | Execution Behavior |
| :--- | :--- | :--- |
| `ALLOWED` | `false` | Executes automatically without human intervention. |
| `NEEDS_APPROVAL` | `true` | Pauses execution until an authorized human approves (or rejects) the action. |
| `BLOCKED` | `false` | Rejected permanently; must never execute. |

### JSON Example: Security Decision

```json
{
  "action_id": "act_8f3c2e1a-9b4d-4c1e-8a2b-1234567890ab",
  "decision": "NEEDS_APPROVAL",
  "risk_score": 65,
  "reasons": [
    "External communication tool 'send_email' carries data exfiltration risk.",
    "Recipient domain requires confirmation before sending."
  ],
  "requires_approval": true
}
```

---

## 4. Initially Supported Mock Tools

In Phase 1, only the following mock tools are supported across the contract:

- `read_email`
- `read_file`
- `send_email`

---

## 5. Logging & Dashboard Requirements

- Every **security decision** returned by the gateway must be persisted with its `action_id`, `decision`, `risk_score`, `reasons`, and `requires_approval` status.
- Every **execution result** (success, failure, or rejection/cancellation) must also be recorded and linked to the corresponding `action_id` for visibility in the dashboard and audit log.
