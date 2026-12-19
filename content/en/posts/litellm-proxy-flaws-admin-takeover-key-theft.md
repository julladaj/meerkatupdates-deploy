---
title: "Critical LiteLLM proxy flaws let any valid key seize admin control and read AI provider keys"
date: 2026-12-18T19:02:23+07:00
lastmod: 2026-12-18T19:02:23+07:00
draft: false
images: ["images/litellm-proxy-flaws-admin-takeover-key-theft-480.webp", "images/litellm-proxy-flaws-admin-takeover-key-theft-800.webp", "images/litellm-proxy-flaws-admin-takeover-key-theft-900.webp"]
image_credit:
  description: "News illustration from The Hacker News, modified with a Thai-language headline overlay"
  credit: "Original image: The Hacker News; modified by meerkatupdates (Thai headline band added); license: not stated by source, image copyright with The Hacker News or its original rights holder"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Modified from The Hacker News original: Thai-language headline band added at the bottom, other image content unaltered; resized and exported as WebP"
  source: "https://thehackernews.com/2026/12/critical-litellm-proxy-flaws-enable.html"
categories: ["AI"]
tags: ["LiteLLM", "AI gateway", "GHSA-6g5v-v6mm-qqfv", "GHSA-pr9m-xfj5-j534", "GHSA-w3rf-r5cc-8jcg", "credential exposure", "privilege escalation", "open source", "MCP"]
description: "The maintainers of LiteLLM, the open-source AI gateway that sits between a company's applications and its AI model providers, disclosed five security advisories on December 18, two of them critical. Together the flaws let a caller with any valid key take full administrative control of the proxy and read the secrets it holds, including the API keys of the AI providers behind it and the proxy's master key. The fixes are in releases 1.108.33, 1.112.9, 1.113.7 and 1.114.1, and none of the five advisories carries a CVE identifier."
summary: "The 9.9-rated flaw is a request-body checking bypass: a form Content-Type header in mixed case makes the proxy authenticate against an empty body while the handler reads the same body as JSON, so any virtual key, even one limited to a single model, can make the proxy send a provider request to an attacker-chosen address with the provider API key and read the proxy's environment variables including the master key. The 9.8-rated flaw is the no-key route to an escalation chain in which spend-log query injection creates a proxy_admin user and a custom_code guardrail escapes its sandbox to run commands as the proxy process; the project credits that chain to Paul with Claude, Anthropic."
---

The maintainers of LiteLLM, the open-source AI gateway that sits between a company's applications and its AI model providers, disclosed five security advisories on December 18, two of them critical. Together the flaws let a caller with any valid key take full administrative control of the proxy and read the secrets it holds, including the API keys of the AI providers behind it and the proxy's master key. The fixes are in releases 1.108.33, 1.112.9, 1.113.7 and 1.114.1, and none of the five advisories carries a CVE identifier.

## What LiteLLM is and why these flaws matter

LiteLLM is an open-source AI gateway, a proxy server that sits between a company's applications and the AI model providers it uses. It holds the providers' API keys and issues its own limited keys, called virtual keys, to callers. A caller with any virtual key can spend the company's AI budget; a caller with the master key runs the whole gateway. The five advisories published December 18 describe flaws in how the proxy checks requests, and two of them are rated critical at 9.9 and 9.8 out of 10 under CVSS 3.1.

## The 9.9 flaw: one header case bypass, provider keys and the master key

The highest-rated flaw (GHSA-6g5v-v6mm-qqfv, CVSS 9.9) is a request-body checking bypass. The proxy reads each request body twice, once at authentication to apply the key's restrictions and the request body checks, and again in the route handler. The two reads did not agree on how to treat the Content-Type header. For a form content type written in mixed case, the authentication step read the body as empty, while the route handler read the same body as JSON, so the checks that reject fields a caller is not allowed to set ran against an empty body and the handler then used the fields. Only routes that read the body again in the handler were affected.

The impact, per the advisory: a caller with any valid virtual key, including one limited to a single model, can have the proxy send a provider request to an address of their choosing, with the provider API key configured for the model, so the caller receives that key. The same request can be pointed at internal hosts that only the proxy can reach, and the caller can read the proxy's environment variables, including the master key, the database URL and cloud credentials. "With the master key the caller has full admin access to the proxy," the advisory says. The fix makes authentication read the body the same way the route handler does; setting general_settings.parse_request_body_like_route to false restores the old behavior and reintroduces the issue.

## The 9.8 flaw: no key needed on older versions

The second critical path (GHSA-pr9m-xfj5-j534, CVSS 9.8) needed no key at all on older versions. It is the unauthenticated route to the escalation described in a third advisory: the maintainers closed it separately and earlier, in releases 1.108.21 and 1.111.1, than the rest of the fixes, in order to reduce risk. That advisory states plainly: "This advisory is not a separate vulnerability," and covers how to reach the same injection step from a request that failed authentication.

## The escalation chain: spend logs to admin to code execution

The third advisory (GHSA-w3rf-r5cc-8jcg, rated high, 8.8) describes the authenticated escalation. A caller who holds any valid virtual key could escalate to proxy_admin and from there run code inside the LiteLLM container, on any proxy that has a database configured and its logging left at the default. The escalation had two steps. First, the proxy wrote some request fields into its spend logs without checking their types, and a crafted value in one of those fields could change the database query the proxy ran, letting the caller create a proxy_admin user and a virtual key for it. Second, a proxy_admin could create a custom_code guardrail whose code escaped the sandbox it runs in and executed commands as the proxy process. That exposes the master key, salt key, database URL and provider credentials in the process environment. "The access stays within the LiteLLM container," the maintainers said. The fix keeps spend-log values to the types their columns declare and passes only plain values to custom_code guardrail code.

The project credits the escalation chain and its no-key route to "Paul with Claude, Anthropic," per the advisory credit line, an AI-assisted discovery; the credential-exposure flaw is credited to jakored1.

## The two remaining high flaws: forged spend and a discovery-document redirect

The fourth advisory (GHSA-9wxp-g93x-vmcv, 8.2) is a spend-forgery flaw: a request rejected at authentication could carry a guardrail cost of the caller's choosing in its body, and the proxy recorded that amount as spend even though the request failed. Where a proxy-wide budget is set with litellm_settings.max_budget, the forged spend can exceed it, and the proxy then rejects model requests from every key, including the master key, until the budget period resets or an admin corrects the records; the caller can repeat this after each reset. Proxies without a database are not affected, and without that budget setting the harm is wrong spend records.

The fifth advisory (GHSA-p8hg-wgxh-3m7x, 7.5) concerns Model Context Protocol (MCP) servers, which connect outside tools to the models the proxy serves. Where such a server uses OAuth and leaves its endpoints to discovery, the proxy took the token and registration endpoints from the server's own discovery document without checking where they pointed, including on routes that need no LiteLLM key. An attacker needs an OAuth MCP server on the proxy that relies on discovery and that they run or have compromised; with that in place, any caller who can reach the proxy could have it send requests to internal services or to its cloud metadata address and read the responses, which may include cloud credentials for the proxy's instance role. Proxies with no such server are not affected.

## Versions, embargoes and stopgaps

The full set is fixed in releases 1.108.33, 1.112.9, 1.113.7 and 1.114.1. A separate proxy advisory published earlier this week already listed 1.114.0 as a fixed version, and that release is itself inside the new affected range, so a proxy that upgraded to 1.114.0 this week still needs 1.114.1. The earlier releases 1.108.21 and 1.111.1 closed only the no-key route; a proxy on either is still affected by the other four advisories.

Four of the five advisories say the issues were under a two-week embargo, with the fix available only in images from the project's private registry during that time; deployments on v1.108.23-lts-enterprise.1, v1.112.1-enterprise.1 or a later private image already have it. Those image tags are not public package releases, and the public fixes are the four versions above.

Deployments that cannot upgrade yet have stopgaps, each with a cost: reject requests whose Content-Type media type is not written in lowercase at a reverse proxy or load balancer in front of LiteLLM; set disable_spend_logs and disable_error_logs to true and avoid the custom_code guardrail, though turning off error logs also closes the spend-forgery path while the proxy stops recording failed requests; and set each OAuth MCP server's endpoints explicitly instead of relying on discovery, removing servers you do not run or trust.

## Caveats

The advisories do not say whether any of the flaws have been exploited, nor do they say whether upgrading removes access an attacker may already have gained, such as an administrator account created through the escalation. The five GHSA pages were fetched in full for this draft except the two high-rated spend-forgery and MCP advisories, whose titles and publication dates come from the project's advisory index and whose details come from The Hacker News report. Attackers have moved fast on LiteLLM flaws before: in April, a critical SQL injection in the proxy came under exploitation in the wild within about 36 hours of becoming public. That history is separate from the issues disclosed today, and so is October's supply-chain compromise, in which a compromised release pipeline pushed a malicious LiteLLM version to public registries.

## Sources

- [The Hacker News: Critical LiteLLM Proxy Flaws Enable Admin Takeover and AI Provider API Key Theft](https://thehackernews.com/2026/12/critical-litellm-proxy-flaws-enable.html): fetched in full; December 18, 2026 report by Swati Khandelwal, including the advisory scores, version lists, embargo details, stopgaps and the April and October history
- [GHSA-6g5v-v6mm-qqfv: Mixed-case form Content-Type header lets any virtual key bypass request body checks and read the proxy's credentials](https://github.com/BerriAI/litellm/security/advisories/GHSA-6g5v-v6mm-qqfv): fetched in full; primary source for the 9.9 flaw, affected and patched versions, impact, workaround, CVSS vector and credit
- [GHSA-pr9m-xfj5-j534: Unauthenticated proxy_admin takeover via failed-authentication spend-log query injection](https://github.com/BerriAI/litellm/security/advisories/GHSA-pr9m-xfj5-j534): fetched in full; primary source for the 9.8 no-key route, its earlier separate fix and the Paul with Claude, Anthropic credit
- [GHSA-w3rf-r5cc-8jcg: Authenticated spend-log query injection yields proxy_admin, and a custom_code guardrail escapes its sandbox to the container](https://github.com/BerriAI/litellm/security/advisories/GHSA-w3rf-r5cc-8jcg): fetched in full; primary source for the 8.8 escalation chain, its two steps, impact and workaround
- [BerriAI/litellm security advisories index](https://github.com/BerriAI/litellm/security/advisories): fetched in full; publication dates and severity labels for all five December 18 advisories, including GHSA-9wxp-g93x-vmcv (spend forgery) and GHSA-p8hg-wgxh-3m7x (MCP discovery redirect), whose details come from the THN report

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 18, 2026 · Last updated: December 18, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).