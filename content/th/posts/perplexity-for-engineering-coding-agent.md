---
title: "Perplexity เปิดตัว Perplexity for Engineering ตัวช่วยเขียนโค้ดที่สลับโมเดล AI กลางงานได้"
date: 2026-12-19T00:00:00+07:00
lastmod: 2026-12-19T00:00:00+07:00
images: ["images/perplexity-for-engineering-coding-agent-480.webp", "images/perplexity-for-engineering-coding-agent-800.webp", "images/perplexity-for-engineering-coding-agent-900.webp"]
image_credit:
  description: "ภาพประกอบข่าวจาก thenextweb.com: ภาพต้นฉบับจากหน้าบทความของแหล่งข่าว"
  credit: "ภาพต้นฉบับ: thenextweb.com (ภาพประกอบในหน้าบทความต้นฉบับ); ดัดแปลงโดย meerkatupdates เพียงย่อขนาดและครอปตามเลย์เอาต์; license: ไม่ระบุโดยแหล่งภาพ ภาพลิขสิทธิ์เป็นของ thenextweb.com"
  terms: "ใช้ประกอบข่าวโดยระบุเครดิต ไม่สื่อถึงการรับรองหรือความสัมพันธ์กับใคร ชื่อบริษัท โลโก้ และชื่อผลิตภัณฑ์เป็นเครื่องหมายการค้าของเจ้าของที่ระบุ"
  made: "ย่อขนาดและครอปจากภาพประกอบต้นฉบับของ thenextweb.com ไม่เปลี่ยนเนื้อหาภาพ"
  source: "https://thenextweb.com/news/perplexity-for-engineering-coding-agent-claude-code-codex"
categories: ["AI"]
tags: ["Perplexity", "Perplexity for Engineering", "coding agent", "Code Mode", "Teammates", "Artificial Analysis", "CLI"]
description: "Perplexity เปิดตัว Perplexity for Engineering เมื่อ 17 ธันวาคม 2026 ตัวช่วยเขียนโค้ด (coding agent) ที่ให้คุณสลับระหว่างโมเดล AI จากบริษัทต่าง ๆ ได้กลางงาน โดยยังคงพื้นที่ทำงาน ไฟล์ และประวัติเดิมไว้ ใช้ได้ทันทีในแอป Mac และ Perplexity CLI บน macOS และ Linux สำหรับแพ็กเกจ Pro และ Max Perplexity ระบุว่า CLI ของตนติดอันดับหนึ่งบน Coding Agent Index ของ Artificial Analysis ซึ่งเป็นการทดสอบอิสระ ด้วยคะแนน 60.2 และ The Next Web รายงานว่า GitHub Copilot ตามมาห่างเพียง 0.1 คะแนนที่ 60.1"
summary: "ทุกงานรันบน harness เดียวที่ Perplexity เรียกว่า Code Mode ซึ่งถือเครื่องมือ ไฟล์ และคำสั่ง ทำให้บริบทของงานอยู่ที่ตัว harness ไม่ใช่ในโมเดลใดโมเดลหนึ่ง ผู้ใช้สลับโมเดลระหว่างสองข้อความได้ และใช้โมเดลสองตัวจับคู่กันได้ ตัวหนึ่งเขียนโค้ด อีกตัวรีวิว Connected Devices เชื่อมแล็ปท็อป เวิร์กสเตชัน และเซิร์ฟเวอร์ Linux หรือ GPU ระยะไกล ส่วน Teammates คือ agent เฉพาะที่ยังงานยาวไว้ทำต่อได้แม้ปิดแล็ปท็อป การทดสอบของ Perplexity เองระบุว่าอัตราผ่านงานของตนอยู่ในช่วงไม่เกิน 2 จุดเปอร์เซ็นต์จากเครื่องมือต้นทางของผู้ให้บริการแต่ละราย โดยมีต้นทุน API ต่ำกว่า Codex 21 เปอร์เซ็นต์ และต่ำกว่า Claude Code 28 เปอร์เซ็นต์"
---

Perplexity เปิดตัว Perplexity for Engineering ตัวช่วยเขียนโค้ด (coding agent) ที่สลับระหว่างโมเดล AI จากบริษัทต่าง ๆ ได้กลางงาน บริษัทประกาศเมื่อ 17 ธันวาคม 2026 และเปิดให้ใช้แล้วในแอป Mac และ Perplexity CLI บน macOS และ Linux สำหรับสมาชิกแพ็กเกจ Pro และ Max ทำให้บริษัทผู้ให้บริการค้นข้อมูล AI กลายเป็นคู่แข่งโดยตรงกับ Claude Code ของ Anthropic, Codex ของ OpenAI และ Cursor ตามรายงานของ The Next Web เมื่อ 18 ธันวาคม 2026

## พื้นที่ทำงานเดียว ใช้ได้หลายโมเดล

ทุกงานรันบนซอฟต์แวร์ agent ชุดเดียวกับที่ Perplexity เรียกว่า Code Mode ตัว harness นี้มีเครื่องมือ ไฟล์ และคำสั่งให้โมเดล และบริบทของงานอยู่ที่นี่ ไม่ใช่ในโมเดลใดโมเดลหนึ่ง ได้แก่ บทสนทนากับ agent ความรู้เกี่ยวกับฐานโค้ด และการตัดสินใจสำคัญด้านผลิตภัณฑ์ ผู้ใช้สามารถเลือกโมเดลต่างกันได้ตามงาน และแม้ภายในงานเดียว ก็สลับไปใช้โมเดลของผู้ให้บริการอื่นระหว่างสองข้อความได้ โดยงานยังเก็บประวัติไว้ เมื่อมีโมเดล frontier ใหม่เปิดตัว ก็ย้ายไปใช้กลางงานได้โดยคงบริบทที่สร้างไว้ และโมเดลสองตัวสามารถจับคู่กันได้ ตัวหนึ่งเขียนโค้ด อีกตัวรีวิว

## Compute ตามที่งานต้องการ

Connected Devices เชื่อมแล็ปท็อป เวิร์กสเตชัน และเซิร์ฟเวอร์ Linux หรือ GPU ระยะไกลกับแอป Mac และ CLI และนำเข้าการตั้งค่า SSH ที่มีอยู่ได้ งานที่ทดสอบเพียงการ checkout ก็รันบนแล็ปท็อปได้ ส่วนงานทดสอบที่ฐานข้อมูล staging ที่ไม่มีที่อยู่สาธารณะ ต้องรันบนเครื่องที่เข้าถึงฐานข้อมูลนั้นได้ และงานทดสอบ GPU สามารถรันบน NVIDIA DGX ได้ งานที่เริ่มในแอป Mac หรือ CLI ติดตามได้จากเว็บ Slack iOS หรือ Android ซึ่งผู้ใช้ยังรีวิว diff ได้ด้วย จึงปิดแล็ปท็อปแล้วงานก็ดำเนินต่อได้

## Agent ที่ทำงานยาวต่อเนื่อง

Perplexity Teammates คือ agent เฉพาะที่ยรับงานประจำและทำงานต่อได้หลังปิดแล็ปท็อป ผู้ใช้มอบหมายงานให้ Teammate ผ่าน Perplexity หรือ Slack Teammate จะทักกลับมาแจ้งคืบหน้า และจะไม่ลงมือทำงานสำคัญโดยไม่ต้องอนุมัติ Teammate ยืนอยู่บนงานเดิมและเก็บประวัติว่าทำอะไรไว้เมื่อไร ส่วน Projects ที่แชร์ร่วมกันบนเว็บและ Slack ดึงทีมและ Teammate หลายตัวเข้าด้วยกันในพื้นที่ทำงานเดียวพร้อมสถานะรีโพซิทอรีแบบสด

## ตัวเลข benchmark ที่บริษัทอ้าง

บน Artificial Analysis Coding Agent Index ซึ่งเป็นการทดสอบอิสระและระบุวันที่ 17 ธันวาคม 2026 ในโพสต์ของ Perplexity CLI ของ Perplexity ติดอันดับหนึ่งด้วยคะแนน 60.2 ดัชนีนี้เฉลี่ยจากสามชุดการทดสอบที่ครอบคลุม 322 งาน ทั้งการแก้โค้ดในรีโพซิทอรีเปิด งานในเทอร์มินัล และคำถามเกี่ยวกับการเปลี่ยนแปลงในฐานโค้ด และให้คะแนน agent แต่ละตัวในฐานะโมเดลบวกกับ harness ของตน คะแนนของ Perplexity มาจากการตั้งค่าหลายโมเดล โดย Gemini 4 Carbon (ระดับ high) เขียนโค้ด และ Claude Opus 5.5 (ระดับ max) รีวิว ส่วนองค์ประกอบคือ FrontierCode-AA 2.0 ที่ 46.3, Terminal-Bench 4.1 ที่ 67.7 และ SWE-Atlas-QnA-AA ที่ 66.7 ในเครื่องมือของผู้ให้บริการเอง Perplexity ระบุว่า Gemini 4 Carbon ได้ 55 และ Claude Opus 5.5 ได้ 58 The Next Web รายงานว่า GitHub Copilot ตามมาห่างเพียง 0.1 คะแนนที่ 60.1 และ Claude Code ที่ใช้ Claude Fable 5.2 ได้ 58.5

Perplexity ยังทดสอบ Terminal-Bench 4.1 ชุดการทดสอบงานบรรทัดคำสั่ง 66 งาน กับโมเดล frontier จาก Anthropic, OpenAI และ Google โดยรันแต่ละโมเดลทั้งในเครื่องมือของ Perplexity และในเครื่องมือของผู้ให้บริการต้นทาง (Claude Code, Codex หรือ Antigravity) ที่ระดับความพยายามต่ำ กลาง และสูง บริษัทระบุว่าอัตราผ่านงานของตนอยู่ในช่วงไม่เกิน 2 จุดเปอร์เซ็นต์จากเครื่องมือต้นทางในทุกระดับโมเดล โดยมีต้นทุน API เทียบเท่ากับ Antigravity ต่ำกว่า Codex 21 เปอร์เซ็นต์ และต่ำกว่า Claude Code 28 เปอร์เซ็นต์ ตัวอย่างที่บริษัทเผยแพร่คือ Claude Opus 5.5 ระดับ high ซึ่งเครื่องมือของ Perplexity ทำอัตราผ่าน 56 เปอร์เซ็นต์ ด้วยต้นทุนเฉลี่ย 3.04 ดอลลาร์ เทียบกับ Claude Code ที่ 55 เปอร์เซ็นต์ และต้นทุนเฉลี่ย 4.31 ดอลลาร์

## Perplexity ใช้เครื่องมือของตนเอง

Perplexity ระบุว่า pull request ส่วนใหญ่ในรีโพซิทอรีทั้งหมดของบริษัทถูกเขียน รีวิว และ merge ครบวงจรด้วย Perplexity Computer บน CobbleDB ระบบจัดเก็บข้อมูลที่ Perplexity ใช้ดึงหน้าเว็บเวลาค้นหา วิศวกรสองคนทำงานร่วมกับ coding agent หลายร้อยตัวเพื่อสร้างโครงสร้างพื้นฐานหลักภายในสองเดือน วิศวกรวางสถาปัตยกรรมและตัดสินใจว่าจะนำอะไรขึ้นใช้งานจริง ส่วน agent ติดตามงานข้ามการรีวิวโค้ด การ build และการ rollout หลังการย้ายครั้งนั้น ค่ามัธยฐานของเวลาอ่านหน้าเว็บหนึ่งชุดลดลงจาก 31.4 มิลลิวินาที เหลือ 5.6 มิลลิวินาที ตามโพสต์

Aravind Srinivas หัวหน้าผู้บริหารเขียนบน X ตามที่ The Next Web อ้างว่า ในสัปดาห์แรกของเดือนธันวาคม pull request ของบริษัท 80 เปอร์เซ็นต์ถูกสร้างขึ้นด้วย Perplexity เขาบอกว่า pull request ที่ถูก merge เพิ่มเป็น 3.7 เท่าในช่วงหกเดือน เหตุการณ์ลดลง 11 เปอร์เซ็นต์ในช่วงสามเดือนที่ผ่านมา และอัตราโค้ดที่ถูกย้อนกลับลดลงมากกว่า 55 เปอร์เซ็นต์ เขายังบอกว่าเวอร์ชันสำหรับเบราว์เซอร์และ Windows และการสนับสนุนระดับองค์กรกำลังจะมา

## การเปิดใช้งาน

Perplexity for Engineering ใช้ได้วันนี้ในแอป Mac และ Perplexity CLI (macOS และ Linux) สำหรับแพ็กเกจ Pro และ Max ทุกแบบ ผู้ใช้ที่ใช้ Claude Code หรือ Codex อยู่สามารถย้ายแชท skills และ remote MCP servers ของตนได้ ตามเอกสารการย้ายที่ Perplexity ลิงก์ไว้ สำหรับทีม Perplexity Enterprise เพิ่มการควบคุมด้านตัวตน การกำกับดูแล การแชร์ และการจัดการทรัพยากร และทีมสามารถแชร์ skills ระดับองค์กรภายใต้งบเดียวที่เป็นกลางต่อโมเดล The Next Web ยังบันทึกว่าเมื่อเดือนกรกฎาคม มีการรายงานว่า Perplexity กำลังสร้างเครื่องมือเขียนโค้ดภายในภายใต้ชื่อ Teammate ซึ่งตอนนี้กลายเป็นชื่อของ agent เฉพาะในผลิตภัณฑ์แล้ว และการเปิดตัวนี้ตามอัพเดตปลายปีเมื่อ 14 ธันวาคม ที่ Srinivas บอกว่ารอบระดมทุนใหม่ประเมินค่า Perplexity ที่ 3.5 หมื่นล้านดอลลาร์โดยมีการลงทุนจาก Nvidia

## ข้อควรระวัง

- คะแนน 60.2 บน Coding Agent Index เป็นการตั้งค่าหลายโมเดล (Gemini 4 Carbon เขียน, Claude Opus 5.5 รีวิว) ใน harness ของ Perplexity ไม่ใช่คะแนนของโมเดลเดี่ยว ส่วนหน้าดัชนีของ Artificial Analysis เองไม่ได้ดึงมาในบทความนี้ และลิงก์จากโพสต์ของ Perplexity
- ตัวเลขต้นทุน (ต่ำกว่า Codex และ Claude Code 21 และ 28 เปอร์เซ็นต์ เทียบเท่ากับ Antigravity) มาจากการทดสอบ Terminal-Bench ของ Perplexity เอง ไม่ใช่ benchmark อิสระ
- ตัวเลขของ GitHub Copilot (60.1) และ Claude Code (58.5) เป็นการอ่านดัชนีเดียวกันของ The Next Web
- ตัวเลขการใช้งานภายในของ Srinivas มาจากโพสต์ X ของเขา อ้างผ่าน The Next Web (X บล็อกการดึงข้อมูลโดยตรง)
- ตัวเลข CobbleDB และเอกสารการย้ายมาจากโพสต์ของ Perplexity เองและหน้าที่ลิงก์ไว้ โดยไม่ได้ดึงโพสต์ CobbleDB และเอกสารเหล่านั้นแยกต่างหาก

## แหล่งข้อมูล

- [บล็อก Perplexity: Introducing Perplexity for Engineering](https://www.perplexity.ai/hub/blog/introducing-perplexity-for-engineering): ดึงมาทั้งหน้า; แหล่งข้อมูลต้นทาง 17 ธันวาคม 2026 การเปิดตัวและการเปิดใช้งาน Code Mode และการสลับโมเดลกลางงาน Connected Devices Teammates ตัวเลข Coding Agent Index และองค์ประกอบ ตาราง Terminal-Bench ตัวเลข CobbleDB และลิงก์การย้ายกับองค์กร
- [The Next Web: Perplexity launches a coding agent that swaps AI models mid-task](https://thenextweb.com/news/perplexity-for-engineering-coding-agent-claude-code-codex): ดึงมาทั้งหน้า; 18 ธันวาคม 2026 โดย Ana Maria Constantin; ตัวเลข Copilot 60.1 และ Claude Fable 5.2 58.5 ประวัติ Teammate และรายงานเดือนกรกฎาคม รอบระดมทุน 14 ธันวาคม มูลค่า 3.5 หมื่นล้านดอลลาร์ และคำพูดจากโพสต์ X ของ Srinivas
- [Artificial Analysis Coding Agent Index](https://artificialanalysis.ai/agents/coding-agents): ลิงก์จากโพสต์ของ Perplexity; ไม่ได้ดึงแยกต่างหาก
- [บล็อก Perplexity: CobbleDB](https://www.perplexity.ai/hub/blog/cobbledb): ลิงก์จากโพสต์ของ Perplexity; ไม่ได้ดึงแยกต่างหาก
- [เอกสารการย้ายจาก Claude Code และ Codex](https://github.com/perplexityai/perplexity/blob/main/docs/getting-started/migrate-from-claude-and-codex.md): ลิงก์จากโพสต์ของ Perplexity; ไม่ได้ดึงแยกต่างหาก
- [Aravind Srinivas บน X](https://x.com/AravSrinivas/status/2133618590335094924): ผ่าน The Next Web; X บล็อกการดึงข้อมูลโดยตรง

---

## เกี่ยวกับบทความนี้

บทความนี้เรียบเรียงด้วยความช่วยจาก AI (AI-assisted) โดยสรุปและแปลจากแหล่งข้อมูลต้นทางที่ลิงก์ไว้ข้างต้น ข้อเท็จจริงและตัวเลขทั้งหมดอ้างอิงจากรายงานต้นทางเหล่านั้น

เผยแพร่: 19 ธันวาคม 2026 · อัพเดตล่าสุด: 19 ธันวาคม 2026

**แจ้งแก้ไข:** หากพบข้อผิดพลาดในบทความนี้ กรุณาแจ้งทีมบรรณาธิการของ Meerkat Updates ผ่านช่องทางติดต่อของเว็บไซต์ (อีเมลรับแจ้งแก้ไข: กำลังเตรียมการโดยทีม)
