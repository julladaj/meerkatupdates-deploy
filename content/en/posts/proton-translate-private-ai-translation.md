---
title: "Swiss privacy company Proton has launched Proton Translate, a free AI-powered translation service across 75 languages that encrypts translation requests in the browser before they leave the device, says it keeps no server-side logs and does not use what users translate to train AI models, and ships with a developer API made compatible with the Google Translate and DeepL interfaces"
date: 2026-12-21T21:21:57+07:00
lastmod: 2026-12-21T21:21:57+07:00
draft: false
categories: ["AI"]
tags: ["Proton", "Proton Translate", "Lumo", "AI translation", "machine translation", "privacy", "zero-access encryption", "Google Translate", "DeepL", "translation API", "Eamonn Maguire", "Switzerland", "Swiss privacy laws", "Careful mode", "dictation", "document translation", "hackathon"]
description: "Proton, the Swiss company behind privacy-focused online services that is controlled by a non-profit foundation, announced on December 21, 2026 that Proton Translate is available to everyone: a free, web-based translation service powered by Lumo, the company's privacy-focused AI assistant, that translates text, images and documents across 75 languages, offers a slower but more accurate Careful mode and selectable translation styles, rebuilds translated documents in their original layout using the browser's memory without writing content to the device's storage drive, and is accompanied by a Proton Translate API made compatible with the Google Translate and DeepL APIs and priced at five credits per million characters from the same balance as the Lumo API; the service is free without an account for up to 2,000 characters at a time, 5,000 for registered users and 10,000 for paid Proton plans"
summary: "Proton has launched Proton Translate, a free AI-powered translation service it says keeps translations private, according to the company's December 21, 2026 announcement and TechCrunch's report; powered by Lumo, Proton's privacy-focused AI assistant, the web service translates text, images and documents across 75 languages, with a Careful mode that gives the model more time to consider meaning, style controls for formality and wording, dictation, and side-by-side document translation that keeps the original layout; Proton says the browser encrypts what you submit before it leaves your device and that Lumo's server must decrypt it to translate it before sending the encrypted result back, that the service keeps no server-side logs and does not collect or store data to train AI models, and that it runs entirely on Lumo's infrastructure in Switzerland and Europe under Swiss privacy laws; a Proton Translate API is compatible with the Google Translate and DeepL interfaces and costs five credits per million characters from the same balance as the Lumo API, and The Verge reports Proton says the first version was put together in two days during the company's annual hackathon"
images: ["images/proton-translate-private-ai-translation-480.webp", "images/proton-translate-private-ai-translation-800.webp", "images/proton-translate-private-ai-translation-900.webp"]
image_credit:
  description: "Cover image from Proton: original image from the announcement page"
  credit: "Original image: cover artwork from the Proton announcement page (proton.me/blog/proton-translate); resized and cropped to the site layout by meerkatupdates; license: not stated by the source, image copyright belongs to Proton"
  terms: "Used as a news illustration with attribution; no endorsement or affiliation implied; Proton, Lumo and product names are trademarks of their respective owners"
  made: "Resized and cropped from the original Proton announcement cover image; no change to the image content"
  source: "https://proton.me/blog/proton-translate"
---

Proton, the Swiss company behind privacy-focused online services that is controlled by a non-profit foundation, has launched Proton Translate, a free AI-powered translation service the company says keeps what you translate private. The service, announced December 21, 2026 on the Proton blog and reported the same day by TechCrunch and The Verge, translates text, images and documents across 75 languages and is powered by Lumo, Proton's privacy-focused AI assistant. It is available on the web at translate.proton.me, and you do not need a Proton account to start.

## What Proton Translate does

Proton Translate handles typed or pasted text, photos, PDF files, Microsoft Word documents and PowerPoint presentations, and the company says it also takes TXT and Markdown files. Uploaded documents are shown beside their translation in the original layout, so the wording can be checked against the source. For longer documents the service identifies recurring terms and translates them consistently throughout.

A Careful mode gives Lumo more time to analyze the text and consider its meaning before producing a translation; Proton says the slower option can improve accuracy, particularly for more complex passages. A Style panel controls how the translation sounds: natural or literal wording, a formality level, gender preferences for languages where the wording depends on it, and an optional note about the reader and purpose, so a third reminder to a landlord can come out polite but firmer. There is also dictation, so you can speak in your own language and have the service transcribe and translate what you say.

Proton says it built the service for its own needs first: the company operates subsidiaries in around a dozen countries and its teams speak more than a dozen languages, and much of that work was too sensitive to entrust to conventional translation services. The Verge reports Proton says the first version was put together in just two days during the company's annual hackathon event.

## How the privacy works, and its limits

Proton's privacy pitch is encryption in the browser plus a no-retention promise. According to the announcement, your browser encrypts what you submit before it leaves your device; Lumo translates it and sends the encrypted translation back, and your browser decrypts it on your device. When you translate a document, the browser also puts the translated text back into the original layout and keeps the contents of your documents, images and text in memory while you use the service, without writing them to the device's storage drive.

Proton says the service does not keep server-side logs of your requests and does not collect and store your data to train AI models, so what you translate stays private; the work runs entirely on Lumo's infrastructure in Switzerland and Europe and is protected by Swiss privacy laws. TechCrunch draws the contrast with Google Translate, which falls under Google's general privacy policy and does allow user data to be used for AI training. Proton frames the service as a way to feel more comfortable translating private documents such as medical records, business contracts and financial records.

The architecture is not classic end-to-end encryption, in which the platform itself cannot read the content. TechCrunch reports that Proton's AI server must decrypt the material to translate it, then re-encrypts the result for the trip back. The app's public development README on GitHub describes translations going through the Lumo chat endpoint with what Proton calls U2L (user-to-Lumo) encryption, using the lumo-preview model tier with tools turned off. The practical effect, per Proton, is that the content is encrypted in transit and on Proton's internal routing but is decrypted long enough to be translated, and is not logged or retained after the request completes.

## The API, pricing and limits

Alongside the service, Proton is offering the Proton Translate API so developers can bring private translation to their own websites and apps. The company says the API is compatible with both the Google Translate and DeepL APIs to make switching easier. It costs five credits per million characters translated and uses the same credit balance as the Lumo API; Proton says $5 in Lumo API credits translates one million characters.

The web service is free to use. Without an account you can translate up to 2,000 characters at a time; registered users can translate up to 5,000 characters at a time, and people on any paid Proton plan can translate up to 10,000 characters at a time. Rate limits apply for anti-abuse reasons, and higher limits require registering a free account or being a paid Proton user. If your plan includes Lumo API access, translations draw from your existing Lumo API credit balance. Proton Translate is web-only for now; the company says it will consider building dedicated mobile apps if there is enough interest.

## What this newsroom checked

This newsroom fetched in full on December 22, 2026 (Thailand time) the Proton announcement "Introducing Proton Translate, a private way to translate across 75 languages" (proton.me/blog/proton-translate), written by Eamonn Maguire, director of engineering for AI and machine learning at Proton, dated December 21, 2026; the announcement page carries the date without a time, and the Proton blog feed timestamps it at 14:21:57 GMT, which sets the front-matter date of this article per the newsroom's dating rule. TechCrunch's report "Proton takes on Google Translate with a privacy-focused translation service" (Sarah Perez, December 21, 2026, 9:42 AM PST) was fetched in full as the news carrier and the source of the Google Translate privacy-policy contrast and the statement that Proton's AI server must decrypt the material to translate it. The Verge's short piece "Proton built a privacy-focused translation tool" (Jess Weatherbed, December 21, 2026, 12:00 PM UTC) was fetched in full as the source of the two-day hackathon detail; The Verge says the tool translates across 27 languages, which differs from the 75 languages in the primary source and in TechCrunch, and this article follows the primary source. The Proton WebClients translate README on GitHub was fetched in full as the source of the U2L encryption and lumo-preview model-tier details. The library and the live site were checked for the same story: there is no prior coverage of Proton or Proton Translate in this newsroom's drafts or on the published site (the site's TH and EN sitemaps, checked at this run, carry no such slug), and an HN search at this run returned only a 1-point thread on the launch.

## Caveats

- Proton's privacy claims (no server-side logs, no training on user data, encryption in the browser, in-memory-only document handling) are the company's own account of a product it is launching; they are not independently audited in this article.
- The architecture is not classic end-to-end encryption: the server must decrypt content to translate it, as TechCrunch reports and Proton's U2L framing implies. The "private" claim rests on no-retention and encryption-in-transit rather than on the platform being unable to read the content.
- The two-day hackathon build is Proton's claim as reported by The Verge; the 53-percent blind-test preference figure that some relays attribute to Proton was not found in the fetched primary sources and is not repeated here.
- The service is new and early-stage: the app's public development README lists some backend integration (such as the dictation backend and final tier limits) as not yet complete, and limits and gating may change.
- The 75-language figure is from the primary source and TechCrunch; The Verge reported 27 languages, a discrepancy noted in the checked section.
- The front-matter date follows the Proton blog feed timestamp (14:21:57 GMT on December 21, 2026); the announcement page itself carries the date without a time.

## Sources

- [Proton: "Introducing Proton Translate, a private way to translate across 75 languages"](https://proton.me/blog/proton-translate): Eamonn Maguire, director of engineering for AI and machine learning, Proton; December 21, 2026, no time on the page; fetched in full; primary; the launch, the 75-language scope, Careful mode, Style controls, dictation, side-by-side document translation, the browser-encryption and no-retention and no-training claims, the Swiss/Europe infrastructure, the Proton Translate API and its Google Translate/DeepL compatibility and credit pricing, the free-tier character limits, and the web-only status
- [Proton blog feed](https://proton.me/blog/feed): the announcement's timestamp (14:21:57 GMT on December 21, 2026), used for the front-matter date per the newsroom's dating rule
- [TechCrunch: "Proton takes on Google Translate with a privacy-focused translation service"](https://techcrunch.com/2026/12/21/proton-takes-on-google-translate-with-a-privacy-focused-translation-service/): Sarah Perez, December 21, 2026, 9:42 AM PST; fetched in full; the news carrier and the source of the Proton foundation description, the Google Translate privacy-policy contrast, the statement that Proton's AI server must decrypt the material to translate it, and the private-document use cases
- [The Verge: "Proton built a privacy-focused translation tool"](https://www.theverge.com/ai-artificial-intelligence/1060081/proton-built-a-privacy-focused-translation-tool): Jess Weatherbed, December 21, 2026, 12:00 PM UTC; fetched in full; the source of the two-day hackathon detail; reports 27 languages, a discrepancy with the primary source noted above
- [Proton WebClients translate README (GitHub)](https://github.com/ProtonMail/WebClients/blob/main/applications/translate/README.md): fetched in full; the source of the U2L (user-to-Lumo) encryption via the Lumo chat endpoint, the lumo-preview model tier, tools-off setting, in-memory handling and the not-yet-complete backend notes

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 21, 2026 · Last updated: December 21, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).