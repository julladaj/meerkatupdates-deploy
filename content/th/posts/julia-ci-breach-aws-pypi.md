---
title: "ผู้โจมตีขโมย AWS keys และ PyPI tokens ที่ยังใช้งานได้อยู่จากระบบ CI ของ Julia"
date: 2026-12-18T12:00:00+07:00
lastmod: 2026-12-18T12:00:00+07:00
images: ["images/julia-ci-breach-aws-pypi-800.webp"]
image_credit:
  description: "Hero image accompanying The Hacker News article \"Hackers stole live AWS keys and PyPI publishing tokens from the Julia programming language CI systems, maintainers say\" (source file julia.jpg)."
  credit: "Source: The Hacker News (article hero image); resized and converted to WebP by meerkatupdates; license: not stated by source, image copyright with The Hacker News or its original rights holder"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Cover made by meerkatupdates from the source image: resized to 480/800/900 px widths and converted to WebP; image content unaltered"
  source: "https://thehackernews.com/2026/12/hackers-breach-julia-programming.html"
categories: ["เทคโนโลยี"]
tags: ["Julia", "supply chain security", "CI/CD", "AWS", "PyPI", "SciML", "credential theft", "SafeDep"]
description: "ทีมผู้ดูแลของ Julia เผยว่าผู้โจมตีขโมยความลับที่ยังใช้งานได้อยู่จากระบบ continuous integration (CI) ของโปรเจกต์ ซึ่งรวมถึง AWS access keys 4 กุญแจและ PyPI publishing tokens 2 อัน การเข้าถึงนี้ถูกปิดกั้นแล้วและผู้ใช้ไม่จำเป็นต้องดำเนินการอะไร แต่การเพิกถอนคีย์ที่ตามมาอาจทำให้ Julia เวอร์ชันเก่าตรวจสอบลายเซ็นไม่ผ่านบนบางระบบปฏิบัติการ"
summary: "การบุกรุกถูกค้นพบเมื่อทีมของ turbopuffer รายงานว่า IAM user จากบัญชี AWS ของ Julia พยายามเข้าถึงระบบบริษัท sealing key ที่ถูกโจมตีไปเมื่อเดือนพฤษภาคมถูกใช้ซ้ำกับความลับทั้ง ecosystem และรั่วไหลในผลลัพธ์ของ SciML benchmarks repository โปรเจกต์ระบุเป้าหมายของผู้โจมตีคือยกระดับสิทธิ์และรัน AI inference บน AWS Bedrock และไม่ได้พบ malicious releases"
---

ผู้โจมตีขโมยความลับที่ยังใช้งานได้อยู่จากระบบ continuous integration (CI) ที่ใช้ build และส่งมอบ Julia programming language ซึ่งรวมถึง AWS access keys 4 กุญแจและ PyPI publishing tokens 2 อัน ตาม security advisory ที่ทีมผู้ดูแลของโปรเจกต์เผยแพร่เมื่อ 16 ธันวาคม การเข้าถึงนี้ถูกแก้ไขแล้วและทีมผู้ดูแลระบุว่าผู้ใช้ไม่จำเป็นต้องดำเนินการอะไร แต่การเพิกถอนคีย์ที่ตามมาอาจทำให้ Julia เวอร์ชันเก่าตรวจสอบลายเซ็นไม่ผ่านบนบางระบบปฏิบัติการ

## การบุกรุกถูกค้นพบอย่างไร

เรื่องถูกเปิดเผยในวันเดียวกับที่เผยแพร่ advisory เมื่อทีมรักษาความปลอดภัยของ turbopuffer บริษัทด้าน vector-search รายงานว่า IAM user จากบัญชี AWS ของโปรเจกต์พยายามเข้าถึงระบบของบริษัท user ดังกล่าวนั้นใช้เฉพาะทดสอบ CI scripts และ repository ที่เกี่ยวข้องมีสำเนาของ key ที่ seal ความลับ CI ของตัวเอง ซึ่งถูก commit เข้าไปโดยไม่ได้ตั้งใจ

การสแกนหาการรั่วไหลอื่น ๆ พบปัญหาที่ใหญ่กว่า: sealing key ของ Julia base CI ซึ่งเป็น key เดียวกันที่ถูกโจมตีไปเมื่อเดือนพฤษภาคมผ่านช่องโหว่ arbitrary code execution ที่นักวิจัยความปลอดภัยค้นพบ ถูกนำมาใช้ซ้ำกับความลับทั้ง ecosystem และรั่วไหลในผลลัพธ์ของ SciML benchmarks repository ทีมเคย "มีความเข้าใจผิดว่า key เหล่านี้แยกจากกัน" advisory ระบุ

บริษัท SafeDep ซึ่งเชี่ยวชาญด้าน supply chain security ติดตามเรื่องนี้ออกมาใน technical analysis เมื่อ 17 ธันวาคม: ขั้นตอน Conda install ที่ล้มเหลวใน SciML benchmark พิมพ์ environment ทั้งหมดของ job ออกมา รวมถึง CI secret-sealing keys และ Buildkite token ไปยังหน้าผลลัพธ์ที่เผยแพร่ต่อ ค่านั้นอยู่ใน build output สาธารณะและ git history มาตั้งแต่ 4 สิงหาคม 2023 SafeDep ระบุวัน push ของผู้โจมตีเป็นวันที่ 7 ธันวาคม 9 วันก่อนวันเปิดเผย: 19 commits ไปยังประมาณ 10 branches ด้วยชื่อผู้เขียนปลอม ตามด้วย workflow runs ที่ตรวจสอบ self-hosted runners และพยายาม assume cloud roles ในบัญชี AWS ของ Julia สองบัญชีและ 6 บัญชีขององค์กรที่ไม่เกี่ยวข้อง

## Log แสดงอะไร

ความลับที่ถูกขโมยซึ่งเพิกถอนแล้วทั้งหมด รวมถึง PyPI publishing tokens 2 อันสำหรับบัญชีแพ็กเกจ enzyme-ad และ enzyme-jax ซึ่ง log แสดงว่าไม่เคยถูกใช้; SSH deploy key 1 กุญแจที่ผู้โจมตีใช้สร้าง branches และพยายามยกระดับสิทธิ์ ซึ่งเชื่อว่ายล้มเหลว ยกเว้นการขโมย Codecov upload token ของ repository นั้น; และ Cloudflare R2 access key 1 กุญแจที่กว้างพอในทางทฤษฎีเพื่อเขียนทับ artifacts ที่เสิร์ฟจาก package servers ของ Julia

CloudTrail บันทึกการเรียก API ที่พยายาม 154 ถึง 205 ครั้งแต่ละคีย์ AWS ส่วนใหญ่เป็นความพยายามเก็บข้อมูลหรือรัน inference บน AWS Bedrock เกือบทั้งหมดล้มเหลวเนื่องจากสิทธิ์ถูกจำกัดอย่างแคบ log ยังไม่สามารถสรุปได้ว่าผู้โจมตีอ่าน package server logs หรือไม่ ซึ่งเก็บ request IP addresses และสถิติการใช้งานจาก 30 วันที่ผ่านมาและไม่มีข้อมูลอื่นของผู้ใช้: "เราไม่สามารถตัดความเป็นไปได้ที่ package server access logs อาจถูก exfiltrated" advisory ระบุ

เป้าหมายที่ปรากฏของผู้โจมตีคือการยกระดับการเข้าถึงและในที่สุดรัน AI inference บน AWS Bedrock ตาม advisory โดยทำงานผ่าน IP addresses ที่หมุนเวียนซึ่งดูเหมือนมาจาก home routers ที่ถูกโจมตี scripts ของ GitHub Actions ตรงกับ campaign ที่ใช้ AI ช่วยซึ่งล้มเหลวเมื่อครั้งก่อนต่อ hosted CI ของโปรเจกต์ และทีมเชื่อว่า actor เดียวกันหรืออย่างน้อยใช้ toolset ร่วมกันอยู่เบื้องหลังทั้งสองเรื่อง การสอบสวนหลักดำเนินโดย AI คือ Claude Mythos 5.2 ขณะที่สมาชิกทีมมนุษย์เพิกถอนความลับและติดต่อโปรเจกต์ที่เกี่ยวข้อง

โปรเจกต์ยังเพิกถอน GPG signing key และขอให้ Apple เพิกถอน code signing certificate ทั้งคู่ที่สืบทอดมาจาก base CI นี่คือเหตุผลที่ Julia เวอร์ชันเก่าอาจเริ่มตรวจสอบลายเซ็นไม่ผ่าน ทีมผู้ดูแลสนับสนุนให้ย้ายไปใช้ point release ล่าสุดที่รองรับอยู่ปัจจุบันคือ 1.13.5 และ 1.10.14 ซึ่งเซ็นด้วยคีย์ที่ไม่ได้รับผลกระทบ

## แหล่งข้อมูล

- [The Hacker News: Hackers Breach Julia Programming Language CI Systems, Steal AWS Keys and PyPI Tokens (Swati Khandelwal, 16 ธันวาคม 2026)](https://thehackernews.com/2026/12/hackers-breach-julia-programming.html): ดึงมาตรวจฉบับเต็มแล้ว; เป็นแหล่งรายงานข่าว รวมถึงส่วนอัปเดตของ SafeDep
- [Julia Discourse: Security Advisory (No user action required): Wide-scale compromise of CI secrets (16 ธันวาคม 2026)](https://discourse.julialang.org/t/security-advisory-no-user-action-required-wide-scale-compromise-of-ci-secrets/143871): ดึงมาตรวจฉบับเต็มแล้ว; เป็นแหล่งข้อมูลหลัก รวมถึงรายชื่อความลับที่ถูกขโมย ข้อค้นพบจาก log และข้อแนะนำการป้องกัน
- [SafeDep: How a Failed Conda Install Leaked Julia's CI Keys to an AI Attack Agent (17 ธันวาคม 2026)](https://safedep.io/blog/julia-sciml-ci-compromise): ดึงมาตรวจฉบับเต็มแล้ว; เพิ่มแนวทางที่คีย์รั่วไหล กิจกรรมของผู้โจมตีวันที่ 7 ธันวาคม และลิงก์ไปยังการโจมตี CI อื่น ๆ ในเดือนธันวาคม
- [Julia Discourse: PSA: All CI Services Temporarily Halted (การเปิดเผยเดือนมิถุนายน)](https://discourse.julialang.org/t/psa-all-ci-services-temporarily-halted/137559): ลิงก์จากแหล่งข้อมูลข้างต้น; ไม่ได้ดึงมาตรวจรายชิ้น

---

## เกี่ยวกับบทความนี้

บทความนี้เรียบเรียงด้วยความช่วยจาก AI (AI-assisted) โดยสรุปและแปลจากแหล่งข้อมูลต้นทางที่ลิงก์ไว้ข้างต้น ข้อเท็จจริงและตัวเลขทั้งหมดอ้างอิงจากรายงานต้นทางเหล่านั้น

เผยแพร่: 18 ธันวาคม 2026 · อัพเดตล่าสุด: 18 ธันวาคม 2026

**แจ้งแก้ไข:** หากพบข้อผิดพลาดในบทความนี้ กรุณาแจ้งทีมบรรณาธิการของ เมียร์แคท อัพเดต ผ่านช่องทางติดต่อของเว็บไซต์: [devilpooh@gmail.com](mailto:devilpooh@gmail.com)
