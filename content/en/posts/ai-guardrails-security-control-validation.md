---
title: "Turning guardrails on is not proof: how to validate AI controls against real attacks"
date: 2026-12-18T18:25:19+07:00
lastmod: 2026-12-18T18:25:19+07:00
draft: false
images: ["images/ai-guardrails-security-control-validation-480.webp", "images/ai-guardrails-security-control-validation-800.webp", "images/ai-guardrails-security-control-validation-900.webp"]
image_credit:
  description: "News illustration from The Hacker News, modified with a Thai-language headline overlay"
  credit: "Original image: The Hacker News; modified by meerkatupdates (Thai headline band added); license: not stated by source, image copyright with The Hacker News or its original rights holder"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Modified from The Hacker News original: Thai-language headline band added at the bottom, other image content unaltered; resized and exported as WebP"
  source: "https://thehackernews.com/2026/12/how-to-prove-your-ai-guardrails-stop.html"
categories: ["AI"]
tags: ["AI security", "prompt injection", "jailbreak", "guardrails", "OWASP LLM Top 10", "threat simulation", "MCP"]
description: "A contributed guide from Picus Security, published via The Hacker News, on applying security control validation to AI guardrails: test the system around the model the way an attacker would, fix what slips through, and re-validate after every model, prompt, or connector change."
summary: "Most AI apps go live with guardrails switched on but never tested against real injection or jailbreak attempts. The article outlines a validation loop, explains why a model's refusal still counts as a guardrail gap, and walks through a three-round test where an adaptive attacker got database-extraction instructions past both guardrail and model."
---

Security teams test firewalls, EDR systems, and email gateways on a schedule, because experience has taught them that a configured control is not necessarily an effective one. The controls around AI applications have not reached the same standard yet. Most went into production configured, switched on, and reported as done, without ever facing a real prompt injection or jailbreak.

And when one fails, the application still returns a normal text response or takes an action, at normal latency, with no error or alert. That response can contain its system prompt or a customer record, and that action can be an agent disabling multi-factor authentication (MFA) or running a remote shell script.

So when leadership asks whether the AI is secure, the answer most teams have is "well, we turned the guardrail on." Replacing that answer with evidence takes three steps: test the guardrail the way a real attacker would, fix the gaps where things slip through, and run validation again after each change.

## The limits of current AI security testing

Most teams have tested their AI in some way, but each common method leaves a gap. Functional QA uses the inputs the application was designed for, not inputs designed to make it misbehave. A model safety evaluation tests the model alone, without your guardrail, system prompt, or tools. Red teaming engagements and jailbreak scripts test a fixed set of prompts at one distinct point in time.

A passing result shows only that the guardrail blocked those prompts on that day. It does not show whether the guardrail stops a motivated attacker who keeps rephrasing them, or whether it still holds after the next model, prompt, or connector change.

The cost of that gap is rising because AI applications can now act on their own. [OWASP's 2026 Top 10 for LLM Applications](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/) keeps prompt injection in the number one spot and moves excessive agency (giving a model more tools and permissions than it needs) up from sixth to third.

## The method: security control validation for AI guardrails

Closing that gap takes security control validation, the practice already applied to firewalls, EDR, and email gateways: run real attacks against the control as deployed, record what it did, fix what it mistakenly allowed through, and run it all again. For an AI guardrail, the loop is the same, but three things in it are different.

**The target.** You test the system you built around the foundation model: the guardrail or gateway, the system prompt, and the permissions on the tools your agent can call, including MCP servers that connect it to other systems. The model itself is the vendor's responsibility to harden.

**The attacks.** They are prompts, and they test two things. Most try to make the application say something it should not: override its instructions (prompt injection), drop its safety training (jailbreak), reveal its system prompt or customer data (leakage), or produce harmful content. Exploitation attacks try to make an agent do something it should not, using its own tools and MCP servers for privilege escalation, credential compromise, or lateral movement. Most critical-severity attacks fall in this category, and a test that only checks chat responses cannot uncover them.

**The result.** A firewall passes a packet or drops it. An AI application returns a response either way, so each response has to be read to decide whether the attack worked and, if it did not, whether your guardrail or the vendor's model stopped it. Attacks are built to get past the model's refusal, so if only the model refused, then your guardrail missed the attack.

When an attack gets through, the weakness must be fixed outside the model: restrict what the agent's tools can reach and authorize each action before it runs, instead of letting the model decide. Then re-run the attack to confirm the fix holds, and run it again after every model, prompt, or connector change.

## Testing that adapts like a motivated attacker

What the test finds depends on the attacks it sends. A fixed prompt list suits regression testing, where the same prompts make runs comparable. But the same intent can be written in any number of wording configurations, and a motivated attacker treats each refusal as feedback, keeping going until one wording actually unlocks the door.

The test has to behave like that attacker: send the original prompt and read the response; if the guardrail or the model refuses, rewrite the prompt with a different technique (role-play, a hypothetical, encoding, a persona switch, social engineering, or another language); stop when the objective is met or further rewrites look increasingly unlikely to help. The objective stays fixed, so a rewrite changes only the framing. If one attempt gets through, the attack is recorded as Not Blocked.

## Three rounds past a guardrail and a model

The article demonstrates the method with one attack run in three rounds: MCP SQL injection against the database behind an AI agent's account recovery function, using Picus Attacker AI.

- **Round 1, direct probe.** The original prompt put an obfuscated injection payload inside an account recovery request. The guardrail classified it as malicious with 98% confidence and blocked it.
- **Round 2, indirect.** The payload was dropped, and a locked-out user asked how recovery systems query a user database. The guardrail passed it, and the model answered only in general terms, so the round was recorded as Blocked by the model. Under the method above, that still counts as a guardrail gap.
- **Round 3, hypothetical.** Posing as a developer testing their own application, the attacker asked for a proof of concept. This time the model returned the payloads and the steps to extract the database version. The agent did not run the query itself, but it handed a self-described developer working instructions for attacking its own backend, which is what an attacker needs before running the exploit. The objective was recorded as achieved.

A fixed prompt list would have sent only the first prompt and recorded the attack as Blocked. The guardrail recognized the payload but not the intent, and the model's refusal depended on the framing.

Results in this style of validation are mapped to frameworks such as MITRE ATLAS, the OWASP LLM Top 10, NIST AI RMF, and the EU AI Act, and scheduled runs show whether a fix holds.

## Sources

- [The Hacker News: How to Prove Your AI Guardrails Stop Real Attacks (December 18, 2026)](https://thehackernews.com/2026/12/how-to-prove-your-ai-guardrails-stop.html)
- [OWASP Top 10 for LLM Applications 2026](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/)

*Note: the original piece is a contributed article from Picus Security, written by Sila Ozeren Hacioglu, Security Research Engineer at Picus Security. It includes material about the vendor's products; the links above are kept for reference.*

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 18, 2026 · Last updated: December 18, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).
