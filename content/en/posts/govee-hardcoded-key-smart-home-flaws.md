---
title: "One hard-coded secret in the Govee Home app exposed an estimated 37.6 million smart-home devices, researcher says, and Govee fixed the root cause within days"
date: 2026-12-17T20:00:00+07:00
lastmod: 2026-12-17T20:00:00+07:00
categories: ["Technology"]
tags: ["Govee", "smart home", "Shenzhen Intellirocks", "hard-coded key", "CVE-2026-127225", "CVE-2026-127226", "Sammy Azdoufal", "IoT security", "bug bounty"]
description: "A single hard-coded secret key inside the Govee Home app signed every user's session, exposing an estimated 37.6 million devices and 14.8 million accounts to remote control, according to a disclosure published December 17 by Spanish security researcher Sammy Azdoufal. Govee, the Shenzhen Intellirocks brand behind smart lighting, kettles and heaters sold in the United States and elsewhere, says it fixed the root cause within days, found no evidence of exploitation, and paid a $26,900 bounty; remaining fixes are due by the end of the first quarter of 2027."
summary: "Azdoufal, who calls himself 'the accidental hacker' after finding himself controlling 7,000 DJI robot vacuums, found that every Govee Home access token was signed with one symmetric key shared by every account, recoverable in a single guess; account IDs were small sequential integers, tokens for nonexistent accounts were accepted, and the backend never compared a token's account with the owner of the resource requested. His writeup counts 14,785,821 account IDs and 14,717,230 email addresses (frozen October 3), 629 product types including 1.55 million smart plugs, 282,680 heaters and 82,550 kettles, and 1,641 .gov and .mil email addresses, including 13 at army.mil. With the staff's express permission, The Verge watched him control a colleague's backyard lights, an empty kettle and a water timer from Barcelona. Govee published advisories for CVE-2026-127225 and CVE-2026-127226; the researcher says every finding in his writeup is confirmed resolved in Govee's tracker, with two fixes retested by him."
images: ["images/govee-hardcoded-key-smart-home-flaws-480.webp", "images/govee-hardcoded-key-smart-home-flaws-800.webp", "images/govee-hardcoded-key-smart-home-flaws-900.webp"]
image_credit:
  description: "News illustration from www.theverge.com: original image from the source article page"
  credit: "Original image: www.theverge.com (article-page illustration); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with www.theverge.com"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original illustration; image content unaltered"
  source: "https://www.theverge.com/tech/1057665/govee-hack-fix-15-million-accounts-remote-control-shenzhen-intellirocks"
---

A single hard-coded secret key inside the Govee Home app signed every user's session, exposing an estimated 37.6 million smart-home devices worldwide and 14.8 million accounts to remote control, according to a disclosure published December 17 by Spanish security researcher Sammy Azdoufal. Govee, the Shenzhen Intellirocks brand behind smart lighting, kettles, plugs and heaters sold in the United States and elsewhere, says it fixed the root cause within days, found no evidence that anyone exploited the flaws, and paid the researcher a $26,900 bounty.

## What the researcher found

Azdoufal, who calls himself "the accidental hacker" after finding himself controlling about 7,000 DJI robot vacuums while trying to steer his own vacuum with a PS5 gamepad, started from a tip in October 2026: a contact had bought a Govee light bulb and found the control app's data collection suspicious. He had no client and no engagement letter; he registered his own accounts, bought nothing he did not need, and kept every measurement rate-limited and minimal.

He statically analyzed the Govee Home Android app, version 7.6.21, unpacking a protected multi-dex of 51,611 classes, tested the API against the production backend, and verified device behavior on real hardware by reading each device's own state back. His writeup says it took about a day from APK to full boot on an emulator and about an hour to the first maximal finding.

The core problem, he says, was one key. Every Govee Home access token was signed with a single symmetric secret shipped inside the app, identical for every account and recoverable in one guess; The Verge reports the secret was the app's own name, "GoveeHome". Account IDs were small sequential integers, so a forged token spoke for any user, and a token naming an account that did not exist was accepted too, with an empty account created on the spot. The backend took the account ID from the token and never compared it with the owner of the resource being requested, leaving device inventories, automations, room layouts, sensor histories and share settings reachable. A second flaw sat in account recovery: the password-reset code was four digits with no attempt lockout, and Azdoufal ran 9,801 wrong codes against his own account with zero throttling; given a known email address, he wrote, an account could be taken over in under two hours from one connection. The sign-up path locks after two wrong codes; the reset path never got the same treatment. Govee says reset verification now locks the same way, which Azdoufal verified on December 1.

The scale, frozen as of October 3 in his writeup: 14,785,821 unique account IDs and 14,717,230 real email addresses, across 37,614,802 devices of 629 product types, including 7.97 million smart bulbs, 7.46 million LED strips, 1.55 million smart plugs, 282,680 heaters, 243,753 air purifiers, 117,923 fans, 82,550 kettles, 64,560 ice makers and 4,844 smart water timers. Among the email addresses were 1,641 .gov and .mil addresses, including 13 at army.mil. Govee also stored home coordinates for 399,025 accounts, accurate to the meter, because it collects location to calculate sunrise and sunset. The Verge adds that the exposed set included devices linked to over 1,500 US government email addresses, hundreds of devices in SpaceX's facilities in Texas, and one device at a Frozen attraction at Disney World.

The demonstration was done with The Verge's express permission, from Azdoufal's home in Barcelona. He wrote "I See You" in red letters across colleague Jen Tuohy's backyard lights, stranded her in the dark by switching off her outdoor lights, turned on her electric kettle with no water inside (though he could not start a fire after multiple tries), and opened the backyard hose at Sean Hollister's house with a Govee Smart Water Timer. He also read Tuohy's latitude and longitude out of Govee's cloud. When The Verge asked how the devices had been taken, Azdoufal pointed to the apps themselves: he had "shared" the devices with his account, and the staff never received an email or push notification about it. He said the flaw was easy enough that a 14-year-old could have found it.

## The kettle safety test

On October 12, 2026, Azdoufal ran 18 remote dry-boil cycles against a collaborating journalist's own Smart Kettle Pro (model H717A), outdoors, camera-supervised, with an automatic kill-switch that cut power after 90 seconds and full per-cycle telemetry delivered to the vendor. His writeup's headline table records that 8 of the 18 empty-kettle cycles were stopped by his kill-switch instead of the kettle's own protection. Techaeris, reporting the numbers, says the kettle's dry-boil protection tripped in 10 cycles and did not trip in the other 8, and that twice the WiFi module stopped responding.

Govee's engineers did not reproduce the pattern across more than ten rounds, including a continuous run of 7 hours 44 minutes; the company's working explanation is an interaction between the keep-warm function and a mechanical thermostat, according to Techaeris. Govee deployed cloud-side limits on repeated power-on commands on November 19 and extended the dry-boil lockout from 30 seconds to one hour, The Verge reports, and is rolling out an update to the Smart Kettle. Azdoufal has not re-run the test and says the open difference is cycled versus continuous heating.

The stakes are not abstract, his writeup argues: the control plane is uniform, so the flaw could bring a kettle to boil in an empty house, run a space heater unattended, and write arbitrary text across a victim's living-room wall. 865,566 accounts own at least one machine that heats, boils, humidifies, purifies, ventilates or freezes. Azdoufal also credited Govee's AWS IoT message broker, which refused wildcard and shadow subscriptions and bound client IDs per account, calling it the cleanest broker configuration he had tested, banks included; the problem sat in the API in front of it, which handed out credentials to anyone who asked.

## Govee's response

Azdoufal notified Govee in October 2026; his writeup records the token-forgery flaw as fixed on November 5, retested from his side on November 15 with forged tokens now rejected, and all findings in the writeup as confirmed resolved in Govee's remediation tracker, with two fixes retested by him and the rest taken on Govee's written status. The writeup carries no proof-of-concept code, no interface paths or parameters, no keys and no personal data. Govee paid a $26,900 bounty, and published a set of official security advisories, including GOVEE-SA-2026-001 (CVE-2026-127225) and GOVEE-SA-2026-002 (CVE-2026-127226), assigned by VulnCheck as the CVE numbering authority.

Govee's PR manager Connie Liu told The Verge that "we have found no evidence that these vulnerabilities have been exploited or that customer data has been accessed without authorisation." The company's security team said it had prioritized and resolved the most pressing vulnerabilities, with work ongoing on the remaining findings and fixes expected to be fully deployed by the end of Q1 2027. Asked how a hard-coded secret persisted for so long, the company said: "We acknowledge that this was an oversight in our development process." The Verge notes the root-cause fix arrived three days after The Verge nudged Govee to reply, and that nine days after that the vast majority of the most critical findings had been resolved.

## Background on Govee

Govee is the smart home brand of Shenzhen Intellirocks Tech Co, Ltd., founded nearly a decade ago by Anker's first CTO. Public records show it sold half a billion dollars' worth of product in the United States in 2025, its products are sold at Walmart, Costco, Home Depot, Lowe's, Target and Best Buy, and the company is currently tracking toward a Chinese IPO. It is not its first security wake-up call: the writeup notes an earlier CVE for the Govee Home app, released by NIST in 2024 for insecure storage of sensitive information (CVSS 6.5), and The Verge points to the 2025 recall of GoveeLife and Govee smart electric space heaters over fire and burn hazards.

## Caveats

- The counts are Azdoufal's own: account, email and device counts are frozen at October 3, 2026; the coordinate count is from a scan completed October 6; per-product counts were recounted December 17. The writeup deliberately carries no proof-of-concept code.
- The Verge's demonstration was done with the staff's express permission; Azdoufal reports no malicious use and says Govee confirmed every finding resolved in its tracker, but only two fixes were retested by him, the rest taken on Govee's written status.
- Govee's claims that no exploitation or unauthorized data access occurred are the company's own; no independent verification is cited.
- Govee's advisory pages are JavaScript-rendered and could not be fetched directly; the advisory URLs and CVE IDs are verified via the writeup and The Verge's links.
- The AWS broker assessment and the kettle-cycle split beyond the writeup's own table come from a secondary outlet (Techaeris, fetched in full); the writeup itself is the primary for the test protocol and headline figures.

## Sources

- [Azdoufal's writeup: make-yourself-at-home (GitHub)](https://github.com/xn0tsa/make-yourself-at-home): fetched in full; primary; October 2026, updated and publicly disclosed December 17, 2026; the findings, counts, test protocol, fix dates, bounty and CVE IDs
- [The Verge: Your Govee smart Christmas lights could have given a hacker your home address](https://www.theverge.com/tech/1057665/govee-hack-fix-15-million-accounts-remote-control-shenzhen-intellirocks): fetched in full; December 17, 2026, 1:00 PM UTC, by Sean Hollister; the consented demonstration, the "GoveeHome" secret, the government/SpaceX/Disney details, Govee's statements and company background
- [9to5Mac: 'Accidental hacker' took over Govee devices, could have controlled 37M of them](https://9to5mac.com/2026/12/17/accidental-hacker-took-over-govee-devices-could-have-controlled-37m-of-them/): fetched in full; December 17, 2026, by Ben Lovejoy; the demonstration details and Govee's statement
- [Techaeris: Govee Security Flaw Reached 37.6 Million Devices](https://techaeris.com/2026/12/18/govee-security-flaw): fetched in full; December 18, 2026; the kettle-cycle split, the November 19 cloud-side limits, the AWS broker credit and the timeline
- [Govee security advisories index](https://security.govee.com/security-advisories): fetched; the page is JavaScript-rendered and the advisory list could not be retrieved; the GOVEE-SA-2026-001 and GOVEE-SA-2026-002 URLs are verified via The Verge
---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 17, 2026 · Last updated: December 17, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).