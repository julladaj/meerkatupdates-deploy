---
title: "OpenAI ประกาศโมเดลของตัวเองเขียนและจูนเคอร์เนล inference สำหรับชิปของ Etched จากเอกสารเพียงอย่างเดียว ทำถึง 97% ของเพดานประสิทธิภาพภายใน 28 ชั่วโมง"
date: 2026-12-18T07:00:00+07:00
lastmod: 2026-12-18T07:00:00+07:00
categories: ["AI"]
tags: ["OpenAI", "Etched", "Sohu", "Kimi K3", "Moonshot AI", "DeepSeek", "inference", "kernels", "roofline", "MLA"]
description: "OpenAI เผยแพร่บทความเมื่อ 18 ธันวาคม 2026 ร่วมมือกับสตาร์ตอัพชิป Etched โดยโมเดลของตัวเองสร้างเคอร์เนล Kimi-K3 Gated MLA ที่แม่นยำเชิงตัวเลขสำหรับชิปเร่งของ Etched จากเอกสารเพียงอย่างเดียว และจูนถึง 97% ของ roofline ภายใน 28 ชั่วโมง เมื่อเริ่มจาก implementation ที่วิศวกรเคอร์เนลผู้เชี่ยวชาญและ AI เอเจนต์จูนไว้แล้ว โมเดลเพิ่มอัตรา prefill ต่อชิปของ Kimi-K3-2.8T ขึ้น 14.2% ภายใน 30 ชั่วโมง และเพิ่มความเร็ว decode ของ DeepSeek-V3.1 ขึ้น 27%, 49% และ 116% ที่ concurrency 1, 16 และ 256 ตามลำดับ สถาปัตยกรรมและสภาพแวดล้อมการโปรแกรมของ Etched ไม่อยู่ในข้อมูลฝึกของโมเดล ตัวเลขทั้งหมดเป็นคำอ้างของ OpenAI เอง"
summary: "OpenAI เผยแพร่บทความเมื่อ 18 ธันวาคม 2026 ชื่อ \"From better models to faster inference with Etched\" อธิบายความร่วมมือกับสตาร์ตอัพชิป Etched โดยโมเดลของตัวเองพัฒนาและจูนซอฟต์แวร์ inference โดยอัตโนมัติสำหรับสถาปัตยกรรมที่ไม่อยู่ในข้อมูลฝึกของโมเดล ภายในเวลาไม่กี่ชั่วโมง ตามเอกสารสำหรับ programming model และสถาปัตยกรรมของ Etched โมเดลสร้างเคอร์เนล Kimi-K3 Gated MLA ที่แม่นยำเชิงตัวเลขและจูนถึง 97% ของ roofline ภายใน 28 ชั่วโมง โดยผลลัพธ์มี cosine similarity เกิน 0.999 เทียบกับอ้างอิง Roofline คือการประมาณเพดานประสิทธิภาพของงานหนึ่งตามขีดจำกัดด้าน compute และ memory bandwidth ของฮาร์ดแวร์ อีกชุดผลเริ่มจาก implementation ของ Kimi-K3 ที่วิศวกรผู้เชี่ยวชาญและ AI เอเจนต์จูนไว้แล้ว โมเดลเพิ่มอัตรา prefill ต่อชิปขึ้น 14.2% ภายใน 30 ชั่วโมงบน Kimi-K3-2.8T โดยผลลัพธ์ใกล้เคียงเดิม ส่วนการ decode บน DeepSeek-V3.1 671B โมเดลเพิ่มประสิทธิภาพที่ concurrency 1, 16 และ 256 ขึ้น 27%, 49% และ 116% โดย KL divergence ไม่เกิน 0.015 แต่ละระดับ และบนเคอร์เนล Kimi KDA Decode ที่ concurrency 8 โมเดลชนะเกณฑ์ที่วิศวกรจูนไว้ขึ้น 21.25% OpenAI สรุปว่าโมเดลสามารถนำไปใช้กับแพลตฟอร์ม compute ที่หลากหลายได้อย่างทั่วถึง และความร่วมมือกับ Etched จะดำเนินต่อไปขณะที่ Etched ขยายสู่การผลิตจำนวนมาก"
images: ["images/openai-etched-inference-kernels-480.webp", "images/openai-etched-inference-kernels-800.webp", "images/openai-etched-inference-kernels-900.webp"]
image_credit:
  description: "ภาพประกอบข่าวจาก openai.com: ภาพต้นฉบับจากหน้าบทความของแหล่งข่าว"
  credit: "ภาพต้นฉบับ: OpenAI (ภาพประกอบในหน้าบทความต้นฉบับ); ดัดแปลงโดย meerkatupdates เพียงย่อขนาดและครอปตามเลย์เอาต์; license: ไม่ระบุโดยแหล่งภาพ ภาพลิขสิทธิ์เป็นของ OpenAI"
  terms: "ใช้ประกอบข่าวโดยระบุเครดิต ไม่สื่อถึงการรับรองหรือความสัมพันธ์กับใคร ชื่อบริษัท โลโก้ และชื่อผลิตภัณฑ์เป็นเครื่องหมายการค้าของเจ้าของที่ระบุ"
  made: "ย่อขนาดและครอปจากภาพประกอบต้นฉบับของ OpenAI ไม่เปลี่ยนเนื้อหาภาพ"
  source: "https://openai.com/index/faster-inference-with-etched"
---
OpenAI เผยแพร่บทความเมื่อ 18 ธันวาคม 2026 ชื่อ "From better models to faster inference with Etched" อธิบายความร่วมมือกับสตาร์ตอัพชิป Etched ที่โมเดลของตัวเองพัฒนาและจูนซอฟต์แวร์ inference โดยอัตโนมัติสำหรับสถาปัตยกรรมฮาร์ดแวร์ที่ไม่อยู่ในข้อมูลฝึกของโมเดล ภายในเวลาไม่กี่ชั่วโมง การพัฒนาและจูนเคอร์เนลสำหรับชิปใหม่ตามปกติต้องมีความเข้าใจลึกในฮาร์ดแวร์เป้าหมายและงานวิศวกรรมเคอร์เนลอย่างละเอียดรอบคอบ บทความระบุว่าความร่วมมือนี้แสดงให้เห็นว่าโมเดลของ OpenAI เร่งกระบวนการนี้ได้ดีเพียงใด

## จากเอกสารสู่ 97% ของ roofline

ตามเอกสารที่ OpenAI ให้สำหรับ programming model และสถาปัตยกรรมของ Etched โมเดลสร้างเคอร์เนล Kimi-K3 Gated MLA ที่แม่นยำเชิงตัวเลขและจูนให้ถึง 97% ของ roofline ภายใน 28 ชั่วโมง Roofline คือการประมาณเพดานประสิทธิภาพของงานหนึ่งตามขีดจำกัดด้าน compute และ memory bandwidth ของฮาร์ดแวร์ เคอร์เนลที่จูนแล้วมี cosine similarity เกิน 0.999 เทียบกับอ้างอิง ซึ่ง OpenAI เสนอเป็นหลักฐานของแม่นยำเชิงตัวเลข ไม่ใช่แค่ความเร็ว

Kimi-K3 คือโมเดลเปิดของ Moonshot AI งานเคอร์เนลนี้มุ่งที่กลไก attention ภายในโมเดล และตัวเลขของบทความครอบคลุมทั้งการสร้างเคอร์เนลจากศูนย์และการจูน implementation ที่มีอยู่แล้ว OpenAI ระบุว่าโมเดลเร่งการพัฒนาบนฮาร์ดแวร์ใหม่ได้ ทำในหลักชั่วโมงและหลักวันได้ในสิ่งที่เดิมทีมต้องใช้เวลาหลายสัปดาห์ถึงหลายเดือน

## จูน implementation ที่วิศวกรจูนไว้แล้ว

สถาปัตยกรรมและสภาพแวดล้อมการโปรแกรมของ Etched ไม่อยู่ในข้อมูลฝึกของโมเดลตามบทความ เมื่อเริ่มจาก implementation ของ Kimi-K3 ที่วิศวกรเคอร์เนลผู้เชี่ยวชาญและ AI เอเจนต์จูนไว้แล้ว โมเดลเพิ่มอัตรา prefill ต่อชิปขึ้น 14.2% ภายใน 30 ชั่วโมงบน Kimi-K3-2.8T โดยผลลัพธ์มี cosine similarity เกิน 0.999 เทียบกับของเดิม การทำงาน prefill ที่ดีสำคัญต่อ inference สมัยใหม่ซึ่งประมวลผล context และ prompt ยาวขึ้นเรื่อย ๆ ตามบทความ

สำหรับช่วง decode คือช่วงที่โมเดลสร้างผลลัพธ์ส่งกลับผู้ใช้ โมเดลเพิ่มประสิทธิภาพบน DeepSeek-V3.1 671B ทุกกระดับ concurrency ขึ้น 27% ที่ C=1, 49% ที่ C=16 และ 116% ที่ C=256 โดย KL divergence ไม่เกิน 0.015 แต่ละระดับ แนวทางนี้ยังใช้ได้กับเคอร์เนลประเภทอื่นในโมเดลด้วย บนเคอร์เนล Kimi KDA Decode ที่ concurrency 8 โมเดลชนะเกณฑ์ที่วิศวกรจูนไว้ขึ้น 21.25% OpenAI ระบุว่าผลแสดงว่าโมเดลนำเทคนิคการจูนไปใช้กับฮาร์ดแวร์นอกข้อมูลฝึก โดยใช้ข้อมูลจากการวัดเพื่อค้นพบว่าปรับอะไรได้จริง และความสามารถในการนำไปใช้กับแพลตฟอร์ม compute ที่หลากหลายกำลังเป็นทักษะใหม่ที่สำคัญ

บทความปิดท้ายด้วย OpenAI ที่ตื่นเต้นที่จะร่วมมือกับ Etched ต่อเพื่อปลดล็อกประสิทธิภาพสูงสุดของระบบเจเนอเรชันแรกของ Etched ขณะที่บริษัทขยายสู่การผลิตจำนวนมาก ข่าวรองระบุชื่อระบบเจเนอเรชันแรกว่า Sohu ชิปเร่งเฉพาะทางของ Etched แม้ตัวบทความไม่ได้ใช้ชื่อชิป

## ข้อควรระวัง

ตัวเลขประสิทธิภาพทั้งหมดเป็นคำอ้างของ OpenAI เองในบทความ และยังไม่ได้รับการตรวจยืนยันอิสระสำหรับบทความนี้ ตัวเลข 97% เทียบกับ roofline ที่ประมาณไว้สำหรับฮาร์ดแวร์ คำอธิบายใน feed ของ OpenAI เองเรียกว่า "estimated performance ceiling" บทความไม่ได้บอกว่าโมเดล OpenAI ตัวไหนทำงานเคอร์เนล ผล prefill 14.2% วัดเทียบ implementation ที่วิศวกรผู้เชี่ยวชาญและ AI เอเจนต์จูนไว้แล้ว ไม่ใช่เทียบเกณฑ์จากศูนย์ ส่วนผลจากศูนย์คือเคอร์เนล 97% ของ roofline ที่สร้างจากเอกสาร ชื่อชิป Sohu มาจากข่าวรอง ไม่ใช่จากบทความ เรื่องเวลา: หน้าเว็บระบุวันที่ 18 ธันวาคม 2026 โดยไม่มีเวลาเผยแพร่ feed ข่าวของ OpenAI ระบุ pubDate เป็น Fri, 18 Dec 2026 00:00:00 GMT ซึ่ง front matter ใช้ตามกฎ feed-pubDate และ cellcog รายงานว่าโพสต์ขึ้นเมื่อ 22:30 UTC ของวันที่ 18 ธันวาคม (cellcog ยังไม่ได้ดึงตรวจ ข้อความผ่านดัชนีค้นหายังไม่ได้ดึง)

## แหล่งข้อมูล

- [OpenAI: From better models to faster inference with Etched](https://openai.com/index/faster-inference-with-etched): แหล่งหลัก; ดึงมาตรวจฉบับเต็ม; 18 ธันวาคม 2026; feed ข่าวของ OpenAI ระบุ pubDate เป็น Fri, 18 Dec 2026 00:00:00 GMT ซึ่ง front matter ใช้; ข้อความฉบับเต็มที่ใช้ในบทความนี้

- [cellcog: OpenAI's Models Wrote a Kernel for Etched's New Chip](https://cellcog.ai/blog/openai-etched-kernel): รายงานว่าโพสต์ขึ้นเมื่อ 22:30 UTC ของวันที่ 18 ธันวาคม 2026; ผ่านดัชนีค้นหายังไม่ได้ดึง

- [MLQ: OpenAI models tune Etched chip kernels to 97% of roofline in 28 hours](https://mlq.ai/news/openai-models-tune-etched-chip-kernels-to-97-of-roofline-in-28-hours): ผ่านดัชนีค้นหายังไม่ได้ดึง

- [Alpha Signal: OpenAI Agents Hit 97% of Roofline in 28 Hours](https://alphasignal.ai/news/openai-agents-write-etched-s-sohu-chip-to-97-peak-speed-in-28-hours): ระบุชื่อชิป Sohu; ผ่านดัชนีค้นหายังไม่ได้ดึง

- [Interesting Engineering: OpenAI models write software for unfamiliar chips, hit 97% of peak speed in 28 hours](https://interestingengineering.com/ai-robotics/openai-models-etched-chips-97-percent-roofline-28-hours): ผ่านดัชนีค้นหายังไม่ได้ดึง

- [emergent.sh: OpenAI Models Optimize Etched Inference Kernels in Hours](https://emergent.sh/news/openai-models-optimize-etched-inference-kernels-hours): แสดงตัวเลข prefill 14.2% และ cosine 0.999; ผ่านดัชนีค้นหายังไม่ได้ดึง

- [AI Weekly alert](https://aiweekly.co/alerts/openai-says-its-models-wrote-an-etched-kimi-k3-kernel-to-97-of-roofline-in-28): ผ่านดัชนีค้นหายังไม่ได้ดึง

- [Sulat: OpenAI's models wrote a Kimi K3 kernel for Etched's chip](https://news.sulat.com/2026/12/19/openai-etched-kernels): 19 ธันวาคม 2026; ผ่านดัชนีค้นหายังไม่ได้ดึง

---

## เกี่ยวกับบทความนี้

บทความนี้เรียบเรียงด้วยความช่วยจาก AI (AI-assisted) โดยสรุปและแปลจากแหล่งข้อมูลต้นทางที่ลิงก์ไว้ข้างต้น ข้อเท็จจริงและตัวเลขทั้งหมดอ้างอิงจากรายงานต้นทางเหล่านั้น

เผยแพร่: 18 ธันวาคม 2026 · อัพเดตล่าสุด: 18 ธันวาคม 2026

**แจ้งแก้ไข:** หากพบข้อผิดพลาดในบทความนี้ กรุณาแจ้งทีมบรรณาธิการของ Meerkat Updates ผ่านช่องทางติดต่อของเว็บไซต์ (อีเมลรับแจ้งแก้ไข: กำลังเตรียมการโดยทีม)
