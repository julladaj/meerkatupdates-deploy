---
title: "Kaspersky finds malicious AI models on Hugging Face that open remote access to victims' computers"
date: 2026-12-18T22:00:00+07:00
lastmod: 2026-12-18T22:00:00+07:00
images: ["images/kaspersky-huggingface-malicious-pickle-models-480.webp", "images/kaspersky-huggingface-malicious-pickle-models-800.webp", "images/kaspersky-huggingface-malicious-pickle-models-900.webp"]
image_credit:
  description: "News illustration from securelist.com: original image from the source article page"
  credit: "Original image: securelist.com (article-page illustration); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with securelist.com"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original illustration; image content unaltered"
  source: "https://securelist.com/python-pickle-exploitation/122317/"
categories: ["Technology"]
tags: ["Kaspersky", "Hugging Face", "pickle", "PyInstaller", "supply chain", "AI models", "malware"]
description: "Kaspersky Threat Research announced on December 16, 2026 that it found malicious AI models on Hugging Face: simply loading one can let an attacker send commands to the user's computer. The trap uses pickle, a Python data format that runs instructions when a file is loaded. From January through November 2026, Kaspersky security software recorded 7,587 detections of malicious pickle files, and the same format also turns up inside packaged applications built with PyInstaller."
summary: "The analyzed model came from the Hugging Face account star23: an archive named star23-baller13.tar.gz holding fewer than 10,000 parameters, likely random numbers to mimic a working model, with a data.pkl file whose instructions run a script on load. The script connects the victim's computer to an attacker server and hands it a command shell, on Linux and Windows alike. Kaspersky also found malicious pickle payloads inside PyInstaller-packaged apps and pickle-based droppers that download second stages, in one case installing a PoeLLM-family crypto miner. Kaspersky recommends verifying pickle files, preferring safetensors versions, and downloading apps only from trusted publishers."
---

Kaspersky Threat Research announced on December 16, 2026 that it found malicious AI models on Hugging Face, the platform where people share models for others to download. When researchers examined one model from the account star23, they found that simply loading it could let an attacker send commands to the user's computer. From January through November 2026, Kaspersky security software recorded 7,587 detections of malicious pickle files, a data format that programs written in Python use to save and restore data.

## The fake model and the trap inside it

One of the malicious AI model files, named star23-baller13.tar.gz, contained fewer than 10,000 parameters (the numbers that training adjusts as a model learns). It may have contained random numbers to make it look like a working model. Hidden alongside them were instructions in pickle. When the program followed those instructions on load, the file's data.pkl script connected the computer to a server from which an attacker could send commands.

The full report on Kaspersky's Securelist blog, by malware analyst Ilya Martynov, walks through the mechanics. Python's built-in pickletools module shows what happens when the file is deserialized: the malicious string is pushed onto the stack first and immediately executed by builtins.exec. After extraction and decoding, the script connects to 136.243.156.120[:]53252 and passes any commands it receives from that address to a shell, which runs them on the victim's device. On Unix-like systems the script opens a socket connection and uses os.dup2 to redirect commands from the server to an sh shell; on Windows it does much the same, piping data into a powershell.exe process it launches. A review of the star23 account's other uploads showed they were similarly infected; Kaspersky products detect all of these samples as Trojan.Python.Agent.gen.

Why pickle at all? The format is popular because it is part of Python's standard library and can serialize virtually any object, from simple numbers to complex custom classes. But pickle works by writing a sequence of instructions to a file, and deserialization executes those instructions. Loading a pickle file from an untrusted source therefore runs whatever code the attacker embedded in it.

## The same trick in packaged apps and droppers

Beyond Hugging Face, Kaspersky researchers found malicious pickle files inside applications packaged with PyInstaller, a tool that lets users run Python programs without installing Python. In one examined sample, launching the application triggered a download of additional malicious software: the packaged script loads a Base64-encoded pickle object whose instructions run a loader that puts shellcode into the process memory; that shellcode downloads its payload from an external server and executes it. Other variants download AES-encrypted, Base64-encoded shellcode from remote servers instead of storing it in the file.

The report also describes pickle-based droppers in two groups. The first group uses os.system to run a shell script that downloads and executes the next stage; these scripts target Linux only. In one example the script downloads a file from an external server, saves it as /tmp/.9qi7xr, runs it immediately, and ultimately leaves the victim's computer running a crypto miner from the PoeLLM family. The second group keeps the first stage strictly in Python: built-in exec or eval functions download and run a second stage from the network, in the observed samples fetching Python payloads, a Windows executable, or, in one proof-of-concept case, code from Pastebin that is not itself malicious.

## The numbers, and what Kaspersky recommends

The report's monthly table for January through November 2026 shows detections on user devices of 198, 1,361, 322, 249, 301, 319, 1,059, 1,747, 469, 536 and 1,026, with the February and August spikes leading up to the 7,587 total in the press release. The same table counts unique malicious pickle files per month, peaking at 599 in August.

"At first glance, these models can look like any others on Hugging Face. But when you load one onto your computer, pickle runs a malicious script," said Ilya Martynov, malware analyst at Kaspersky, in the press release. "Major language model providers are gradually moving away from pickle in favor of safer formats such as JSON and safetensors. Yet our research shows that attackers still use pickle to set an attack in motion, with one piece of code fetching and running the next."

Kaspersky's recommendations: check every pickle file you download from a third party before loading it, verify who published it and scan it with up-to-date security software, and leave it unopened if you cannot verify its source; when a publisher offers the same AI model in safetensors format, choose that version, because safetensors stores numerical data without running embedded instructions; download apps from publishers you trust and keep security software up to date.

## Caveats

The findings are Kaspersky's own research, and the 7,587 figure counts detections by Kaspersky security software on user devices, not an industry-wide total. The report does not attribute the star23 uploads to a named threat actor or campaign, and Kaspersky has not said how long the account's models had been public. The report does note that one Pastebin-hosted sample in the dropper group is a non-malicious proof of concept.

## Sources

- [Kaspersky press release: Kaspersky finds malicious AI models on Hugging Face getting remote access to victims' devices](https://www.kaspersky.com/about/press-releases/kaspersky-finds-malicious-ai-models-on-hugging-face-getting-remote-access-to-victims-devices): fetched in full; primary source, dated December 16, 2026, including the Ilya Martynov quote, the 7,587-detection figure and the safety recommendations
- [Securelist: Pickle attacks: how threat actors use AI models and PyInstaller for stealthy code execution](https://securelist.com/python-pickle-exploitation/122317/): fetched in full; primary technical report, dated December 16, 2026, by Ilya Martynov, including the star23-baller13.tar.gz analysis, the reverse-shell code walkthrough, the PyInstaller and dropper samples, the January-November 2026 statistics table and the indicators of compromise

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 18, 2026 · Last updated: December 18, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).