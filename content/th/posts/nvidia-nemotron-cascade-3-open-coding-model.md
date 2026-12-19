---
title: "NVIDIA ปล่อย Nemotron-Labs Cascade-3 โมเดลเปิด 30B แบบ mixture-of-experts ที่ใช้พารามิเตอร์แอกทีฟเพียง 3B สำหรับ agentic coding"
date: 2026-12-18T15:00:00+07:00
lastmod: 2026-12-18T15:00:00+07:00
categories: ["AI"]
tags: ["NVIDIA", "Nemotron", "Cascade-3", "open weights", "mixture of experts", "agentic coding", "OpenMDW", "Mamba", "Hugging Face"]
description: "NVIDIA ปล่อย Nemotron-Labs Cascade-3 เมื่อ 18 ธันวาคม 2026 โมเดลเปิด 30B แบบ mixture-of-experts ที่ใช้พารามิเตอร์แอกทีฟประมาณ 3B ต่อโทเคน มุ่งเป้าที่ agentic coding ตามโมเดลการ์ดบน Hugging Face โมเดล post-train จาก NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 บนเกือบ 1 ล้าน environment และงานข้าม software engineering, terminal use, front-end coding, cybersecurity และการสร้าง 3D มี context สูงสุด 1,048,576 โทเคน และ weights ภายใต้ OpenMDW License Agreement เวอร์ชัน 1.1 ตารางของ NVIDIA เองให้คะแนน 75.7 บน SWE Verified และ 85.3 บน Terminal Bench 2.1 คะแนนทั้งหมดเป็นของ NVIDIA"
summary: "NVIDIA ปล่อย Nemotron-Labs Cascade-3 เมื่อ 18 ธันวาคม 2026 การ์ดโมเดลบน Hugging Face อธิบายว่าเป็นโมเดลเปิด 30B แบบ mixture-of-experts ที่ใช้พารามิเตอร์แอกทีฟ 3B ซึ่งมอบความสามารถ agentic coding ระดับดีที่สุด (best-in-class) ซึ่งเป็นคำอ้างของ NVIDIA เอง เพื่อไปถึงจุดนั้น NVIDIA ระบุว่าขยาย environment และข้อมูลสำหรับ agentic coding อย่างมาสมทบ โดยสร้างเกือบ 1 ล้าน environment และงานข้าม software engineering, terminal use, front-end coding, cybersecurity และการสร้าง 3D Cascade-3 สร้างต่อจากงาน Nemotron-Cascade และ Cascade-2 ที่แล้ว ฝึกด้วย Cascade RL และ multi-domain on-policy distillation หรือ MOPD post-train จาก NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 ซึ่งเป็นเบสเดียวกับ Nemotron-Cascade 2 และเผยแพร่ภายใต้ OpenMDW License Agreement เวอร์ชัน 1.1 การ์ดระบุสถาปัตยกรรม 52 ชั้นจาก Mamba 23 ชั้น, MoE 23 ชั้น และ attention 6 ชั้น พร้อม context สูงสุด 1,048,576 โทเคน ตาราง benchmark ของ NVIDIA เองให้ Cascade-3 ได้ 75.7 บน SWE Verified, 73.1 บน SWE Multilingual, 59.4 บน SWE Pro V1, 95.3 บน SWE Pro V2, 55.4 บน DeepSWE v1.1, 85.3 บน Terminal Bench 2.1, 55.6 บน NL2Repo และ 74.5 บน CyberGym โดยเปรียบเทียบ กับ Qwen3.6 35B-A3B, Qwen3.8 27B, Muse Glimmer-30B, Inkling2 Mini 26B-A5B และ Qwen4 35B-A3B โมเดลรองรับ mini-swe-agent, Claude Code, OpenCode และ OpenHands มีโหมด thinking เป็นค่าเริ่มต้น และรันบน vLLM 0.25.1 ขึ้นไปหลัง endpoint ที่เข้ากันได้กับ OpenAI"
images: ["images/nvidia-nemotron-cascade-3-open-coding-model-480.webp", "images/nvidia-nemotron-cascade-3-open-coding-model-800.webp", "images/nvidia-nemotron-cascade-3-open-coding-model-900.webp"]
image_credit:
  description: "ภาพประกอบข่าวจาก huggingface.co: ภาพต้นฉบับจากหน้าบทความของแหล่งข่าว"
  credit: "ภาพต้นฉบับ: Hugging Face (ภาพประกอบในหน้าบทความต้นฉบับ); ดัดแปลงโดย meerkatupdates เพียงย่อขนาดและครอปตามเลย์เอาต์; license: ไม่ระบุโดยแหล่งภาพ ภาพลิขสิทธิ์เป็นของ Hugging Face"
  terms: "ใช้ประกอบข่าวโดยระบุเครดิต ไม่สื่อถึงการรับรองหรือความสัมพันธ์กับใคร ชื่อบริษัท โลโก้ และชื่อผลิตภัณฑ์เป็นเครื่องหมายการค้าของเจ้าของที่ระบุ"
  made: "ย่อขนาดและครอปจากภาพประกอบต้นฉบับของ Hugging Face ไม่เปลี่ยนเนื้อหาภาพ"
  source: "https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B"
---
NVIDIA ปล่อย Nemotron-Labs Cascade-3 เมื่อ 18 ธันวาคม 2026 โมเดลเปิด 30B แบบ mixture-of-experts ที่ใช้พารามิเตอร์แอกทีฟ 3B มุ่งเป้าที่ agentic coding ตามบทความบนบล็อกวิจัยของ NVIDIA และโมเดลการ์ดที่ NVIDIA เผยแพร่บน Hugging Face การ์ดบน Hugging Face ระบุความสามารถ best-in-class ด้าน agentic coding ซึ่งเป็นคำอ้างของ NVIDIA เอง

## โมเดลนี้คืออะไร

NVIDIA ระบุว่าไปถึงจุดนั้นได้โดยขยาย environment และข้อมูลสำหรับ agentic coding อย่างมาสมทบ โดยสร้างเกือบ 1 ล้าน environment และงานข้าม software engineering, terminal use, front-end coding, cybersecurity และการสร้าง 3D Cascade-3 สร้างต่อจากงาน Nemotron-Cascade และ Cascade-2 ที่แล้ว ฝึกด้วย Cascade RL และ multi-domain on-policy distillation หรือ MOPD โมเดล post-train จาก NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 ซึ่งเป็นเบสเดียวกับ Nemotron-Cascade 2 และเผยแพร่ภายใต้ OpenMDW License Agreement เวอร์ชัน 1.1

ตารางสถาปัตยกรรมในการ์ดระบุพารามิเตอร์รวม 31,577,937,344 โดย 52 ชั้นแบ่งเป็น Mamba 23 ชั้น, MoE 23 ชั้น และ attention 6 ชั้น ขนาดส่วนซ่อน 2,688 ผู้เชี่ยวชาญแบบ routed มี 128 ตัว เลือกใช้ 6 ตัวต่อโทเคน และผู้เชี่ยวชาญแบบ shared มี 1 ตัว จำนวนหัว attention 32 หัว และ KV heads 2 หัว vocabulary 131,072 คำ และ context ที่ตั้งไว้ 1,048,576 โทเคน

## ตัวเลขของ NVIDIA เอง

ในตาราง benchmark ของ NVIDIA เอง Cascade-3 ได้ 75.7 บน SWE Verified, 73.1 บน SWE Multilingual, 59.4 บน SWE Pro V1, 95.3 บน SWE Pro V2 และ 79.2 บน SWE Pro V2 Hard, 55.4 บน DeepSWE v1.1, 85.3 บน Terminal Bench 2.1, 19.1 บน Terminal Bench 4.0 และ 18.5 บน Terminal Bench 4.1, 55.6 บน NL2Repo, 74.5 บน CyberGym, 70.5 บน BrowseComp, 72.9 บน Tau3, 93.8 บน AIME26, 84.2 บน LiveCodeBench v6, 84.8 บน GPQA-Diamond และ 15.4 บน HLE แบบไม่ใช้เครื่องมือ ตารางนี้เปรียบเทียบ Cascade-3 กับ Qwen3.6 35B-A3B, Qwen3.8 27B, Muse Glimmer-30B, Inkling2 Mini 26B-A5B (loop) และ Qwen4 35B-A3B เครื่องหมายขีดในตารางหมายถึงคะแนนไม่พร้อมหรือถูกตัดออกจากรายงานทางการของโมเดลนั้น

สำหรับ agentic coding Cascade-3 รองรับ mini-swe-agent, Claude Code, OpenCode และ OpenHands การประเมินตามการ์ดใช้ mini-swe-agent 2.1.0 ที่ temperature 1.0 และ top_p 0.95 สำหรับงาน SWE และใช้ mini-swe-agent 2.4.6 กับ Claude Code 2.1.332 สำหรับงาน terminal

## การรันโมเดล

โมเดลมาพร้อม chat template แบบ ChatML และสองโหมด: โหมด thinking เป็นค่าเริ่มต้นของ template และโหมด instruct ซึ่งเปิดเทิร์นของผู้ช่วยด้วยบล็อก reasoning ว่าง reasoning กับคำตอบสุดท้ายคั่นด้วยแท็กปิด think และบทสนทนาหลายเทิร์นเก็บ reasoning ก่อนหน้าไว้โดยค่าเริ่มต้น NVIDIA แนะนำให้ serve โมเดลด้วย vLLM 0.25.1 ขึ้นไปหลัง endpoint ที่เข้ากันได้กับ OpenAI บน GPU เดียว พร้อมปลั๊กอิน reasoning parser ชื่อ nano_v3 และระบุฮาร์ดแวร์ทดสอบตั้งแต่ H100 หรือ H200 จำนวน 1-8 ใบ ไปจนถึงระบบ GB200 หน้า Hugging Face นับดาวน์โหลด 1,392 ครั้งในเดือนก่อนที่ดึงหน้ามาตรวจสำหรับบทความนี้ พร้อม fine-tune 12 ตัวและ quantization 9 ตัวใน model tree

## ข้อควรระวัง

ตัวเลข benchmark ทั้งหมดและคำอ้าง best-in-class เป็นของ NVIDIA เองจากโมเดลการ์ดและบล็อก และยังไม่ได้รับการตรวจยืนยันอิสระสำหรับบทความนี้ ชุดเปรียบเทียบและค่าที่รายงานสำหรับโมเดลของ vendor อื่นเป็นการเลือกและเป็นการอ่านของ NVIDIA บางช่องในตารางเปรียบเทียบขาดข้อมูล OpenMDW License Agreement เวอร์ชัน 1.1 เป็นไลเซนส์เปิดแต่ไม่ใช่ตัวอักษร Apache หรือ MIT ที่คุ้นเคย ตามที่ aifrontierpost ระบุ เรื่องเวลา: บล็อกของ NVIDIA ใช้ marker เป็นวันที่ (2026-12-18T00:00:00-08:00 เที่ยงคืนเวลาแปซิฟิก) ซึ่ง front matter แปลงเป็น 2026-12-18T15:00:00+07:00 ตามกฎโพสต์ต้นทาง การ์ดบน Hugging Face มีอยู่จริงแล้วตอนบัญชี HuggingPapers โพสต์เมื่อ 02:04 UTC ของวันที่ 19 ธันวาคม 2026 (ถอดรหัสจาก post ID; X บล็อกการดึงโดยตรง) ป้ายวันของ MLQ ที่เขียนว่าวันพฤหัสบดีที่ 18 ธันวาคม ผิด เพราะ 18 ธันวาคม 2026 เป็นวันศุกร์ และ ai24updates จดเวลาประกาศไว้ที่ 19 ธันวาคม 07:24 CET (ผ่านดัชนีค้นหายังไม่ได้ดึง)

## แหล่งข้อมูล

- [NVIDIA Research: Nemotron-Labs Cascade-3](https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/): แหล่งหลัก; ดึงมาตรวจ; 18 ธันวาคม 2026; element เวลาของหน้าระบุ 2026-12-18T00:00:00-08:00 ซึ่ง front matter ใช้

- [Hugging Face: nvidia/Nemotron-Labs-Cascade-3-30B-A3B model card](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B): แหล่งหลัก; ดึงมาตรวจฉบับเต็ม; ตารางสถาปัตยกรรม ตาราง benchmark การตั้งค่าการประเมิน quick start ไลเซนส์ และ model tree

- [MLQ: Nvidia releases open Nemotron Cascade-3, a 3B-active coding agent model](https://mlq.ai/news/nvidia-releases-open-nemotron-cascade-3-a-3b-active-coding-agent-model): ผ่านดัชนีค้นหายังไม่ได้ดึง; ป้ายวันพฤหัสบดีของบทความนี้ผิด เพราะ 18 ธันวาคม 2026 เป็นวันศุกร์

- [AI Frontier Post: Nvidia's Cascade-3 is a 30B open coder that activates 3B](https://aifrontierpost.com/articles/nvidia-nemotron-cascade-3-30b-open-agentic-coding-dec18): ผ่านดัชนีค้นหายังไม่ได้ดึง; ระบุว่าไลเซนส์ OpenMDW ไม่ใช่ Apache หรือ MIT

- [vramglass: NVIDIA releases Nemotron-Labs-Cascade-3-30B-A3B on Hugging Face](https://vramglass.com/news/966-nvidia-releases-nemotron-labs-cascade-3-30b-a3b): ผ่านดัชนีค้นหายังไม่ได้ดึง

- [kblip: NVIDIA releases Nemotron-Labs-Cascade-3-30B-A3B](https://kblip.com/releases/nvidia-releases-nemotron-labs-cascade-3-30b-a3b-an-open-30b-1SYoMve): ผ่านดัชนีค้นหายังไม่ได้ดึง

- [HuggingPapers on X](https://x.com/HuggingPapers/status/2134107485401235845): ถอดรหัส post ID ได้ 2026-12-19T02:04:08Z; X บล็อกการดึงโดยตรง

- [ai24updates: NVIDIA Nemotron-Labs Cascade-3 event entry](https://ai24updates.com/events/nvidia-nemotron-labs-cascade-3-30b-a3b-2026-12-18): ผ่านดัชนีค้นหายังไม่ได้ดึง

---

## เกี่ยวกับบทความนี้

บทความนี้เรียบเรียงด้วยความช่วยจาก AI (AI-assisted) โดยสรุปและแปลจากแหล่งข้อมูลต้นทางที่ลิงก์ไว้ข้างต้น ข้อเท็จจริงและตัวเลขทั้งหมดอ้างอิงจากรายงานต้นทางเหล่านั้น

เผยแพร่: 18 ธันวาคม 2026 · อัพเดตล่าสุด: 18 ธันวาคม 2026

**แจ้งแก้ไข:** หากพบข้อผิดพลาดในบทความนี้ กรุณาแจ้งทีมบรรณาธิการของ Meerkat Updates ผ่านช่องทางติดต่อของเว็บไซต์ (อีเมลรับแจ้งแก้ไข: กำลังเตรียมการโดยทีม)
