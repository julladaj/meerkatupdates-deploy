---
title: "Meta ปล่อย Muse Glimmer 1.5 โมเดลเปิดน้ำหนัก 30B ที่ Meta อ้างว่าทำงานด้าน agentic และการเขียนโค้ดได้บน GPU ผู้ใช้ทั่วไปเพียงตัวเดียว"
date: 2026-12-18T21:00:00+07:00
lastmod: 2026-12-18T21:00:00+07:00
categories: ["AI"]
tags: ["Meta", "Muse Glimmer 1.5", "open weights", "local AI", "muse-inference", "Apache 2.0", "agentic models", "quantization"]
description: "Meta เปิดให้ใช้งาน Muse Glimmer 1.5 เมื่อวันที่ 18 ธันวาคม 2026 โมเดลภาษา multimodal แบบ dense ขนาด 30 พันล้านพารามิเตอร์ภายใต้สัญญาอนุญาต Apache 2.0 ซึ่งบริษัทอ้างว่าได้สมรรถนะด้าน agentic และการเขียนโค้ดระดับดีที่สุดสำหรับขนาดนี้บน Mac หรือ PC ที่มี GPU ผู้ใช้ทั่วไปเพียงตัวเดียว น้ำหนักโมเดลเปิดให้ดาวน์โหลดบน dev.meta.ai และ Hugging Face ทั้งแบบ full precision และแบบ quantized สองแบบ INT4 กับ NVFP4 พร้อม muse-inference เครื่องมือ inference แบบ open-source ที่ Meta ปล่อยมาพร้อมกันสำหรับรันโมเดลบนเครื่องผู้ใช้เองทั้งบน Apple Silicon, NVIDIA และ AMD"
summary: "Muse Glimmer 1.5 สร้างบนสถาปัตยกรรมแบบเดียวกับ Muse Glimmer 1.0 แต่เทรนใหม่ทั้งหมด Meta ระบุว่าให้สมรรถนะที่เคยเป็นไปได้เฉพาะกับโมเดลหลายร้อยพันล้านพารามิเตอร์ คิดเหตุผลอย่างมีประสิทธิภาพกว่าโดยใช้ tool call น้อยลง และรันเร็วขึ้นบนฮาร์ดแวร์ท้องถิ่น โมเดล card อธิบายว่านี่คือ dense causal transformer ที่มี perception encoder ขนาดราว 1.8 พันล้านพารามิเตอร์ (รวม 29.6 พันล้านพารามิเตอร์) รับ input เป็นรูปภาพและวิดีโอได้โดยกำเนิด รองรับ context มากกว่า 1M token และมีความรู้ถึง 28 กุมภาพันธ์ 2026 ตารางการประเมินของ Meta เองวางโมเดลไว้ข้างหน้าโมเดลที่เปรียบเทียบทุกตัวใน benchmark ด้าน agent และการเขียนโค้ดที่ระบุไว้ ทั้งหมดรวมถึง 1,547 Elo บน AA-Briefcase v1.1 เทียบกับ 480 ของ Muse Glimmer 1.0 และ 74.1 บน DeepSWE v1.1 เทียบกับ 4.4 จุด quantized INT4 และ NVFP4 ลดหน่วยความจำเหลือราว 22 GiB สำหรับน้ำหนักโมเดลบวก KV cache ขนาด 1M token โดย Meta วัดความสูญเสียความแม่นยำเฉลี่ยไว้ที่ 2.0% และ 1.3% ตามลำดับ และ drafter สำหรับ speculative decoding แบบ DFlash-2 มาพร้อมทุกจุดตรวจสอบ muse-inference เปิดเซิร์ฟเวอร์ท้องถิ่นที่เข้ากันได้กับ OpenAI API ซึ่งแอปพลิเคชัน AI และ coding agent ที่ใช้อยู่สามารถชี้เข้าไปได้โดยไม่ต้องมี API key"
images: ["images/meta-muse-glimmer-1-5-local-agentic-model-480.webp", "images/meta-muse-glimmer-1-5-local-agentic-model-800.webp", "images/meta-muse-glimmer-1-5-local-agentic-model-900.webp"]
image_credit:
  description: "ภาพประกอบข่าวที่ meerkatupdates สร้างเอง"
  credit: "ภาพปกสร้างโดย meerkatupdates จากข้อมูลสาธารณะ; Meta, Muse และ Hugging Face เป็นเครื่องหมายการค้าของเจ้าของที่ระบุ; ไม่สื่อถึงการรับรองหรือความสัมพันธ์กับใคร"
  terms: "ใช้ประกอบข่าวโดยระบุเครดิต ไม่สื่อถึงการรับรองหรือความสัมพันธ์กับใคร ชื่อบริษัท โลโก้ และชื่อผลิตภัณฑ์เป็นเครื่องหมายการค้าของเจ้าของที่ระบุ"
  made: "ภาพปกที่สร้างเองโดย meerkatupdates: พื้นหลังมืด accent ตามหมวด หัวข้อภาษาอังกฤษจากรายงาน ยี่ห้อและวันที่เผยแพร่; ไม่ใช้ภาพจากแหล่งใด"
  source: "https://research.meta.ai/blog/muse-glimmer-1-5"
---

Meta เปิดให้ใช้งาน Muse Glimmer 1.5 เมื่อวันที่ 18 ธันวาคม 2026 โมเดลภาษา multimodal แบบ dense ขนาด 30 พันล้านพารามิเตอร์ ซึ่งบริษัทอ้างว่าได้สมรรถนะด้าน agentic และการเขียนโค้ดระดับดีที่สุดสำหรับขนาดนี้บน Mac หรือ PC ที่มี GPU ผู้ใช้ทั่วไปเพียงตัวเดียว น้ำหนักโมเดลเปิดภายใต้สัญญาอนุญาต Apache 2.0 บน dev.meta.ai และ Hugging Face ทั้งแบบ full precision และแบบ quantized สองแบบ พร้อม muse-inference เครื่องมือ inference แบบ open-source ที่ Meta ปล่อยมาสำหรับรันโมเดลบนเครื่องผู้ใช้เอง

## Muse Glimmer 1.5 คืออะไร

Muse Glimmer 1.5 ใช้สถาปัตยกรรมแบบเดียวกับ Muse Glimmer 1.0 แต่เทรนใหม่ทั้งหมด และ Meta ระบุว่าให้ "สมรรถนะที่เคยเป็นไปได้เฉพาะกับโมเดลหลายร้อยพันล้านพารามิเตอร์" บริษัทอธิบายว่ามันคือโมเดลที่ติดตั้งในท้องถิ่นได้ดีที่สุดขนาดนี้: คิดเหตุผลอย่างมีประสิทธิภาพกว่าโดยใช้ tool call น้อยลง รันเร็วขึ้นบนฮาร์ดแวร์ท้องถิ่น และใช้งานได้ทั้งมีหรือไม่มีอินเทอร์เน็ตเพราะรันบนอุปกรณ์ของผู้ใช้เอง

โมเดล card ซึ่ง Meta Superintelligence Labs เผยแพร่บน Hugging Face อธิบายว่านี่คือ dense causal transformer ที่มี perception encoder เฉพาะทาง: รวม 29.6 พันล้านพารามิเตอร์ รวมถึง vision encoder แบบ ViT-G/14 ขนาดราว 1.8 พันล้านพารามิเตอร์, 52 ชั้น, รูปแบบ attention สลับ local และ global พร้อม sliding window ขนาด 2048 token และ context มากกว่า 1M token รับ input เป็นข้อความ รูปภาพและวิดีโอ และผลลัพธ์เป็นข้อความ ความรู้ถึงวันที่ 28 กุมภาพันธ์ 2026 ระดับความพยายามคิดเหตุผล (reasoning effort) ปรับได้จาก low ถึง xhigh และโมเดลรองรับ scaffold และ harness เดิมจาก Muse Glimmer 1.0

## ตัวเลข benchmark ในมุมมองของ Meta เอง

ตารางการประเมินของ Meta ซึ่งรันที่ระดับ reasoning effort xhigh วาง Muse Glimmer 1.5 ไว้ข้างหน้าทุกโมเดลที่เปรียบเทียบในทั้งแปดการประเมินด้าน agent และการเขียนโค้ดที่ระบุไว้:

| การประเมิน | Muse Glimmer 1.5 (xhigh) | Muse Glimmer 1.0 (high) | Qwen 3.8-27B (xhigh) | Qwen4-35B-A3B (xhigh) |
|---|---|---|---|---|
| AA-Briefcase v1.1 Elo | 1,547 | 480 | 1,391 | 1,485 |
| GDP.pdf-AA | 26.8 | 10.0 | 16.4 | 15.6 |
| AutomationBench-AA | 65.0 | 6.8 | 48.2 | 57.9 |
| Agents' Last Exam (ALE v1.1) | 39.7 | 13.2 | 24.8 | 28.9 |
| DeepSWE v1.1 | 74.1 | 4.4 | 49.1 | 63.0 |
| FrontierCode-AA 2.0 | 26.2 | 1.3 | 14.9 | 16.1 |
| Terminal-Bench-Science 0.1-AA | 18.1 | 0.0 | 0.5 | 5.2 |
| Terminal-Bench 4.1-AA | 34.9 | 0.5 | 5.6 | 21.2 |

ตารางยังมี Inkling 2 Mini (xhigh) ซึ่งได้ 1,263 บน AA-Briefcase และ 48.2 บน DeepSWE v1.1 สื่อภายนอกตีความผลลัพธ์โดยเทียบกับโมเดลขนาดเล็กของ Anthropic: The New Stack เรียกว่า "โมเดลเขียนโค้ดระดับ Haiku" ที่รันในเครื่องได้ และสรุปข่าว AI;DR รายงานว่า Meta อ้างว่ามันเทียบชั้นกับ Haiku 5.5 การเปรียบเทียบเหล่านั้นมาจากสื่อ ไม่ใช่จากโพสต์ของ Meta เอง

## สร้างมาเพื่อรันในท้องถิ่น

Meta ปล่อยจุดตรวจสอบ quantized สองแบบที่เทรนผ่าน quantization-aware distillation แบบ INT4 กำหนดเป้าหมายที่ Apple Silicon, GPU NVIDIA ก่อนรุ่น Blackwell, GPU ของ AMD และ Intel รวมถึง CPU และต้องการหน่วยความจำราว 22.1 GiB สำหรับน้ำหนักโมเดลบวก KV cache ขนาด 1M token ส่วนแบบ NVFP4 กำหนดเป้าหมายที่ GPU NVIDIA รุ่น Blackwell ขึ้นไป เช่น RTX 50-series ที่ราว 21.8 GiB Meta วัดการสูญเสียความแม่นยำเฉลี่ยจาก 16 benchmark ไว้ที่ 2.0% สำหรับ INT4 และ 1.3% สำหรับ NVFP4 การ quantize KV cache แบบ 4-bit ทำให้ Meta ระบุว่า RAM 32 GB เพียงพอสำหรับ context ถึงหนึ่งล้าน token และ GPU ขนาด 24 GiB รองรับทั้ง context 512K หรือ 1M โดยย้าย vision encoder ไปรันบน CPU Drafter สำหรับ speculative decoding แบบ DFlash-2 มาพร้อมทุกจุดตรวจสอบเพื่อเร่งการสร้าง

พร้อมกันกับน้ำหนักโมเดล Meta ปล่อย muse-inference บน GitHub ภายใต้ Apache 2.0 เป็น engine inference แบบ open-source ที่สร้างบน PyTorch, ExecuTorch และ Helion มันดาวน์โหลดไฟล์ที่แนะนำสำหรับแพลตฟอร์มของผู้ใช้, เปิดเซิร์ฟเวอร์ HTTP ในเครื่องที่เข้ากันได้กับ OpenAI API (รองรับ reasoning effort, tool call และ input รูปภาพ) และเปิดปิดพร้อม coding agent หรือ chat UI ที่ผู้ใช้เรียกใช้งาน รองรับ Apple Silicon บน macOS 26.2 ขึ้นไป, Linux พร้อม GPU NVIDIA บนไดเวอร์ที่รองรับ CUDA 13.2 และ Linux พร้อม GPU AMD บน runtime ROCm 10.0 ต้องใช้ Python 3.11 ขึ้นไป โมเดลยังรองรับ runtime หลากหลายรวมถึง llama.cpp และ ExecuTorch, serving ขนาดใหญ่ได้ด้วย vLLM และ SGLang และ fine-tune ได้ด้วย TorchTitan

## ความปลอดภัยและความเปิด

Meta ระบุว่า Muse Glimmer 1.5 ผ่าน post-training ที่ระดับความปลอดภัยสูงและได้รับการประเมินตาม Meta Superintelligence Scaling Framework ครอบคลุมความเสี่ยงที่รุนแรงที่สุด และผ่านเกณฑ์ที่ framework กำหนดสำหรับการปล่อย ผลละเอียดอยู่ในโมเดล card โมเดล card ยังใส่ข้อควรระวังมาตรฐานของโมเดลเปิดน้ำหนักไว้ด้วย: เนื่องจากน้ำหนักเปิดให้เข้าถึง Safeguard ที่ฝังในโมเดล รวมถึงพฤติกรรมการปฏิเสธสามารถถูกทำให้อ่อนลงหรือถูกเอาออกได้ผ่าน fine-tuning หรือการดัดแปลงอื่น และผลประเมินของเวอร์ชันที่ปล่อยไม่ควรถูกสันนิษฐานว่าจะใช้กับโมเดลที่ดัดแปลงได้

## ข้อควรระวัง

- ตัวเลข benchmark ทั้งหมดและคำอ้าง "ระดับดีที่สุด" กับ "โมเดลที่ติดตั้งในท้องถิ่นได้ดีที่สุดขนาดนี้" เป็นของ Meta เอง ต่อชุดเปรียบเทียบที่ Meta เลือกเอง ห้องสมุดนี้ยังไม่ได้ตรวจสอบยืนยันอย่างอิสระ
- การเปรียบเทียบ "ระดับ Haiku" และ "เทียบชั้นกับ Haiku 5.5" มาจาก The New Stack และ AI;DR ไม่ใช่จากประกาศของ Meta
- วันที่ใน front-matter ใช้เวลา coverage ที่เร็วที่สุดมี timestamp ที่ตรวจพบ (All About Muse, 18 ธันวาคม 14:00 UTC); โพสต์ blog ของ Meta เองลงวันที่ 18 ธันวาคมไม่ระบุเวลา, The New Stack เผยแพร่ 21:00 UTC และโพสต์ X ของ Meta เวลา 21:16 UTC
- Muse Glimmer 1.5 เป็นผลิตภัณฑ์อื่นจาก Muse Realtime Voice ของ Meta ซึ่งห้องสมุดนี้ครอบคลุมอยู่แล้ว และจาก Muse Glimmer 1.0 เดิม

## แหล่งข้อมูล

- [Meta research blog: Muse Glimmer 1.5: Pushing the Frontier of Local Agentic Models](https://research.meta.ai/blog/muse-glimmer-1-5): ดึงมาตรวจฉบับเต็มผ่านดัชนีค้นหา; 18 ธันวาคม 2026; ต้นทาง (ประกาศของ Meta เอง, benchmark, รายละเอียด quantization, ข้อความเรื่องความปลอดภัย)
- [Hugging Face model card: meta-models/Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B): ดึงมาตรวจฉบับเต็มผ่านดัชนีค้นหา; สถาปัตยกรรม, จำนวนพารามิเตอร์, context, ข้อมูลรู้ถึง, scheme การ quantize และข้อควรระวังเรื่องน้ำหนักเปิด
- [dev.meta.ai: Muse Glimmer 1.5 model page](https://dev.meta.ai/models/muse-glimmer): ดึงมาตรวจฉบับเต็มผ่านดัชนีค้นหา; ความพร้อมใช้งาน และการวางกรอบ agent ที่ทำงานตลอด
- [dev.meta.ai docs: Run Muse Glimmer locally with Muse Inference](https://dev.meta.ai/docs/muse-glimmer/muse-inference): ดึงมาตรวจฉบับเต็มผ่านดัชนีค้นหา; คำสั่ง muse-inference, แพลตฟอร์มที่รองรับ และเซิร์ฟเวอร์ที่เข้ากันได้กับ OpenAI
- [The New Stack: Meta's Muse Glimmer 1.5 lets you run a Haiku-level coding model locally on your Mac](https://thenewstack.io/meta-muse-glimmer-1-5-local/): 18 ธันวาคม 2026 เวลา 21:00 UTC; ผ่านดัชนี; การวางกรอบการรันในเครื่อง
- [superobserver: Meta releases Muse Glimmer 1.5, a 30B Apache 2.0 local agentic model](https://superobserver.ai/story/meta-muse-glimmer-1-5-30b-open-weight-local-agentic-model/): 18 ธันวาคม 2026 เวลา 21:16 UTC; ผ่านดัชนี; โพสต์ X ของ AI at Meta (18 ธันวาคม 16:16 น. ET)
- [All About Muse: Muse Glimmer 1.5: Specs, Benchmarks and How to Run It Locally](https://allaboutmuse.com/news/muse-glimmer-1-5/): 18 ธันวาคม 2026 เวลา 14:00 UTC; ผ่านดัชนี; สรุป muse-inference
- [AI at Meta บน X](https://x.com/AIatMeta): X บล็อกการดึงโดยตรง; โพสต์ประกาศอ้างอิงคำต่อคำผ่าน superobserver และ nitter mirror ที่ตรวจในรันนี้

---

## เกี่ยวกับบทความนี้

บทความนี้เรียบเรียงด้วยความช่วยจาก AI (AI-assisted) โดยสรุปและแปลจากแหล่งข้อมูลต้นทางที่ลิงก์ไว้ข้างต้น ข้อเท็จจริงและตัวเลขทั้งหมดอ้างอิงจากรายงานต้นทางเหล่านั้น

เผยแพร่: 18 ธันวาคม 2026 · อัพเดตล่าสุด: 18 ธันวาคม 2026

**แจ้งแก้ไข:** หากพบข้อผิดพลาดในบทความนี้ กรุณาแจ้งทีมบรรณาธิการของ Meerkat Updates ผ่านช่องทางติดต่อของเว็บไซต์ (อีเมลรับแจ้งแก้ไข: กำลังเตรียมการโดยทีม)
