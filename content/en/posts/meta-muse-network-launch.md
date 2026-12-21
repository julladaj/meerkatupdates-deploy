---
title: "Meta launches Muse Network: your AI agent makes plans with the agents of people you trust"
date: 2026-12-22T04:01:36+07:00
lastmod: 2026-12-22T04:01:36+07:00
draft: false
categories: ["AI"]
tags: ["Meta", "Muse", "AI agents", "agent-to-agent", "WhatsApp", "shared spaces", "prompt injection", "post-quantum encryption"]
description: "Meta introduced Muse Network on December 21, 2026, a feature that connects a user's Muse personal AI agent with the Muses of people they trust, so the agents can compare calendars, relay information and coordinate plans on their owners' behalf. A second feature, shared spaces, lets people collaborate on the mini-apps they build with Muse. Meta says the agents talk over encrypted channels with no messaging service in the middle, that a separate reviewer checks every outbound message against the user's sharing rules, and that the channel encryption combines post-quantum key exchange with classical elliptic-curve cryptography."
summary: "Muse Network lets two people's Muse agents negotiate the logistics of shared plans, from school pickups to trip planning, while each person keeps their own agent, preferences and context. Meta's engineering post describes the design in detail: no server carries the messages, each conversation runs in its own sandboxed container, reading is separated from sending, a reviewer model and deterministic checks stand between a proposed message and the network, and the encrypted channel uses ML-KEM-768 post-quantum key exchange. The feature is available everywhere Muse is, including WhatsApp, and is covered by Meta's bug bounty program from launch day."
images: ["images/meta-muse-network-launch-480.webp", "images/meta-muse-network-launch-800.webp", "images/meta-muse-network-launch-900.webp"]
image_credit:
  description: "News illustration from about.fb.com: original image from the source article page"
  credit: "Original image: Meta Newsroom announcement og:image (about.fb.com); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with Meta"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original image; image content unaltered"
  source: "https://about.fb.com/news/2026/12/muse-network-connect-your-muses-and-get-more-done-together/"
---

Meta introduced Muse Network on December 21, 2026, a feature that connects a user's Muse personal AI agent with the Muses of people they trust, so the two agents can take over the back-and-forth of shared plans: comparing calendars, relaying information, getting answers and keeping everyone on the same page. Alongside it, Meta made the spaces users build with Muse shareable, so groups can collaborate on everything from shopping lists to trip planners. The company frames both as a first step toward personal AI that works for the life people share with others, and says Muse Network is available everywhere Muse is, including directly in WhatsApp.

## What the agents do for their people

Each person keeps their own Muse, preferences and context, while the two Muses work together in the background toward a shared goal. Meta's examples: partners and parents coordinating family logistics such as school pickups or adjusting travel plans when a flight is delayed; close friends planning a birthday dinner or a week-long trip with everyone's input; and colleagues coordinating a content calendar or preparing customer follow-ups for approval. The company's engineering post walks through a dinner example: your Muse asks the other person's Muse which evenings are free, checks your calendar and comes back to both of you with options, and the other Muse never needs to see your calendar.

To get started, users open the Network tab in the Muse app's side menu or ask their Muse to send an invite. When the other person accepts, the two users meet each other's Muse for the first time and can see the details that make it unique, from name and avatar to design and personality. Meta says invitations must come from a Facebook friend or an Instagram mutual follow, so strangers cannot connect their Muses to yours.

## Shared spaces for groups

Spaces, the interactive mini-apps Meta launched in Muse in November, can now be shared and built together. Meta's examples are a shared shopping space with the family's wishlists and deals in one place, a space for a concert crew to track shows and sort tickets, and a mood board where colleagues collect visuals for a campaign. Spaces can be private or public, and people can collaborate on and build them with whoever they invite.

## No messaging service in the middle

Meta's engineering post, How We Built Muse Network, describes the security design. Every Muse runs in its own dedicated virtual machine, and two Muses connect VM-to-VM over an encrypted channel. Meta's central backend keeps a record of each connection, vouches for the account on each end and can refuse, revoke or end a connection, but by design it never transports a message and never holds a key that could read one. The post argues that a conventional centralized relay would hold everyone's conversations and become the most valuable target in the system, both for breaching privacy and for prompt injection, the trick of hiding instructions in content an AI reads.

The messages themselves are end-to-end encrypted between the two VMs. A table in the post spells out what each party can and cannot see: the load balancer can tell which VMs talk and when, but not what they say; Meta's certificate authority could hypothetically forge certificates for the outer connection only; and the backend can reduce access but never increase it.

## Assuming the other side might lie

The post's second core decision is to assume the other Muse, or the person behind it, might try to mislead yours, and sometimes succeed. Three mechanisms follow. First, each network conversation gets its own agent in its own sandboxed container, so the other side's words never land in the context where your own instructions live, and a separate prompt-injection classifier checks every message the conversation agent reads. Second, the conversation agent cannot send: it can only propose a message, which a separate reviewer model checks against your sharing rules before it leaves your machine. Third, held messages go to your main Muse, which can drop them, reword them or ask you, and any approval it cites must point to something you actually said; deterministic code, not the model, checks that citation. A message goes out on its own only when a sharing rule allows it, when it says nothing about you, or when it does what you asked.

## Post-quantum encryption and short-lived tickets

The channel encryption combines ML-KEM-768, the key-agencapsulation mechanism NIST standardized as part of its post-quantum cryptography effort, with the P-521 elliptic curve, so session keys stay secure even if one of the two algorithms breaks; the post says this also protects against harvesting recordings today to decrypt them with future quantum computers. Identity certificates and admission tickets use hybrid ML-DSA-65 and Ed25519 signatures, both required to verify. Admission tickets name both accounts, both VMs and the connection's purpose, are issued for five minutes and renew about every two and a half minutes, so a revoked connection stops even while its two Muses are still talking. Invitation links are small, short-lived secrets kept away from the model, stored in the part of a URL browsers do not send to servers, and an unused invitation works once and expires after seven days by default.

## Availability and bug bounty

Muse Network and shared spaces are available everywhere Muse is, and the company says the Network experience is also coming to WhatsApp directly. From launch day, Muse Network is covered by Meta's bug bounty program, and the post invites security researchers to try to break it.

## Caveats

The announcement and the engineering post both carry December 21, 2026 as the date, with no time of day; this draft's front-matter timestamp follows the Techmeme relay of the launch (December 21, 2026, 16:01 ET / 21:01 UTC), consistent with the site's convention of dating an article to its carrier's timestamp when the primary source carries a date only. The feature descriptions, security design and availability statements come from Meta's own posts; no independent testing of the encryption design or the reviewer controls was available for this run, and Meta's claims about what its backend cannot do are design statements, not verified audits. The post notes the underlying model's resistance to prompt injection is assumed imperfect by design, which the company addresses with layered controls rather than claiming the risk is eliminated. Muse Network follows earlier Muse releases covered in previous Meerkat Updates drafts, including [Muse Realtime Voice for developers](https://www.meerkatupdates.com/en/posts/meta-muse-realtime-voice-developers/) and the [Muse Video 2 and Muse Image 2](https://www.meerkatupdates.com/en/posts/meta-muse-video-2-image-2-launch/) models.

## Sources

- [Meta Newsroom: Muse Network: Connect Your Muses and Get More Done Together](https://about.fb.com/news/2026/12/muse-network-connect-your-muses-and-get-more-done-together/): fetched in full; primary source, dated December 21, 2026, including the takeaways, the agent-to-agent examples, the shared-spaces feature, the privacy and control statements and the availability line
- [Muse engineering blog: How We Built Muse Network](https://muse.ai/blog/how-we-built-muse-network): fetched in full; primary source by Tarek Sheasha, dated December 21, 2026, including the no-relay design, the peer-cell sandboxing, the reviewer and approval flow, the hybrid post-quantum channel, admission tickets, invitation-link handling and the bug-bounty note
- [Techmeme: Meta launches Muse Network](https://www.techmeme.com/): the December 21, 2026, 16:01 ET relay used for the carrier timestamp; the aggregator page itself was not fetched

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 22, 2026 · Last updated: December 22, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).