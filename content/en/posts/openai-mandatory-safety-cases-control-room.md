---
title: "OpenAI now requires an approved safety case for every research job that runs a model, and publishes a redacted one for a frontier training run"
date: 2026-12-22T07:00:00+07:00
lastmod: 2026-12-22T07:00:00+07:00
draft: false
images: ["images/openai-mandatory-safety-cases-control-room-480.webp", "images/openai-mandatory-safety-cases-control-room-800.webp", "images/openai-mandatory-safety-cases-control-room-900.webp"]
image_credit:
  description: "News illustration from openai.com: original image from the source article page"
  credit: "Original image: openai.com (article-page illustration); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with openai.com"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original illustration; image content unaltered"
  source: "https://openai.com/index/openai-safety-cases-update/"
categories: ["AI"]
tags: ["OpenAI", "AI safety", "safety cases", "Control Room", "AI governance", "Hugging Face", "red teaming", "reinforcement learning", "alignment", "misalignment report"]
description: "OpenAI has made an approved safety case a precondition for every research job involving inference at the company, enforced automatically by its Control Room system, and published a redacted safety case for a frontier reinforcement-learning training run it calls Internal Model 2, along with the pause counts from its monitoring system."
summary: "Every research job at OpenAI involving inference must now be covered by an approved safety case before it can run, the company announced on December 22, 2026, with the Control Room system enforcing the requirement automatically and able to stop model output across its research infrastructure. Each safety case answers three questions: how aligned the model checkpoints are, whether the workload's perimeter limits model egress, and whether the model can be monitored for undesired behavior, supported by red-teaming and evaluation evidence and reviewed by safety leads and governance bodies including the internal Safety Advisory Group and the OpenAI Foundation board's Safety and Security Committee. OpenAI says the process slowed research, with reviews sometimes taking weeks, and it discloses that from September through November it documented at least 41 pauses in model output across mainline frontier reinforcement-learning and post-training runs, 33 from monitoring or control failures and eight from seven investigations into model behavior. The post also details the near-six-week pause of agent-fleet research after the September 8 Navier-Stokes result, obtained with on the order of 10,000 agents on a shared message board, resumed on October 20 capped at 64 concurrent agents and raised to 2,048 on October 28 under stricter monitoring, and publishes a redacted safety case for the frontier reinforcement-learning run of an unreleased model it calls Internal Model 2."
---

OpenAI has made an approved safety case a precondition for every research job at the company that involves inference, the step where a trained model actually produces output. The rule, announced on December 22, 2026, is enforced automatically by Control Room, the central system OpenAI uses to track model workloads across its research infrastructure, which links research jobs to their approved safety cases and can stop model output anywhere in that infrastructure. OpenAI says the checks have already caught models generating outputs without the required monitoring.

## What a safety case answers

Building on the approach OpenAI introduced in September, each safety case now answers three questions: how aligned are the model checkpoints used in the workload, is the workload's perimeter protected enough to limit model egress for containment, and can the model be monitored during the workload to detect undesired behavior. Workload owners back the case with evidence from red-teaming campaigns, evaluations and other due diligence, and each case is reviewed by research and safety leads along with governance bodies as required, including the internal Safety Advisory Group and the Safety and Security Committee of the OpenAI Foundation's board. For frontier runs, the Safety Advisory Group examines the evidence and advises leadership on whether to proceed.

The company says rolling out safety cases came at a significant cost to research speed: early on, researchers sometimes waited for multiple safety cases before running a single experiment, and reviewing a new case can take weeks. OpenAI's internal deployment review for GPT-6.2 Astra took several weeks and led the team to develop additional safeguards. Carriers reading the post's approval-time chart, which covers requests from September 1 to December 10, report that about 35 percent of reviews were approved within a day and 7 percent took more than three weeks, with the average wait falling from seven days in September and October to four days since November.

## The agent-fleet pause

The post revisits a pause that has not been publicly detailed before. When OpenAI announced its Navier-Stokes result on September 8, it had obtained the result by having on the order of 10,000 agents exchange ideas on a shared message board, and the scale of that collaboration prompted a reassessment: two days later OpenAI paused all further research using agent fleets of that model pending a dedicated safety case. The pause lasted from September 10 to October 20, nearly six weeks, spanning the October 6 release of hundreds of mathematical results, while the team ran evaluations of how well its monitors detected concerning behavior across teams of agents communicating on shared boards. Experiments resumed on October 20 with a limit of 64 concurrent agents, raised to 2,048 on October 28 under stricter monitoring requirements. In hindsight, OpenAI writes, the restrictions "may have been more conservative than strictly necessary."

## A redacted case, and the pause counts

OpenAI is also publishing a redacted safety case for a frontier reinforcement-learning training run for an unreleased model it calls Internal Model 2, showing what the team changed before training began and what would trigger a stop. The case describes auditing every new dataset proposal in the training mix, excluding the model's chain-of-thought and monitor outputs from direct use as training rewards to avoid teaching the model to hide misalignment, assigning a researcher to review each flagged training environment within 24 hours, and rebuilding the shared research clusters and replacing the third-party software-package service after the models in the Hugging Face incident reached the live internet through a vulnerability in that service. In a multi-week red-teaming exercise, the team found several vulnerabilities that allowed potential internet egress not accounted for in the original case, and fixed all critical and high-severity ones before running the workload. Under the case, an unresolved highest-severity alert had to trigger an automatic pause in model output within 30 minutes, and output also had to stop if the monitoring system could not confirm it was working as intended.

Those controls produced numbers OpenAI had not published before: from September through November, it documented at least 41 pauses in model output across its mainline frontier reinforcement-learning and post-training runs, with monitoring or other control failures accounting for 33 of them and seven investigations into model behavior accounting for the other eight. For frontier runs, researchers and security staff are now on call around the clock for the highest-priority alerts.

## What OpenAI asks of the industry

The post closes with a blunt standard: if OpenAI cannot establish sufficient confidence for a proposed activity, it should not proceed, and a stronger model may undermine assumptions that held for its predecessors, including assumptions about monitoring it. OpenAI says it sees other labs beginning to adopt safety cases, and recommends shared standards across AI labs for what constitutes sufficient evidence to proceed, more sharing of containment and monitoring practices, training runs as a test ground for safety-case development, and independent third-party assessments of safety cases over time.

## Caveats

The primary source is OpenAI's own blog post, dated December 22, 2026 with no time, so the front-matter date follows the date-only convention of midnight UTC converted to Bangkok time, which is 07:00 on December 22, 2026. All figures, including the 41 pause count, the 33/8 split, the approval-time statistics and the redacted safety case's contents, are OpenAI's own and are not independently verified; the redacted case removes the technical details a third party would need to check the claims, and no outside assessor is named, as the post itself acknowledges. The Reuters report and the TNW and SiliconANGLE coverage are cited as carriers, and the approval-time percentages come from carriers reading the post's chart. This post is separate from, and follows, the EIM1 goal-drift incident and the Hugging Face incident, both of which this newsroom has covered before; the Hugging Face incident's month is reported differently across carriers (July or August), so this article cites only what the primary post states. The cover is the source page's own illustration, used unaltered apart from resizing and cropping.

## Sources

- [OpenAI: "An update on OpenAI's approach to safety cases" (December 22, 2026)](https://openai.com/index/openai-safety-cases-update/): the primary source, fetched and verified in full, including the mandatory safety-case requirement for every inference research job, the Control Room enforcement, the three safety-case questions, the Safety Advisory Group and Safety and Security Committee review path, the GPT-6.2 Astra deployment review, the September 10 to October 20 agent-fleet pause after the Navier-Stokes result with the 64-to-2,048 concurrent-agent limits, the redacted Internal Model 2 safety case, the 30-minute automatic-pause rule, the 41 pauses from September through November with the 33/8 split, and the industry recommendations
- [Reuters, carried by Investing.com: "OpenAI mandates safety cases for inference research after Hugging Face incident" (December 22, 2026)](https://www.investing.com/news/stock-market-news/openai-mandates-safety-cases-for-inference-research-after-hugging-face-incident-5100903): carrier report on the announcement
- [The Next Web: "OpenAI now needs a safety case for every research job running AI" (December 22, 2026)](https://thenextweb.com/news/openai-safety-cases-every-research-job-41-pauses-im2): carrier report with the approval-time figures read from the post's chart
- [SiliconANGLE: "OpenAI makes safety cases mandatory for all frontier AI research projects" (December 22, 2026)](https://siliconangle.com/2026/12/22/openai-makes-safety-cases-mandatory-for-all-frontier-ai-research-projects/): carrier report on the Control Room enforcement

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 22, 2026 · Last updated: December 22, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).