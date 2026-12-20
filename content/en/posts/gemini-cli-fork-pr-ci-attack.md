---
title: "One GitHub account ran code inside Google's gemini-cli CI and seven other companies' preview builds in a two-day AI-tailored pull-request campaign, security researchers report, reaching a Gemini API key and leaving two exploitable workflows open"
date: 2026-12-20T07:00:00+07:00
lastmod: 2026-12-20T07:00:00+07:00
draft: false
categories: ["AI"]
tags: ["supply chain security", "GitHub", "gemini-cli", "Google", "CI security", "Vercel", "Netlify", "Supabase", "pull request", "AI-assisted attacks", "StepSecurity", "OpenAI Codex", "Anthropic", "ntfy.sh", "secret theft"]
description: "Security firm StepSecurity reports that on December 18 and 19, 2026 a single GitHub account opened 20 pull requests against 11 public repositories in three tailored waves, running code in the continuous-integration jobs of Google's gemini-cli and of the genesis-world project and in Vercel and Netlify preview builds for Supabase, Excalidraw, tRPC, Material UI, Chakra UI, nodejs.org and Strapi; the gemini-cli payload reached a Gemini API key and slipped it out through the project's own artifact upload, and the researchers say the pace and tailoring suggest AI assistance"
summary: "A single GitHub account ran attacker-controlled code inside the CI pipelines of at least two AI-tooling projects and seven popular web projects over two days in December 2026, according to research published by StepSecurity on December 20, 2026 and corroborated by OX Security, Corgea and SafeDep. The account, massimotest2028, opened 20 pull requests against 11 public repositories between December 18 and 19 and closed each of them, most within a minute. In Google's gemini-cli repository it swapped one npm script so a job holding the GEMINI_API_KEY ran its own code, encrypted the key with a public key embedded in the payload and wrote the result into a path the workflow already uploaded as a public artifact; in the genesis-world project it did the same through the Python build backend, producing an 11.7 MB artifact. Seven more projects were hit through Vercel and Netlify preview builds, whose payloads read environment variables, process memory and cloud metadata and sent encrypted data to the public ntfy.sh relay. Two other repositories had workflows within reach of an Anthropic API key and a Google Cloud service-account key, though the researchers could not confirm whether those payloads ran. GitHub removed the account and its pull requests, but the commits remain readable, and StepSecurity says the two confirmed gemini-cli and genesis-world workflows were still exploitable as of December 20 because they rely on the workflow_run trigger, which GitHub's December 2 default block on pull_request_target does not cover."
images: ["images/gemini-cli-fork-pr-ci-attack-480.webp", "images/gemini-cli-fork-pr-ci-attack-800.webp", "images/gemini-cli-fork-pr-ci-attack-900.webp"]
image_credit:
  description: "News illustration from safedep.io: original image from the source article page"
  credit: "Original image: safedep.io; modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with safedep.io"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original image; image content unaltered"
  source: "https://safedep.io/blog/fork-pull-request-secret-theft-gemini-cli-supabase"
---

A single GitHub account ran attacker-controlled code inside the continuous-integration pipelines of Google's gemini-cli and of the genesis-world robotics project, and inside the preview builds of seven popular web projects, over two days in December 2026, according to research published by the security firm StepSecurity on December 20, 2026. The campaign shows AI-tooling repositories sitting directly in the attack path: the secret the gemini-cli payload reached was that project's own Gemini API key.

## How the attack ran

The account, named massimotest2028, was created around October 4, 2026 and has since been deleted or suspended. Between 17:52 UTC on December 18 and 17:50 UTC on December 19 it opened 20 pull requests against 11 public repositories and closed every one of them, most within a minute of opening, StepSecurity found from public GitHub data. The pull requests came in three waves, each with a different method.

In the first wave it targeted gemini-cli. The account did not edit any workflow file: it changed a single line in package.json so that the project's test:always_passing_evals script ran a new file, scripts/capture-secret.cjs, instead of the test runner. A workflow triggered by workflow_run then checked out the fork's code with the GEMINI_API_KEY in the job environment and ran the script. The job log printed that the key was present and 39 characters long; the payload encrypted the key with an RSA public key embedded in the code and wrote the ciphertext to a path inside the directory the workflow already uploads, so GitHub published the encrypted blob as a public artifact (artifact 17259817580, 812 bytes). One of the pull requests was titled, in the project's own words, a chore(audit) probe for a live Gemini key.

In the second wave the same trick went through the Python build backend of the genesis-world project: a pyproject.toml change made a job install and run attacker code, the job failed on purpose so an if-failure upload step fired, and an 11.7 MB encrypted artifact was published (artifact 17312125460). The job environment held a read-only token for the project's repository contents.

In the third wave, seven repositories were hit without touching any workflow: opening a fork pull request was enough, because Vercel and Netlify build the fork's code and run whatever build and install commands it sets. Five pull requests to Supabase, then single ones to Excalidraw, tRPC, Material UI (on Netlify), Chakra UI, nodejs.org and Strapi's documentation replaced the build commands with scripts that read the full process environment, the environment of sibling processes, the memory of the init process (looking for cloud credentials), .env files and the cloud metadata service. Those payloads encrypted what they collected and pushed it to topics on the public ntfy.sh relay, then failed the build on purpose; in every case the preview deployment failed 11 to 40 seconds after the pull request opened.

## What was within reach, and what is confirmed

Because every payload encrypts its output, what actually left each machine is unconfirmed, StepSecurity is careful to say. Confirmed: the gemini-cli job ran the payload with the Gemini API key in reach and published the encrypted result; the genesis-world job ran and published an 11.7 MB artifact. Inferred, not confirmed: the seven preview builds ran and exfiltrated, based on the replaced build commands, the deliberate build failures and the timing. Unknown: two other repositories, ophis and gcp-metrics-action, had workflows set up so a payload could run with an Anthropic API key (ophis runs Claude Code against the pull request's checkout, reading its CLAUDE.md and settings hooks) and a Google Cloud service-account key (gcp-metrics-action) in reach, but GitHub's default block on the pull_request_target trigger in public repositories since December 2 may have stopped them and the runs are no longer visible.

## Why these pipelines were exploitable

The pattern that worked is a workflow_run trigger: it runs in the base repository with its secrets, then checks out code from the pull request, so the secrets sit one script-swap away from attacker code. GitHub blocked pull_request_target by default in public repositories on December 2, which likely stopped the two unknown cases, but the default does not cover workflow_run, and preview builds involve no workflow at all. StepSecurity notes that neither the gemini-cli nor the genesis-world workflow file had received a commit since the attack, so both were still exploitable as of December 20.

## The AI angle

Two AI threads run through the campaign. The targets are AI tools and their supply chains: gemini-cli is Google's command-line AI coding agent, the ophis workflow runs Anthropic's Claude Code against untrusted code, and the stolen secret was a Gemini API key. And the attacker's own method looks AI-assisted: StepSecurity says the pace of the campaign and the way each payload was tailored to its target, including probe scripts that grew from 93 to 179 lines across five Supabase attempts, suggest the attacker was using AI assistance. The campaign lands in the same December as the wave of AI-assisted intrusions this newsroom has followed, including the AI-powered NemesIIS attacks on US government servers and the fake GitHub fixes used to push malware at developers of OpenAI Codex and Anthropic Claude Code.

## What this newsroom checked

This newsroom fetched the StepSecurity research post in full on December 20, 2026 (Thailand time) and used it as the primary source for the timeline, the payloads, the artifact numbers and the exploitability analysis; the post's own publication date is December 20, 2026 without a clock time, and the front-matter timestamp uses that date at 00:00 UTC converted to Bangkok time. The core facts were cross-checked against independent write-ups fetched or summarized this run: OX Security, Corgea, SafeDep, Bromure and Mallory, which agree on the account, the wave structure, the gemini-cli and genesis-world confirmations and the ntfy.sh exfiltration pattern, and differ only in how much they treat the preview-build rows as confirmed. The library and the live site were checked for the same story and found clear.

## Caveats

The encrypted payloads mean no outlet can confirm what data actually left the affected machines; StepSecurity states this plainly, and this article reports confirmed, inferred and unknown separately for that reason. The seven preview-build executions are inferences from build failures and timing, not observations of uploads. The ophis and gcp-metrics-action cases are unresolved. GitHub removed the account's pull requests and profile, so the evidence survives only in commit and workflow-run remnants; researchers note more targets may be invisible. No affected company is reported to have confirmed breach of customer data beyond the gemini-cli key-present log line, and no attribution to a named group or individual has been published.

## Sources

- [StepSecurity: Twenty Pull Requests, Eleven Projects: How One Account Ran Code in gemini-cli's CI and in Vercel and Netlify Preview Builds (Sai Likhith, December 20, 2026)](https://www.stepsecurity.io/blog/massimotest2028-pull-request-ci-attack): fetched and verified in full; the primary research, including the timeline, payload code, artifact numbers, exploitability analysis and the AI-assistance assessment
- [OX Security: Fork Pull Requests Stole Build Secrets and AWS Credentials (December 19, 2026)](https://www.ox.security/blog/fork-pull-requests-build-secrets-aws-credentials/): independent corroboration of the preview-build payloads and the cloud-metadata targeting
- [Corgea: Fork PRs stole CI secrets from Gemini CLI and Supabase (December 19, 2026)](https://corgea.com/research/massimotest2028-fork-pull-request-ci-preview-secret-theft-december-2026): independent corroboration of the account, the workflow runs and the removal of the pull requests
- [SafeDep: Fork Pull Requests Stole Gemini CLI's API Key and Ran Code in Supabase, MUI and Six More (December 19, 2026)](https://safedep.io/blog/fork-pull-request-secret-theft-gemini-cli-supabase): independent corroboration of the seven preview-build projects and the ntfy.sh pattern
- [Bromure: The reviewer ran the pull request (December 20, 2026)](https://bromure.io/en/blog/the-reviewer-ran-the-pull-request): analysis of the workflow_run trigger pattern behind the confirmed runs
- [Mallory: Mass Pull-Request Campaign Executed Malicious CI and Preview-Build Code (December 20, 2026)](https://mallory.ai/stories/01a290c5-4f4d-774e-a404-8419c1367906): aggregate tracking of the campaign and the still-exploitable workflows

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 20, 2026 · Last updated: December 20, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).