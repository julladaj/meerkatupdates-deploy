---
title: "Google DeepMind releases EmbeddingGemma for Biomedicine, an open embedding model for medical images, clinical text and single-cell data"
date: 2026-12-18T13:00:00+07:00
lastmod: 2026-12-18T13:00:00+07:00
images: ["images/embeddinggemma-biomedicine-open-model-480.webp", "images/embeddinggemma-biomedicine-open-model-800.webp", "images/embeddinggemma-biomedicine-open-model-900.webp"]
image_credit:
  description: "News illustration from blog.google: original image from the source article page"
  credit: "Original image: blog.google (article-page illustration); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with blog.google"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original illustration; image content unaltered"
  source: "https://blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed/"
categories: ["AI"]
tags: ["Google DeepMind", "EmbeddingGemma", "HAI-DEF", "MedGemma 2", "open model", "medical imaging", "clinical text", "single-cell data", "embedding model"]
description: "Google DeepMind released EmbeddingGemma for Biomedicine on December 17, 2026, an open, lightweight multimodal embedding model that maps medical images, clinical text and single-cell gene expression profiles into one shared 768-dimensional space, so health AI applications can search, classify and cluster hospital data locally without patient records leaving the organization."
summary: "In Google's own evaluations the model beats baselines on 32 of 33 primary biomedical benchmarks and outperforms MedSigLIP on 26 of 27 imaging and clinical text tasks; compressed on-device versions start under 200 MB. The weights are gated behind Google's HAI-DEF terms, and no independent evaluation has been published yet."
---

Google DeepMind has released EmbeddingGemma for Biomedicine, an open, lightweight multimodal embedding model that maps medical images, clinical text and single-cell gene expression profiles into one shared numerical space, so developers can build search, classification and question-answering applications over hospital data without patient records leaving the organization's infrastructure. The model, announced December 17, 2026 on the Google blog, is built on the Gemma 4 architecture and is designed to run on hospital servers, local workstations or phones, including completely offline.

## What an embedding model does

An embedding model turns text, images and data into numerical vectors, called embeddings, that machines can compare: two chest X-rays with similar findings end up close together in the vector space, and a clinical note can be matched against an image or a past case. Developers use those vectors to build search, classification, clustering and retrieval-augmented generation, or RAG, applications in which the model first fetches relevant records and an AI then reasons over them. Google says general-purpose embedding models are trained mostly on web text and everyday photos, so they miss medical terminology and clinical abbreviations, which is why a biomedical specialization exists.

## One model for images, notes and genes

EmbeddingGemma for Biomedicine covers whole-organ imaging such as chest X-rays and mammograms, microscopic pathology slides, clinical notes, laboratory data and imaging reports, and single-cell gene expression profiles, mapping all of them into a shared 768-dimensional space. It is modular by design: developers can load 270 million parameters for text-only work or 440 million for text and images, both packaged in a 740-million-parameter unified checkpoint that retains EmbeddingGemma 2's 300-million-parameter audio encoder for tooling compatibility. An 8,192-token context window is large enough to embed a complete radiology report, a multi-resource FHIR patient summary, a full clinical guideline section or a four-view screening mammogram in a single pass, preserving native aspect ratios. Paired with open models like MedGemma 2, it enables on-premises RAG and agentic RAG workflows, with every retrieved chart entry, guideline or prior study traceable to its source document.

## Small enough for a hospital server

With roughly 550 MB of model weight memory for text only and 880 MB for text and images, and compressed on-device versions starting under 200 MB via LiteRT-LM, the model is compact enough to embed, index and search inside a hospital network, workstation or smartphone without sending patient data to external servers. Using Matryoshka Representation Learning, developers can truncate embeddings from 768 down to 512 or 256 dimensions, cutting vector index storage by up to 3x with minimal quality loss, according to Google.

## Google's own numbers

Across radiology, dermatology, ophthalmology, histopathology, clinical notes and transcriptomics, the model outperforms baselines on 32 of 33 primary biomedical benchmarks in the model card, surpassing MedSigLIP, which has nearly twice its active image-and-text size, on 26 of 27 imaging and clinical text tasks, and leading across all six single-cell linear-probe benchmarks over specialized single-cell models like scFoundation and Geneformer. In retrieval tests, retrieving with the model improved MedGemma 2 26B A4B over no retrieval across all 10 clinical and multimodal RAG benchmarks in the model card; on a synthetic longitudinal health-record question-answering benchmark, MedGemma 2 reached 95.0% accuracy using only the top five records retrieved, approaching the 97.4% upper bound achieved when all relevant records are provided directly. Google also cites ecosystem developers such as Crane AI Labs in Uganda, which is building offline, on-device retrieval that helps frontline health workers search national clinical guidelines, referral notes and clinical imagery without an internet connection.

## Availability and limits

The model is available on Hugging Face, the Gemini platform and Kaggle under the Health AI Developer Foundations (HAI-DEF) Terms of Use, with on-device models via LiteRT Community on Hugging Face; the Hugging Face repository is gated, meaning users accept the conditions before accessing the files. It is supported out of the box across Hugging Face Transformers, Sentence Transformers, LiteRT-LM, vLLM, SGLang, MLX, llama.cpp and Ollama, with a model card, documentation, quickstart and fine-tuning notebooks on the HAI-DEF developer site and the Google-Health GitHub repository. Google published four interactive browser demos (chest X-ray classification, similar case search, clinical guideline search and digital pathology) and notes they are illustrative, not finished or approved products. The model card is explicit about limits: it is a development tool, not a medical device, it outputs numerical vectors only and cannot generate clinical advice, and any application intended for a medical purpose must be independently validated; native 3D CT or MRI volumes, continuous waveforms such as raw ECG, and biomedical audio or video are out of scope in this first version.

## Caveats

Every benchmark figure above is Google's own evaluation; no independent third-party evaluation has been published yet, and the model card itself warns that public benchmarks may overestimate clinical generalization, urging validation on private institutional data before deployment. The "open" label deserves the same care: the weights sit behind an acceptance step under Google's own HAI-DEF terms rather than an established open-source license, so whether the release counts as open source depends on the definition a reader holds.

## Sources

- [Google blog: Introducing EmbeddingGemma for Biomedicine (December 17, 2026)](https://blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed/): the primary source, fetched in full, including the architecture, context-window, benchmark, RAG, availability and demo sections
- [Hugging Face model card: google/embeddinggemma-biomed](https://huggingface.co/google/embeddinggemma-biomed): the parameter table, benchmark results, ethics and safety and usage-and-limitations sections, including the gated-repository notice; verified via the search index
- [GitHub: Google-Health/embeddinggemma-biomed](https://github.com/google-health/embeddinggemma-biomed): the repository README, notebooks and Apache 2.0 code license; verified via the search index
- [Gemma model releases page](https://gemma.ai/models/releases/): the December 17, 2026 release entry with the 440M/270M/740M parameter sizes; verified via the search index
- [R&D World: Google's EmbeddingGemma for Biomedicine lifts MedGemma 2 (December 17, 2026)](https://www.rdworldonline.com/google-embeddinggemma-biomedicine-medgemma-2-retrieval/): the not-a-medical-device framing and the overestimate-generalization warning; verified via the search index
- [Firstpost: Google brings multimodal AI embeddings to healthcare with new open model (December 18, 2026)](https://www.firstpost.com/tech/google-brings-multimodal-ai-embeddings-to-healthcare-with-new-open-model-embeddinggemma-for-biomedicine-14067486.html): the availability summary; verified via the search index
- [timesof.ai: DeepMind Releases EmbeddingGemma for Biomedicine (December 18, 2026)](https://timesof.ai/2026/12/google-deepmind-releases-embeddinggemma-for-biomedicine): notes that no independent third-party evaluation has been published yet and that the weights ship under HAI-DEF terms; verified via the search index
- [P.K. Sharma briefing: EmbeddingGemma for Biomedicine: 32 of 33 wins are Google's count; gated (December 17, 2026)](https://www.pk-sharma.com/briefing/embeddinggemma-biomedicine-gated-weights-hai-def-terms-32-of-33): the gated-weights and "open" label analysis; verified via the search index
- [The Neuron: Everything That Happened in AI Today Friday, December 18 (December 18, 2026)](https://www.theneuron.ai/digest/everything-that-happened-in-ai-today-december-18-2026/): same-day digest context for the release; verified via the search index

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 18, 2026 · Last updated: December 18, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).