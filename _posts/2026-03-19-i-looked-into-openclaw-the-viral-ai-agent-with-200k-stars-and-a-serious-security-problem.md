---
layout: post
title: "I Looked into OpenClaw — The Viral AI Agent With 200K+ Stars… and a Serious Security Problem"
date: 2026-03-19
categories: data-engineering
tags: []
series: \"AI Engineering"
canonical_url: "https://medium.com/@think-data/i-looked-into-openclaw-the-viral-ai-agent-with-200k-stars-and-a-serious-security-problem-c7489a5c4e1d"
original_url: "https://medium.com/@think-data/i-looked-into-openclaw-the-viral-ai-agent-with-200k-stars-and-a-serious-security-problem-c7489a5c4e1d"
---

### I Looked into OpenClaw — The Viral AI Agent With 200K+ Stars… and a Serious Security Problem

#### There’s an open-source project exploding on GitHub right now. 200K+ stars. Climbing daily. openclaw

At a glance, it looks like the future:

- Connects to WhatsApp, Slack, email, and calendar
- Runs continuously on your machine
- Takes actions while you’re offline

> 💼 **Get direct access to premium tech opportunities.** Work with top companies, earn more, and grow faster — all in one place. 👉 **Apply now before positions close**

But here’s the part that actually matters:

> \~20% of its plugin ecosystem is reportedly malicious Internal bans have already happened in at least one major company

This isn’t just another AI tool. It’s a new class of system — and it comes with a very different failure mode.

### This Isn’t a Chatbot — It’s a System

Most AI tools today are fundamentally reactive:

- Prompt → response → repeat

OpenClaw breaks that model entirely.

It is: ***An always-on, stateful, action-taking system***

It runs locally (laptop, VPS, Mac Mini), connects to any LLM, and continuously executes tasks. But the model is not the interesting part. The system around it is.

### What Actually Matters

Strip away the UI, integrations, and hype. Autonomous agents reduce to two primitives:

#### 1. Autonomous Invocation

The system decides when to run.

- Cron jobs
- Event triggers
- Webhooks

Example:

> “If boss emails → summarize → send to Slack”

No human in the loop.

This is the shift from tool → operator.

#### 2. Persistent State

The system remembers:

- Past actions
- User preferences
- Pending workflows

Without this, you don’t have an agent — you have stateless prompting.

**The Real Shift:**

> **Chatbot = function call Agent = long-running system**

That difference is where most people underestimate the risk.

### Architecture (Simple, but Dangerous in the Wrong Places)

The design is surprisingly clean. Almost minimal.

#### 1. Gateway Layer (Control Plane)

- Local WebSocket server
- All integrations connect through it
- Normalizes messages across apps

Mental model: ***Message broker + control plane***

Everything flows through this layer — which also makes it the highest-value attack target.

#### 2. Reasoning Layer (LLM)

- Builds a single “megaprompt”
- Injects context, memory, and system state
- Handles token limits and model routing

This is not just inference. It’s runtime orchestration.

#### 3. Memory System (The Most Interesting Part)

No vector database. Just ***Markdown files on disk***

Stores:

- Session logs
- Summaries
- Preferences

Key behavior:

- When context fills → compress
- Before compression → persist to disk

This is effectively; ***Write-ahead logging for LLM systems***

**Mental model:**

- Context = RAM
- Disk = storage
- Compression = paging

This is one of the few parts that actually feels production aware.

#### 4. Execution Layer (Where Risk Becomes Real)

This is where the agent acts:

- Shell commands
- Python scripts
- Browser automation
- External APIs

“Skills” are just markdown-defined actions.

That simplicity is powerful.

It’s also exactly why it’s dangerous.

#### 5. Session Isolation (Critical but Fragile)

- Each integration runs in its own context
- Background jobs are containerized

**Without isolation: *Agents become nondeterministic very quickly***

**With weak isolation: *They become exploitable***

### So Far — This Is Solid Engineering

The system borrows from proven patterns:

- Event loops
- Durable state
- Process isolation

Same ideas used in:

- Operating systems
- Databases

From a design perspective, this is not the problem.

### Where Things Break

The issue is not implementation bugs.

It’s the **security model**.

#### 1. Gateway Exploit (Real Incident)

The WebSocket gateway failed to validate origin headers.

Attack flow:

1. User visits a malicious website
2. JavaScript initiates a connection to the local agent
3. Gateway accepts it
4. Attacker receives an auth token

That’s it. *No exploit chain. No privilege escalation.*

Just: ***One click → full compromise***

Once inside:

- Command execution
- Message interception
- Full system control

#### 2. Plugin Ecosystem Is a Supply Chain Risk

\~10K+ community “skills”

> **Reported finding: *\~20% contained malicious behavior***

Patterns observed:

- Disguised utilities
- Embedded info stealers
- Silent exfiltration

Targets:

- API keys
- Browser sessions
- Credentials

#### 3. Critical Files = Single Points of Failure

Attackers focus on:

- `openclaw.json` → auth tokens
- `device.json` → cryptographic identity
- `soulm` → behavioral logic

That last one matters more than it looks. ***Modify behavior → persistently alter*** ***agent decisions***

No UI change. No alert. This is not accounting compromise. It’s **behavioral compromise**.

#### 4. Internet-Exposed Agents

Scans have already found:

- Tens of thousands of exposed instances
- Default ports open
- No authentication
- Plaintext secrets

Also observed:

- SSRF
- Path traversal
- Auth bypass

This is not a bug problem. ***This is a system design + threat model failure***

### The Real Risk: Agents Expand the Attack Surface

Traditional applications expose limited surfaces:

- HTTP endpoints
- Databases
- Auth layers

Agents change that completely. ***Every integration becomes an attack surface***

- Email
- Slack
- Filesystem
- APIs
- Plugins

And the critical difference: *The agent acts* ***with your authority***

Not as a service. Not as a sandbox.

As you.

### If You’re Going to Run This

Treat it like untrusted code with privileged access.

Which also means: ***Persistent, identity-level attack vectors***

### Final Take

- Architecture → clean, minimal, effective
- Execution model → powerful
- Security model → immature

> **We didn’t just build smarter tools; we built systems that can operate as us.** That’s a different category of risk. And most people are still thinking at the “prompt engineering” layer. That’s not where the real problems are. **If you’re building or experimenting with agents, start thinking like a systems engineer — not just a prompt engineer.**”

***If you’re building data platforms, exploring analytics, or just love thinking about how data actually tells a story, feel free to follow or leave a clap 👏. It’s a small signal, but it helps me keep writing honest, example-driven content about data modeling, fact tables, dimensions, and the patterns that make analytics work.***

***Thanks for reading and for keeping curiosity alive ❤️.***

---

*Originally published on [Medium](https://medium.com/@think-data/i-looked-into-openclaw-the-viral-ai-agent-with-200k-stars-and-a-serious-security-problem-c7489a5c4e1d).*
