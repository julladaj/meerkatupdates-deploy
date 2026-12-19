---
title: "GitLab.com now supports post-quantum SSH keys: with OpenSSH 10.6 or later, all three public-key parts of the connection used to push and pull code can resist attacks from future quantum computers, and the company says the switch takes about five minutes"
date: 2026-12-18T19:00:00+07:00
lastmod: 2026-12-18T19:00:00+07:00
categories: ["Technology"]
tags: ["GitLab", "SSH", "post-quantum cryptography", "ML-DSA", "ML-KEM", "OpenSSH", "Ed25519", "quantum computing", "GitLab 19.7"]
description: "GitLab announced on December 18, 2026 that GitLab.com now supports post-quantum SSH keys: with OpenSSH 10.6 or later, the key exchange, the host key and the user's own key can all run hybrid post-quantum algorithms on GitLab.com, Self-Managed and Dedicated, and the company's blog post walks through adding a new key in about five minutes."
summary: "GitLab 19.7, released December 17, 2026, added the ssh-mldsa44-ed25519 key type for all tiers, while the key-exchange algorithm mlkem768x25519-sha256 has been the OpenSSH default since version 10.0; the new public key is about 1,800 characters long, the key type is not available in FIPS mode, and Hugging Face's December 9 host-key rotation showed that OpenSSH clients older than 10.6 choke on the new lines in known_hosts, which Hugging Face corrected a day later."
images: ["images/gitlab-post-quantum-ssh-keys-480.webp", "images/gitlab-post-quantum-ssh-keys-800.webp", "images/gitlab-post-quantum-ssh-keys-900.webp"]
image_credit:
  description: "News illustration from about.gitlab.com: original image from the source article page"
  credit: "Original image: about.gitlab.com (article-page illustration); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with about.gitlab.com"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original illustration; image content unaltered"
  source: "https://about.gitlab.com/blog/gitlabcom-now-supports-post-quantum-ssh/"
---

GitLab.com now supports post-quantum SSH keys. The code-hosting company announced it on December 18, 2026 in a blog post by Stan Hu: with OpenSSH 10.6 or later, every part of the SSH connection used to push and pull code can now resist attacks from future quantum computers, and the post walks the reader through adding a new key in about five minutes.

## Why post-quantum SSH matters

Most SSH keys in use today are RSA, ECDSA or Ed25519, and their security rests on math problems that a large enough quantum computer could solve, according to GitLab. Such a computer does not exist yet, but security agencies are telling organizations to plan for one now: the post says that in December 2026 the U.S. National Security Agency told organizations to list where they use SSH and move off these older algorithms. The NSA advisory the post links to is the same one cited in this newsroom's December 5 report on the joint cryptography statement by OpenAI and Anthropic.

SSH keys matter here because your public key is public. Anyone can download a GitLab user's public SSH key from https://gitlab.com/<username>.keys. With a quantum computer, an attacker could use a classical public key to work out the private key and then push code as you. A post-quantum key removes that risk, per the post.

The urgency is no longer only about the far future. Hugging Face's December 8 post on its own post-quantum SSH rotation notes that on December 5, 2026, Anthropic and OpenAI announced their researchers had found weaknesses in some of the cryptography the internet uses today, and that both companies are bringing their own migrations forward.

## What GitLab.com supports

An SSH connection has three parts that use public-key cryptography. With OpenSSH 10.6 or later, all three can now be post-quantum on GitLab.com, in the table the post gives:

- Key exchange, the algorithm mlkem768x25519-sha256: keeps your session private, even from someone who records it today and decrypts it later.
- Host key, the algorithm ssh-mldsa44-ed25519: proves you are talking to GitLab.com.
- Your SSH key, the same algorithm ssh-mldsa44-ed25519: proves to GitLab.com that you are you.

Each algorithm is a hybrid: it pairs a new post-quantum algorithm, ML-KEM or ML-DSA, with a classical one. An attacker has to break both, so you stay protected even if a flaw turns up in the newer algorithm.

Your key exchange is probably post-quantum already. OpenSSH 10.0 and later pick mlkem768x25519-sha256 by default, and GitLab.com supports it. This newsroom checked the OpenSSH release notes, which show the hybrid algorithm became the default for key agreement in OpenSSH 10.0, released April 9, 2025. The host key and your own key need a few steps.

GitLab 19.7 added the ssh-mldsa44-ed25519 key type for all tiers, on GitLab.com, GitLab Self-Managed and GitLab Dedicated; the release notes date GitLab 19.7 to December 17, 2026. The key can be used to push and pull over SSH, to sign commits, and, on GitLab.com Premium and Ultimate, to act as SSH certificate authority keys for groups.

## The switch, in about five minutes

The post walks through six steps and estimates the whole procedure at about five minutes:

1. Check your OpenSSH version with ssh -V; you need 10.6 or later. On macOS the built-in OpenSSH is too old, and version 10.5 makes keys in an older experimental format that starts with ssh-mldsa44-ed25519@openssh.com, which GitLab rejects. GitLab suggests installing a newer OpenSSH with Homebrew and putting it first in your PATH, and notes that this changes only the ssh in your terminal, not apps that call /usr/bin/ssh directly. On Linux, some current distribution releases do not ship 10.6 yet, the post says, so check ssh -V and use a newer package if yours is older.
2. Generate the key with ssh-keygen -t mldsa44-ed25519; the default file is ~/.ssh/id_mldsa44_ed25519. The public key is about 1,800 characters long, much longer than an Ed25519 key, which GitLab says is normal.
3. Add the key to your GitLab profile under SSH Keys, and keep your existing key until you have finished testing.
4. Trust the new GitLab.com host key. Fetch it with ssh-keyscan, compare its fingerprint with the one in the GitLab.com documentation, and only then add it to known_hosts. The fingerprint the post gives for the gitlab.com MLDSA44-ED25519 key is SHA256:GPQejtZppT30ZIAkUg/zDhPJ8CDF7Zrn7bBE0EJO+co.
5. Tell SSH to prefer the new algorithms by adding a Host gitlab.com block at the top of ~/.ssh/config, with a HostKeyAlgorithms line for ssh-mldsa44-ed25519 and a KexAlgorithms line for mlkem768x25519-sha256. The caret in front of each algorithm moves it to the front of the list while keeping the others as fallbacks, and the block must sit above any Host * block.
6. Confirm the connection with ssh -v -T git@gitlab.com and look for the three post-quantum algorithm lines and the familiar Welcome to GitLab message.

## Older clients, and FIPS

The client version is the part that will catch people. The OpenSSH release notes show that 10.6, released October 6, 2026, is the release that enables the hybrid ssh-mldsa44-ed25519 signature algorithm and drops the @openssh.com suffix of the earlier experimental implementation, while 10.5, released August 11, 2026, only added the experimental scheme and did not enable it by default.

Hugging Face ran into a related problem when it rotated the SSH host keys of hf.co, ssh.hf.space and ssh.hf.jobs on December 9, 2026 at 09:00 UTC. Its December 8 post, corrected on December 9, warns that with OpenSSH older than 10.6, adding ssh-mldsa44-ed25519 lines to known_hosts makes ssh-keygen -R and ssh-keygen -H refuse the whole file, for every host, so its instructions now skip those lines on older clients. The post names Ubuntu 24.04 and Debian 12 as examples of CI images with older versions, and notes that its servers have begun offering the hybrid key exchange mlkem768x25519-sha256 since December 3, 2026 and have accepted ssh-mldsa44-ed25519 user keys since December 7, 2026, while also refusing ssh-rsa signatures made with SHA-1 and no longer accepting DSA keys.

For GitLab Self-Managed and GitLab Dedicated, GitLab 19.7 accepts the new key type by default, and administrators can allow or forbid it in the SSH key restriction settings. The SSH server must support the key type too: gitlab-sshd from GitLab 19.7 or later, or OpenSSH 10.6 or later. The key type is not available in FIPS mode, the setting used where US government-validated cryptography is required.

## What this newsroom checked

This newsroom fetched the GitLab blog post in full, the GitLab 19.7 release notes, the OpenSSH release notes and the Hugging Face post in full, and pulled merge request 279347 of the gitlab-org/gitlab project through the public GitLab API on December 20, 2026 (Thailand time): the request titled "Support ssh-mldsa44-ed25519 SSH keys" was opened by stanhu on December 8, 2026 and merged on December 12, 2026, matching the blog post's account of the feature. The library and the live site were checked for the same story: no existing GitLab SSH article, and the only post-quantum items are the December 5 cryptography report and the NSA advisory it cites.

## Caveats

The announcement is the vendor's own, and the five-minute estimate, the claim that your key exchange is probably post-quantum already and the statements about the macOS built-in OpenSSH and about Linux distributions that do not ship 10.6 yet are all GitLab's. The NSA advisory is described as GitLab describes it, in December 2026; this newsroom did not re-fetch the NSA page in this run, though the same release is cited in its earlier cryptography report.

The Hugging Face rotation is a separate event from the GitLab change and is used here only as context for the older-client problem; the known_hosts behavior it reports was verified on OpenSSH 10.2p1 on Ubuntu by a commenter, not by Hugging Face's own full matrix of clients. The GitLab.com host-key fingerprint and the key formats can change, so anyone switching should follow the GitLab.com documentation at the time. The Hacker News thread about the announcement (234 points at the time of this newsroom's check) is community discussion, not a source.

## Sources

- [GitLab blog: GitLab.com now supports post-quantum SSH keys](https://about.gitlab.com/blog/gitlabcom-now-supports-post-quantum-ssh/): fetched in full; primary; Stan Hu, December 18, 2026, the page's structured data gives datePublished 2026-12-18T12:00:00Z, used for the front matter; the three-part algorithm table, the hybrid design, the six setup steps, the host-key fingerprint, the ~1,800-character key note, the FIPS and Self-Managed notes, the macOS and Linux version caveats and the NSA link
- [GitLab 19.7 release notes](https://docs.gitlab.com/releases/19/gitlab-19-7-released/): fetched in full; the December 17, 2026 release date and the feature list
- [GitLab merge request 279347](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/279347): fetched through the public GitLab API on December 20, 2026 (Thailand time); title "Support ssh-mldsa44-ed25519 SSH keys", author stanhu, created December 8, 2026, merged December 12, 2026
- [OpenSSH release notes](https://openssh.com/releasenotes.html): fetched in full; 10.0 (April 9, 2025) makes mlkem768x25519-sha256 the default key agreement, 10.5 (August 11, 2026) adds the experimental composite scheme without enabling it, 10.6 (October 6, 2026) enables the hybrid signature algorithm without the @openssh.com suffix, and 10.6p2 (November 5, 2026) allows it as a CA signature algorithm
- [Hugging Face blog: Post-quantum SSH on the Hub](https://huggingface.co/blog/ssh-post-quantum): fetched in full; secondary; published December 8, 2026, corrected December 9, 2026; the December 9 09:00 UTC rotation, the known_hosts problem on clients older than 10.6, the Ubuntu 24.04 and Debian 12 examples, the December 3 and December 7 availability dates, the ssh-rsa SHA-1 and DSA changes and the December 5 Anthropic/OpenAI cryptography context
- [NSA press release: NSA advises immediate transition to post-quantum cryptography](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/): linked by the GitLab post; the December 2026 advisory to inventory SSH use and move off the older algorithms; the same release is cited in this newsroom's earlier cryptography report
---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 18, 2026 · Last updated: December 18, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).