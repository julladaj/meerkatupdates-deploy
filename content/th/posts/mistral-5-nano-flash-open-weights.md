---
title: "Mistral เปิดตัว Mistral 5 Nano และ Flash โมเดล open-weight ที่พัฒนาร่วมกับ Nvidia ท้าทายโมเดลเปิดของจีน"
date: 2026-12-18T07:00:00+07:00
lastmod: 2026-12-18T07:00:00+07:00
images: ["images/mistral-5-nano-flash-open-weights-480.webp", "images/mistral-5-nano-flash-open-weights-800.webp", "images/mistral-5-nano-flash-open-weights-900.webp"]
image_credit:
  description: "ภาพประกอบข่าวจาก mistral.ai: ภาพต้นฉบับจากหน้าบทความของแหล่งข่าว"
  credit: "ภาพต้นฉบับ: mistral.ai (ภาพประกอบในหน้าบทความต้นฉบับ); ดัดแปลงโดย meerkatupdates เพียงย่อขนาดและครอปตามเลย์เอาต์; license: ไม่ระบุโดยแหล่งภาพ ภาพลิขสิทธิ์เป็นของ mistral.ai"
  terms: "ใช้ประกอบข่าวโดยระบุเครดิต ไม่สื่อถึงการรับรองหรือความสัมพันธ์กับใคร ชื่อบริษัท โลโก้ และชื่อผลิตภัณฑ์เป็นเครื่องหมายการค้าของเจ้าของที่ระบุ"
  made: "ย่อขนาดและครอปจากภาพประกอบต้นฉบับของ mistral.ai ไม่เปลี่ยนเนื้อหาภาพ"
  source: "https://mistral.ai/news/mistral-5/"
categories: ["AI"]
tags: ["Mistral", "open weights", "Nvidia", "Mistral 5", "Nano", "Flash", "ยุโรป", "จีน"]
description: "บริษัท AI ของฝรั่งเศส Mistral ปล่อยเวอร์ชันทดลองของ Mistral 5 Nano และ Mistral 5 Flash โมเดล open-weight ที่พัฒนาร่วมกับ Nvidia โดยตั้งเป้าพิสูจน์ว่าโมเดลเปิดขนาดเล็กจากยุโรปและสหรัฐฯ เดินเคียงข้างโมเดลจีนขนาดใหญ่ที่ยังครองอันดับสูงสุดของวงการโมเดลเปิดได้"
summary: "Mistral 5 Nano มีพารามิเตอร์ 9.5 หมื่นล้าน ตัว ทำงานจริง 7 พันล้านตัวต่อคำขอ และรันบน GPU Hopper ตัวเดียวของ Nvidia ได้ ส่วน Mistral 5 Flash มี 4.21 แสนล้านพารามิเตอร์ ทำงานจริง 2.4 หมื่นล้านตัวต่อคำขอ และได้คะแนน 40.4 บนดัชนี Intelligence Index ของ Artificial Analysis ซึ่งจัดให้ Flash เป็นโมเดล open-weight ที่พัฒนาอยู่นอกจีนที่ได้คะแนนสูงสุด ทั้งสองอยู่ใต้ใบอนุญาตดัดแปลงจาก MIT ราคาเริ่มที่ 0.105 ดอลลาร์ต่อน้ำเข้าล้านโทเคน และน้ำหนักโมเดลอยู่บน Hugging Face"
---

บริษัท AI ชาวฝรั่งเศส Mistral ได้ปล่อยเวอร์ชันทดลองของโมเดล open-weight ใหม่สองตัว Mistral 5 Nano และ Mistral 5 Flash ออกมาเมื่อวันที่ 17 ธันวาคม 2026 โดยพัฒนาร่วมกับ Nvidia และตั้งเป้าพิสูจน์ว่าโมเดลขนาดเล็กจากยุโรปและสหรัฐฯ จะเดินเคียงข้างโมเดลจีนขนาดใหญ่กว่าที่ยังครองอันดับสูงสุดของวงการโมเดลเปิดได้ ทั้งสองเปิดรุ่นที่ 5 ของบริษัท และบริษัทตั้งชื่อสกุลของโมเดลคู่นี้ว่า "NemoChonks" โดยอ้างอิงจากตระกูล Nemotron ของ Nvidia และบอกว่ามีการพัฒนาต่อไปอีก

## สองโมเดลเล็ก คำอ้างใหญ่

โมเดล open-weight คือโมเดล AI ที่ใครก็ดาวน์โหลดไฟล์ไปรันเองได้ และแล็บจีนครองส่วนนี้ไว้หนักมาก: ข้อมูลจาก OpenRouter ที่ Business Bearings อ้างถึงชี้ว่าโมเดลจีนได้ 83% ของการใช้โมเดล open-weight คำตอบของ Mistral คือโมเดลแบบ mixture-of-experts สองตัว ซึ่งออกแบบให้รันเฉพาะส่วนหนึ่งของเครือข่ายต่อหนึ่งโทเคน

Mistral 5 Nano มีพารามิเตอร์ 9.5 หมื่นล้าน ตัว ทำงานจริง 7 พันล้านตัวต่อคำขอ Mistral ระบุว่าเล็กกว่าโมเดล frontier โดยเฉลี่ยราว 10 เท่า รันบน GPU Hopper ตัวเดียวของ Nvidia ได้ และให้สติปัญญาต่อดอลลาร์ได้ดีกว่าโมเดลเปิดใด ๆ ปัจจุบัน

Mistral 5 Flash ใหญ่กว่าที่พารามิเตอร์ 4.21 แสนล้าน ตัว ทำงานจริง 2.4 หมื่นล้านตัวต่อคำขอ และ Mistral ระบุว่าทำงานเทียบเท่าโมเดลล่าสุดของ DeepSeek, GLM และ Qwen โดยขนาดเล็กกว่ามาก

บนดัชนี Intelligence Index ของ Artificial Analysis ซึ่งรวมการประเมินงานความรู้ การเขียนโค้ด และวิทยาศาสตร์ กราฟของ Mistral เองวาง Flash ไว้ที่ 40.4 เทียบกับ 40.6 ของ DeepSeek V4.1 Flash 1214 และ 46.5 ของ Kimi K3.1 Pro จาก Moonshot ส่วน Artificial Analysis ซึ่งเผยแพร่ดัชนีนี้ จัดให้ Flash เป็นโมเดล open-weight ที่พัฒนาอยู่นอกจีนที่ได้คะแนนสูงสุด และอันดับสามของโมเดล open-weight ทุกตัว นำหน้า Amazon Ergo

โมเดลทั้งสองรับทั้งข้อความและรูปภาพ และมีหน้าต่างบริบทยาวถึง 1 ล้านโทเคน ตามบัตรโมเดล (model card) ของทั้งสองตัว

## สร้างร่วมกับ Nvidia

Mistral ระบุว่าโมเดลทั้งสองสร้างกับ Nvidia บนแพลตฟอร์ม DSX AI Factory Platform ในฐานะส่วนหนึ่งของ Nemotron Coalition โดยเทรนร่วมกันระหว่างทีมเทรนของ Mistral และ Nemotron แล้วตามด้วยเฟส post-training ที่ Mistral ทำเองบนโครงสร้างพื้นฐานของบริษัทในยุโรป

Pierre Stock รองประธานฝ่ายวิทยาศาสตร์ของ Mistral บอกกับ TechCrunch ว่าการปล่อยครั้งนี้ "ก้าวหน้าขอบเขตของโมเดล open-weight อย่างมาก" และจุดขายเรื่องแหล่งที่มาหมายความว่า "ไม่มีเหตุผลที่บริษัทยุโรปต้องยุ่งกับโมเดลเปิดของจีนอีกต่อไป" ตามการรายงานของ Sulat การรัน Flash ต้องใช้ H100 แปดตัว หรือ H200 สี่ตัว หรือ B200/B300 สองตัว ส่วน Nano อยู่บน H100 หรือ H200 ตัวเดียว การปล่อยครั้งนี้มาไม่กี่วันหลัง Mistral ประกาศระดมทุนผ่านหนี้ 229 ล้านยูโร (ประมาณ 250 ล้านดอลลาร์) เพื่อขยายศูนย์ข้อมูลในฝรั่งเศส ตาม Chip Dispatch

## ราคา ใบอนุญาต และการเข้าถึง

ทั้งสองเป็นเวอร์ชันทดลอง (preview) น้ำหนักโมเดลอยู่บน Hugging Face และใช้งานผ่าน OpenRouter, แพลตฟอร์ม Mistral และแผนเสียเงินของ Mistral Vibe ได้ Mistral วางราคา Flash ที่ 0.21 ดอลลาร์ต่อน้ำเข้าล้านโทเคน และ 0.60 ดอลลาร์ต่อเอาต์พุตล้านโทเคน ส่วน Nano ถูกกว่าครึ่ง ใบอนุญาต Mistral Ecosystem Open-Weight 5 เป็นใบอนุญาตดัดแปลงจาก MIT: ใช้ได้ฟรีโดยพื้นฐาน ยกเว้นธุรกิจรับโฮสต์โมเดลและองค์กรที่มีรายได้เกิน 1 พันล้านดอลลาร์ต่อปี ซึ่งต้องทำสัญญาแยกต่างหาก ตาม AI Chat Daily และ The Diary of AI

## การทดสอบของ Mistral เอง

Mistral แปลง pull request ที่ merge แล้ว 200 รายการจาก monorepo ของบริษัทตัวเอง โดยกันทั้งหมดไว้นอกข้อมูลเทรน แล้วทำเป็นการประเมินด้านการเขียนโค้ด โมเดลของบริษัทไปจากแก้ปัญหาได้ 6% ของงานเหล่านี้ (Devstral 2) เป็น 60% (Mistral Large 4 ในเดือนตุลาคม) และเป็น 77% (Mistral 5 Flash) และ Mistral ระบุว่า Nano ให้ผลดีกว่า Mistral Large 4 แต่รันเร็วกว่า 15 เท่า บนการประเมินภายใน 301 งานแบบหลายรอบที่เกี่ยวกับงานความรู้และการทำงานประจำวัน Flash ได้คะแนนสูงกว่า Mistral Large 4 ถึง 45 จุดเปอร์เซ็นต์ และในการประเมินแบบปิดบอดโดย Surge AI Flash ชนะการเปรียบเทียบ 68% เทียบกับ Kimi K3.1 และ 64% เทียบกับ DeepSeek V4.1 Flash 1214

## ขายโมเดลสำหรับป้องกันไซเบอร์

บริษัทยังนำเสนอโมเดลเหล่านี้สำหรับงานป้องกันด้านไซเบอร์ด้วย บนงานป้องกันของดัชนี Artificial Analysis Cyber Index Mistral ระบุว่า Nano เสมอสูงสุดกับโมเดล open model ที่ใหญ่กว่า 28 เท่า ในหมวด และโมเดลทั้งสองปฏิเสธคำขอทางไซเบอร์ที่ผิดกฎหมายได้มากกว่าโมเดล open-weight ใดที่แนวหน้า ทั้งในการทดสอบภายในและบน CyberSecEval 4, StrongREJECT และ JailbreakBench Mistral บอกว่าจะสนับสนุนงาน offensive security ที่ชอบธรรมสำหรับพาร์ตเนอร์ที่ผ่านการตรวจสอบผ่านกระบวนการรู้ลูกค้า (know-your-customer)

ข้อควรระวัง: การทดสอบเปิดตัวส่วนใหญ่เป็นตัวเลขที่ทางบริษัทเองให้มา ตามที่ Business Bearings ชี้ และโมเดลทั้งสองยังเป็นเวอร์ชันทดลองที่ตัวเลขสุดท้ายอาจขยับได้ คะแนนของ Artificial Analysis คือการตรวจสอบอิสระหลัก

## แหล่งข้อมูล

- [Mistral: Mistral 5. Nano and Flash (17 ธันวาคม 2026)](https://mistral.ai/news/mistral-5/): แหล่งข้อมูลหลัก; ดึงมาตรวจฉบับเต็มแล้ว รวมถึงขนาดโมเดล การตั้งชื่อ NemoChonks การร่วมงานกับ Nvidia และ Nemotron Coalition กราฟการทดสอบทั้งหมด ราคา ใบอนุญาต และคำกล่าวด้านการป้องกันไซเบอร์
- [Artificial Analysis: Mistral 5 Flash scores 40 on the Intelligence Index, the leading open weights model developed outside China (17 ธันวาคม 2026)](https://artificialanalysis.ai/articles/mistral-5-flash-and-nano): ตรวจผ่านดัชนีการค้นหาแล้ว; การจัดอันดับอิสระที่อยู่เบื้องหลังตำแหน่ง open-weight
- [Sulat AI & Tech News: Mistral 5 Nano and Flash open models explained (18 ธันวาคม 2026)](https://news.sulat.com/2026/12/18/mistral-5/): ตรวจผ่านดัชนีการค้นหาแล้ว; แหล่งของคำพูดของ Pierre Stock สเปกจาก model card (หน้าต่างบริบท สิ่งแวดล้อมการรัน) และกรอบการปล่อย
- [Chip Dispatch: Mistral Ships Nano and Flash 5 to Challenge China's Open Models (17 ธันวาคม 2026)](https://chipdispatch.com/articles/mistral-ships-nano-and-flash-5-to-challenge-china-s-open-models): ตรวจผ่านดัชนีการค้นหาแล้ว; แหล่งของรายละเอียดการระดมทุน 229 ล้านยูโร และคำพูดของ Stock เรื่องการเทียบกับ Kimi K3.1 และ DeepSeek
- [Business Bearings: Mistral's Two AI Models Put China's Open-Weight Lead Under Pressure (17 ธันวาคม 2026)](https://businessbearings.com/articles/mistrals-two-ai-models-put-chinas-open-weight-lead-under-pressure): ตรวจผ่านดัชนีการค้นหาแล้ว; แหล่งของตัวเลข 83% จาก OpenRouter และข้อควรระวังเรื่องการทดสอบจากฝ่ายขาย
- [AI Chat Daily: Mistral releases open-weight Mistral 5 Flash and Nano with 1M-token context (17 ธันวาคม 2026)](https://www.aichatdaily.com/ai-models/mistral-releases-open-weight-mistral-5-flash-nano-1m-token) และ [The Diary of AI: Mistral AI Releases Mistral 5 Nano and Flash (17 ธันวาคม 2026)](https://thediaryofai.com/open-source/mistral-5-nano-flash-open-weight/): ตรวจผ่านดัชนีการค้นหาแล้ว; แหล่งของข้อยกเว้นรายได้ในใบอนุญาตและตัวเลขโทเคนเทรน

---

## เกี่ยวกับบทความนี้

บทความนี้เรียบเรียงด้วยความช่วยจาก AI (AI-assisted) โดยสรุปและแปลจากแหล่งข้อมูลต้นทางที่ลิงก์ไว้ข้างต้น ข้อเท็จจริงและตัวเลขทั้งหมดอ้างอิงจากรายงานต้นทางเหล่านั้น

เผยแพร่: 18 ธันวาคม 2026 · อัพเดตล่าสุด: 18 ธันวาคม 2026

**แจ้งแก้ไข:** หากพบข้อผิดพลาดในบทความนี้ กรุณาแจ้งทีมบรรณาธิการของ Meerkat Updates ผ่านช่องทางติดต่อของเว็บไซต์ (อีเมลรับแจ้งแก้ไข: กำลังเตรียมการโดยทีม)
