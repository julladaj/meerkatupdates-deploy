---
title: "Google has confirmed that an attacker stole the code of two of its Gemini artificial-intelligence models, Gemini 4 Hydrogen and Gemini 4 Carbon, after exploiting a vulnerability involving an employee credential to breach a standalone cloud testing environment on 24 and 25 December 2026, according to a Form 8-K filing by Google's parent Alphabet with the US Securities and Exchange Commission on 29 December 2026 and a Google security blog post the same day, which said there were no signs of model tampering, insider involvement or unauthorized access to customer, user or training data"
date: 2026-12-29T07:00:00+07:00
lastmod: 2026-12-29T07:00:00+07:00
draft: false
categories: ["AI"]
tags: ["Google", "Alphabet", "Gemini", "Gemini 4", "cybersecurity", "data breach", "AI security", "SEC", "The Verge", "BleepingComputer"]
description: "Google has confirmed that an attacker stole code from two of its Gemini AI models, Gemini 4 Hydrogen and Gemini 4 Carbon, after exploiting a vulnerability involving an employee credential to breach a standalone cloud testing environment on 24 and 25 December 2026, according to Alphabet's Form 8-K filing with the US SEC on 29 December 2026 and a Google security blog post; Google said it blocked the attacker and saw no signs of model tampering, insider involvement or access to customer, user or training data"
summary: "Google has confirmed that an attacker stole the code of two of its Gemini artificial-intelligence models, Gemini 4 Hydrogen and Gemini 4 Carbon, after exploiting a vulnerability involving an employee credential to breach a standalone cloud testing environment on 24 and 25 December 2026. Google's parent company Alphabet disclosed the incident in a Form 8-K filing with the US Securities and Exchange Commission on 29 December 2026 under Item 1.05, Material Cybersecurity Incidents, signed by corporate secretary Kent Walker, and Google's security engineers Heather Adkins and Chris Betz described it in a blog post the same day. Google's security teams blocked the attacker's access to the testing environment, and there are no signs of model tampering, insider involvement or unauthorized access to customer, user or training data, the disclosure said; Google has seen no indication that the perpetrator accessed its other models, including its unreleased next-generation offerings, and its products and operations continue to operate normally. Google is working with law enforcement to investigate the incident and identify the attacker. Neither the filing nor the blog post states what the copied code contained, how much was taken, or whether model weights were involved, and Google has not said whether AI-powered tools were used in the attack."
images: ["images/google-gemini-model-code-stolen-breach-480.webp", "images/google-gemini-model-code-stolen-breach-800.webp", "images/google-gemini-model-code-stolen-breach-900.webp"]
image_credit:
  description: "News illustration from bleepingcomputer.com: original image from the source article page"
  credit: "Original image: bleepingcomputer.com; modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with bleepingcomputer.com"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original image; image content unaltered"
  source: "https://www.bleepingcomputer.com/news/security/google-confirms-hackers-stole-gemini-4-ai-model-code-in-breach/"
---

Google has confirmed that an attacker stole the code of two of its Gemini artificial-intelligence models, Gemini 4 Hydrogen and Gemini 4 Carbon, after exploiting a vulnerability involving an employee credential to breach a standalone cloud testing environment on 24 and 25 December 2026. Google's parent company Alphabet disclosed the incident in a Form 8-K filing with the US Securities and Exchange Commission on 29 December 2026, and Google's security engineers described it in a blog post the same day, saying there were no signs of model tampering, insider involvement or unauthorized access to customer, user or training data.

## What Google disclosed

On 24 and 25 December 2026, Google experienced a cyber intrusion into a standalone cloud testing environment hosting Gemini models, according to the disclosure. The attacker exploited a vulnerability involving an employee credential to obtain copies of code from versions of two widely available AI models - Gemini 4 Hydrogen and Gemini 4 Carbon. Google's security teams blocked the attacker's access to the testing environment.

The company said there are no signs of model tampering, insider involvement, or unauthorized access to customer, user, or training data, and that it has seen no indication that the perpetrator accessed its other models, including its unreleased, next-generation offerings. Google said its products and operations continue to operate normally and that it is working with law enforcement to investigate the incident and identify the attacker.

## What was, and was not, taken

The disclosure says the attacker obtained copies of code from the two models, but it does not say what the copied code contained, how much was taken, or whether model weights were involved. Code and weights are different assets with different value, and Google has left the distinction open. The company also did not disclose details about the exploited vulnerability.

## The SEC filing

Alphabet filed the Form 8-K on 29 December 2026 under Item 1.05, "Material Cybersecurity Incidents," the section companies use when they have disclosed a cybersecurity incident they determined to be material. The filing was accepted at 9:24 a.m. US Eastern Time, lists 24 December 2026 as the period of report, and was signed by corporate secretary Kent Walker. Alphabet attached no dollar figure to the incident.

## Google's broader warning

In the blog post, Google's vice-president of security engineering Heather Adkins and Google Cloud chief information security officer Chris Betz wrote that, more broadly, Google has seen "a number of attempts to access, distill, or exfiltrate code of AI models from Google and other AI companies." To counter these attack campaigns, they said, Google combines automated detection, anti-distillation sampling and rapid account enforcement with the layered controls of Google's Secure AI Framework (SAIF), and it will keep sharing threat intelligence as a collective defense against adversaries targeting leading AI companies.

## Context

The breach comes amid a surge in cyberattacks in the final months of 2026 involving AI-powered offensive frameworks such as ARTEX and Cairn that automate vulnerability discovery, exploitation and initial access. Earlier in December the US Cybersecurity and Infrastructure Security Agency warned that threat actors were using these tools to target government agencies and critical-infrastructure organizations. Google has not disclosed whether AI-powered tools were used in this attack.

## Caveats

The claim that code was stolen rests on Google's own disclosure (the SEC Form 8-K and the Google security blog post), both published on 29 December 2026; the intrusion itself occurred on 24 and 25 December 2026. Neither the filing nor the blog post states what the copied code contained, how much was taken, or whether model weights were involved, so the distinction between copied code and stolen weights is unresolved. Google has not disclosed the exploited vulnerability, named an attacker, or said whether AI-powered tools were used, and it has not put a dollar figure on the incident. The front-matter date follows the Google security blog post, which carries a publication date of 29 December 2026 with no clock time, so the date-only convention applies; the SEC filing was accepted at 9:24 a.m. US Eastern Time on 29 December, and BleepingComputer and The Verge reported the story on 29 December. The detail that Gemini 4 Hydrogen replaced Gemini 3.8 Flash and that Gemini 4 Carbon is a coding model, both launched in November 2026, is from industry reporting rather than Google's disclosure.

## Sources

- [Google: "Unauthorized exfiltration from a testing environment" (Heather Adkins and Chris Betz, 29 December 2026)](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/): fetched in full on 29 December 2026; the primary source - the intrusion, the two Gemini 4 models, the employee credential, the containment, the no-tampering and no-customer-data findings, and the broader AI-model-code exfiltration warning and SAIF response
- [Alphabet Form 8-K, Item 1.05 Material Cybersecurity Incidents (filed 29 December 2026)](https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000091/goog-20261224.htm): the regulatory filing - the material cybersecurity incident disclosure signed by corporate secretary Kent Walker
- [BleepingComputer: "Google confirms hackers stole Gemini 4 AI model code in breach" (29 December 2026)](https://www.bleepingcomputer.com/news/security/google-confirms-hackers-stole-gemini-4-ai-model-code-in-breach/): fetched in full on 29 December 2026; the carrier - the SEC filing details, the incident summary and the AI-powered-attack context
- [The Verge: "Google says a hacker stole code from its AI testing environment" (Emma Roth, 29 December 2026)](https://www.theverge.com/tech/1063227/google-says-a-hacker-stole-code-from-its-ai-testing-environment): a second carrier reporting the disclosure

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 29, 2026 · Last updated: December 29, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).