---
title: "Tencent Hunyuan releases Hy World 3, turning text or images into editable 3D worlds you can walk through"
date: 2026-12-22T07:00:00+07:00
lastmod: 2026-12-22T07:00:00+07:00
draft: false
images: ["images/tencent-hy-world-3-editable-3d-worlds-480.webp", "images/tencent-hy-world-3-editable-3d-worlds-800.webp", "images/tencent-hy-world-3-editable-3d-worlds-900.webp"]
image_credit:
  description: "News illustration from 3d-models.hunyuan.tencent.com: original image from the source article page"
  credit: "Original image: 3d-models.hunyuan.tencent.com (article-page illustration); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with 3d-models.hunyuan.tencent.com"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original illustration; image content unaltered"
  source: "https://3d-models.hunyuan.tencent.com/world/world3_0/v1/embed.html?lang=en"
categories: ["AI"]
tags: ["Tencent", "Tencent Hunyuan", "Hy World 3", "world model", "3D Gaussian Splatting", "text-to-3D", "generative AI", "Blender", "arXiv", "Hugging Face"]
description: "Tencent Hunyuan has released Hy World 3, a world model that turns a text prompt, reference images or a panorama into a navigable 3D scene that users can explore and edit, with a coding agent able to split a scene into components and replace objects, according to the team's technical report and launch coverage."
summary: "Tencent Hunyuan released Hy World 3 on December 22, 2026, a multimodal world model that generates navigable 3D scenes from a text prompt, one or more reference images or a panorama, using a 3D Gaussian Splatting representation that users can walk through. The technical report, submitted to arXiv on December 21 by the HyWorld Team, describes three modules: a generator that produces 8K panoramas and novel views with camera-indexed rotary position encoding, a reconstructor that recovers camera poses, depth and geometry in a single forward pass, and a composer that uses coding agents to decompose scenes, replace objects with editable meshes and compose rooms from 3D blockouts. In the report's third-party human evaluation against Hy-World 2.1, World Labs' Marble 1.1-Plus and Lyra 2.0 across a 200-scene benchmark, Hy World 3 scored highest on all five dimensions with an overall mean of 3.07 on a five-point scale, though geometric quality remained its lowest-rated dimension at 2.66. Tencent's own demo pages host the generated worlds, and the release follows the company's Hy3D object-level 3D line."
---

Tencent Hunyuan has released Hy World 3, a world model that turns a text prompt, one or more reference images or a panorama into a 3D scene users can explore, and the launch, reported on December 22, 2026, comes with a technical report and live demo pages. The scenes are generated in a 3D Gaussian Splatting representation, a point-based way of storing a scene that renders as a space you can move through, and the team says Hy World 3 improves on Hy World 2 with finer detail, larger explorable environments and more accurate geometry.

## Three modules, one pipeline

The technical report, "Hy World 3: Towards High-Resolution, Large-Scale, and Editable 3D Worlds Generation," was submitted to arXiv on December 21 by the HyWorld Team and describes three parts. The generator produces panoramas at 8K resolution and synthesizes both perspective and panoramic views of the scene from different angles, using camera-indexed rotary position encoding so the model can keep track of viewpoints it has already seen. The reconstructor then recovers the scene's geometry, predicting camera poses, depth maps, point clouds and Gaussian splats in a single forward pass, and refines them into a clean, explorable scene. The composer is where editing happens: coding agents translate a user's intent into operations on the reconstructed scene, splitting it into a background and separate objects, replacing those objects with editable mesh assets and even planning whole layouts from 3D blockouts.

## Editing generated worlds

The report shows several editing workflows. Users can select a region of a generated scene and extend or refine it without rebuilding the surroundings; the composer can disentangle foreground objects from the scene, swap them for textured meshes and let users move, rotate, rescale or replace any of them, with shadows projected to keep the new assets grounded in the scene light; and multiple generated rooms can be stitched into one navigable world, indoors and outdoors together. The report also describes distilling the view-synthesis model into a real-time generator that renders views along a user-controlled path for interactive exploration. Launch coverage says the editing side works with Blender, so a generated room's furniture can be repositioned there without regenerating the background.

## How it scored

The report includes an evaluation against three comparison systems: Hy-World 2.1, Tencent's previous scene-generation system; Marble 1.1-Plus, the commercial world-generation system from World Labs, the company founded by AI researcher Fei-Fei Li; and Lyra 2.0. An independent third party built a benchmark of 200 scenes and an independent evaluation institution ran the human ratings, with raters from professional game-art backgrounds scoring five dimensions on a five-point scale: input adherence, 3D geometric quality, visual and texture quality, spatial explorability and scene aesthetics. Hy World 3 scored highest on all five and was the only system above the 3.0 midpoint, at 3.07 overall, against 2.71 for Hy-World 2.1, 2.67 for Marble 1.1-Plus and 1.50 for Lyra 2.0. The report is candid that geometric quality is still Hy World 3's weakest dimension, at 2.66, and that the ratings are subjective rather than a ground-truth geometry test.

## Caveats

The launch date of December 22, 2026 comes from launch coverage citing Tencent's official website; the arXiv report carries a December 21 submission date, and neither the report nor the coverage gives a time, so the front-matter date follows the date-only convention of midnight UTC converted to Bangkok time, which is 07:00 on December 22, 2026. All capability and benchmark figures are from the report and are the team's own, including the third-party-run evaluation, which the report itself notes is a subjective human-rating study rather than a geometric ground-truth test; the benchmark and evaluation institutions are not named in the passages fetched. The comparison systems' names and versions are as given in the report. Marble 1.1-Plus is World Labs' commercial system, mentioned here only as the report's comparison. Tencent's demo pages host generated worlds in Chinese-language interfaces, and the release is a research preview rather than a product with stated availability terms. The cover is an image from Tencent's own Hy World 3 demo page, used unaltered apart from resizing and cropping.

## Sources

- [arXiv: "Hy World 3: Towards High-Resolution, Large-Scale, and Editable 3D Worlds Generation" (HyWorld Team, Tencent, submitted December 21, 2026)](https://arxiv.org/abs/2612.34622): the primary technical report, fetched and verified in full, including the generator, reconstructor and composer modules, the 8K panorama generation with camera-indexed RoPE, the single-forward-pass reconstruction, the editing and mesh-replacement workflows with coding agents, the 200-scene benchmark and the five-dimension human evaluation against Hy-World 2.1, Marble 1.1-Plus and Lyra 2.0 with the 3.07/2.71/2.67/1.50 overall means and the 2.66 geometric-quality figure
- [Tencent Hunyuan: Hy World 3 demo page (3d-models.hunyuan.tencent.com)](https://3d-models.hunyuan.tencent.com/world/world3_0/v1/embed.html?lang=en): Tencent's own demo hosting generated worlds, confirming the release is live on Tencent infrastructure; the page also carries the source image used for this article's cover
- [Hugging Face: paper page for arXiv 2612.34622, submitted by the Tencent Hunyuan account](https://huggingface.co/papers/2612.34622): the paper listing under the Tencent Hunyuan organization
- [Pandaily: "Tencent Hunyuan Releases Hy World 3 to Generate Navigable, Editable 3D Worlds" (December 22, 2026)](https://pandaily.com/tencent-hunyuan-hy-world-3-navigable-editable-3d-worlds): carrier report, fetched and verified, citing Tencent's official website via IT Home for the December 22 release and describing the 8K panorama pipeline, the single-forward-pass Gaussian scene and the Blender object-editing workflow

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 22, 2026 · Last updated: December 22, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).