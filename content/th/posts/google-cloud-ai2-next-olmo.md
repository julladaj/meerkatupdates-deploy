---
title: "Google Cloud และ Ai2 เผยร่วมออกแบบและเทรนโมเดล Olmo เวอร์ชันถัดไปที่เปิดอย่างเต็มรูปแบบบน Cloud TPU: โมเดล hybrid mixture-of-experts 72.6 พันพารามิเตอร์ ที่ลด compute ในการเทรน pretraining ลงราว 70% เมื่อเทียบกับ Olmo 3 32B ตอนนี้เปิดให้ทดลองวิจัยก่อนการปล่อยเปิดเต็มรูปแบบต้นปี 2027"
date: 2026-12-19T01:28:00+07:00
lastmod: 2026-12-19T01:28:00+07:00
categories: ["AI"]
tags: ["Google Cloud", "Ai2", "Olmo", "open model", "TPU", "mixture-of-experts", "NeurIPS", "pretraining", "MaxText", "Ironwood"]
description: "Google Cloud และ Allen Institute for AI (Ai2) บอกว่าร่วมออกแบบและเทรนโมเดล Olmo เวอร์ชันถัดไปทั้งหมดบน Cloud TPU: โมเดล hybrid Mixture-of-Experts 72.6 พันพารามิเตอร์ (เปิดใช้งาน 4.1 พันพารามิเตอร์) ที่ตั้งอยู่ในสหรัฐฯ ที่ลด compute ในการเทรน pretraining ลงราว 70% เมื่อเทียบกับ Olmo 3 32B แบบ dense ขณะที่ได้คะแนนสูงกว่า 7.7 คะแนนบน OlmoBaseEval ก่อนการเทรนช่วงกลาง (69.1 เทียบ 61.4) โมเดลเทรนบนชิป Cloud TPU v4 จำนวน 3,072 ตัว ด้วยข้อมูล 14 ล้านล้านโทเคนใน 17.8 วัน โดยรักษา goodput ที่ 96.3% ตอนนี้เปิดให้สมัครเพื่อการทดลองวิจัยแบบไม่มีค่าใช้จ่ายและไม่ใช่เชิงพาณิชย์ และการปล่อยเปิดเต็มรูปแบบของน้ำหนัก ข้อมูลเทรน โค้ด และสูตรการเทรนมีเป้าหมายที่ต้นปี 2027 งานนี้จัดแสดงร่วมกันที่ NeurIPS 2026 และโพสต์เสริมของ Ai2 เผยแพร่เมื่อ 10 ธันวาคม 2026"
summary: "Google Cloud และ Ai2 (Allen Institute for AI) ร่วมออกแบบและเทรนโมเดล Olmo เวอร์ชันถัดไปที่เปิดอย่างเต็มรูปแบบจากศูนย์บน Cloud TPU ในสิ่งที่ Google เรียกจุดเริ่มต้นของการออกแบบร่วมและเทรนโมเดลแบบครบวงจรบน TPU stack แบบเปิดโค้ดของ Google Ai2 ดูแลสถาปัตยกรรม ข้อมูลเทรน Dolma สูตรการเทรน และการประเมิน ส่วน Google Cloud ให้ capacity ชิป TPU v4 และปรับแต่ง JAX, MaxText, Pallas kernel ที่ปรับแต่งเอง, Cloud Pathways และ Google Kubernetes Engine โมเดลเป็น hybrid Mixture-of-Experts ที่สร้างบน LatentMoE, Kimi Delta Attention และ emergent modularity (EMO) ด้วยการปรับสถาปัตยกรรม 4 จุดเพื่อ TPU: routed experts 256 ตัว เปิดใช้ 8 ตัว (แทน 512/16), shared expert ที่กว้างขึ้น 2 เท่า, หัว attention ที่ตรงกับหน่วย matrix 256x256 ของ Ironwood และอัตราส่วน linear ต่อ full attention 7:1 ที่ลดหน่วยความจำ key-value ที่ 32K ลง 34.7% โดยไม่เสียคุณภาพ เมื่อรวมกับ Pallas kernel ที่ปรับแต่งเองและ sharding ที่ปรับแต่ง การเปลี่ยนแปลงเหล่านั้นเพิ่ม Model FLOPs Utilization (MFU) ที่วัดได้ 3.0 เท่า จาก 10.6% เป็น 31.8% บนชิป 3,072 ตัว การเทรน production เสร็จจากข้อมูล 14 ล้านล้านโทเคนใน 17.8 วัน (422 ชั่วโมงที่ใช้งานจริงจนถึง 18 พฤศจิกายน 2026) บวก decay branch 200 พันล้านโทเคน โดยรักษา 96.3% ของชั่วโมงที่ใช้งานไว้กับขั้นตอนการเทรนที่มีประสิทธิผล รวมเกิน 7 วันติดโดยไม่รีสตาร์ต ใน resilient mode เมื่อการเชื่อมต่อ degrade กลางการเทรน MFU มัธยฐานของชิปอยู่ที่ 28.6% และ slice รันต่อที่ 30.7% ถึง 30.8% บนการเชื่อมต่อที่ปกติ ก่อนการเทรนช่วงกลาง โมเดลได้ 69.1 บน OlmoBaseEval ชุด 35 งานของ Ai2 เอง เทียบกับ 61.4 ของ Olmo 3 32B ด้วย compute pretraining ลดลงราว 70% การคง routed experts แค่ 32 จาก 256 ตัว host การ deploy 10.8 พันพารามิเตอร์ ลดน้ำหนัก BF16 จาก 145 GB เป็น 22 GB ขณะที่คง cloze MMLU ที่ 97% การทดสอบ serving เร็วบน Ironwood (Cloud TPU v7x) ทำได้ 26.6 พัน output token ต่อวินาที บนการ deploy 4 ชิป ในการทดสอบ synthetic หลังการเทรนช่วงกลาง ขยาย context 32 เท่า เป็น 256K token เพิ่มความเข้าใจ vision-language และรัน full-parameter supervised fine-tuning ส่วน reinforcement learning กำลังดำเนินอยู่ ทีมสามารถสมัครเพื่อการทดลองวิจัยแบบไม่มีค่าใช้จ่ายและไม่ใช่เชิงพาณิชย์ และการปล่อยเปิดเต็มรูปแบบมีเป้าหมายที่ต้นปี 2027 ตัวเลขทั้งหมดเป็นการวัดของพันธมิตรเองเกี่ยวกับโมเดลและชุดประเมินของ Ai2 และยังไม่มีคนนอกโครงการตรวจสอบผลลัพธ์"
images: ["images/google-cloud-ai2-next-olmo-480.webp", "images/google-cloud-ai2-next-olmo-800.webp", "images/google-cloud-ai2-next-olmo-900.webp"]
image_credit:
  description: "ภาพประกอบข่าวที่ meerkatupdates สร้างเอง"
  credit: "ภาพปกสร้างโดย meerkatupdates จากข้อมูลสาธารณะ; Google, Google Cloud, Ai2 และ Olmo เป็นเครื่องหมายการค้าของเจ้าของที่ระบุ; ไม่สื่อถึงการรับรองหรือความสัมพันธ์กับใคร"
  terms: "ใช้ประกอบข่าวโดยระบุเครดิต ไม่สื่อถึงการรับรองหรือความสัมพันธ์กับใคร ชื่อบริษัท โลโก้ และชื่อผลิตภัณฑ์เป็นเครื่องหมายการค้าของเจ้าของที่ระบุ"
  made: "ภาพปกที่สร้างเองโดย meerkatupdates: พื้นหลังมืด accent ตามหมวด หัวข้อภาษาอังกฤษจากรายงาน ยี่ห้อและวันที่เผยแพร่; ไม่ใช้ภาพจากแหล่งใด"
  source: "https://cloud.google.com/blog/products/ai-machine-learning/co-designing-the-next-olmo-model-on-google-cloud-tpus"
---
Google Cloud และ Allen Institute for AI (Ai2) ที่ตั้งใน Seattle บอกว่าร่วมออกแบบและเทรนโมเดล Olmo เวอร์ชันถัดไปจากศูนย์บน Cloud TPU ในสิ่งที่ Google เรียกจุดเริ่มต้นของการออกแบบร่วมและเทรนโมเดลแบบครบวงจรบน TPU stack แบบเปิดโค้ดของ Google โมเดลเป็น hybrid Mixture-of-Experts ที่ตั้งอยู่ในสหรัฐฯ 72.6 พันพารามิเตอร์ (เปิดใช้งาน 4.1 พันพารามิเตอร์) ที่พันธมิตรบอกว่าลด compute ในการเทรน pretraining ลงราว 70% เมื่อเทียบกับ Olmo 3 32B แบบ dense ขณะที่ได้คะแนนสูงกว่า 7.7 คะแนนบน OlmoBaseEval ก่อนการเทรนช่วงกลาง (69.1 เทียบ 61.4) ตอนนี้โมเดลเปิดให้ทดลองวิจัยแบบไม่มีค่าใช้จ่ายและไม่ใช่เชิงพาณิชย์ และการปล่อยเปิดเต็มรูปแบบของน้ำหนัก ข้อมูลเทรน โค้ด และสูตรการเทรนมีเป้าหมายที่ต้นปี 2027

การแบ่งงานตามโพสต์ทั้งสอง: Ai2 ดูแลสถาปัตยกรรม ข้อมูลเทรน Dolma สูตรการเทรน และการประเมิน ส่วน Google Cloud ให้ capacity ชิป TPU v4 และปรับแต่ง JAX, MaxText, Pallas kernel ที่ปรับแต่งเอง, Cloud Pathways และ Google Kubernetes Engine งานนี้จัดแสดงร่วมกันที่ NeurIPS 2026 และโพสต์เสริมของ Ai2 เผยแพร่การร่วมงานนี้เมื่อ 10 ธันวาคม 2026

## โมเดลและการปรับสถาปัตยกรรม 4 จุด

โมเดลรักษารากฐานหลักไว้: LatentMoE (เปลี่ยน residual stream กว้าง 1,536 เป็น latent space กว้าง 768 เพื่อการ dispatch ที่เล็กลง 2 เท่า), Kimi Delta Attention (KDA, linear-attention รูปแบบหนึ่งที่สร้างบน Olmo Hybrid) และ emergent modularity (EMO ซึ่งทำให้กลุ่ม experts เชี่ยวชาญด้านเฉพาะ เช่น คณิตศาสตร์และโค้ด โดยไม่ต้องติดป้ายกำกับด้วยมือ) การศึกษา ablation นำไปสู่การปรับ 4 จุดสำหรับฮาร์ดแวร์ TPU:

- Routed experts: 256 ตัว เปิดใช้ 8 ตัว (ความกว้าง FFN 3,072) แทน 512 ตัว เปิดใช้ 16 ตัว (ความกว้าง FFN 1,536) - experts กว้างขึ้น 2 เท่า fan-out ลดครึ่ง FLOPs ของ routed เท่าเดิม

- Shared expert: ความกว้าง FFN 3,072 แทน 1,536 - local FFN กว้างขึ้น 2 เท่า มีค่า +8.5 จุดเปอร์เซ็นต์ของ MFU เมื่อจับคู่กับ routed 256/8

- หัว attention: full attention 8Q/4KV ที่มิติ 256 บวก KDA 8 หัว (256k/512v) ตรงกับหน่วย matrix 256x256 ของ Ironwood โดย KV width ของ full attention เท่าเดิม

- อัตราส่วน hybrid attention: KDA ต่อ full = 7:1 (KDA 35 + full 5) แทน 4:1 - ลดหน่วยความจำ key-value และ state ที่ 32K ลง 34.7% ใน BF16 โดยไม่เสียคุณภาพ

เมื่อรวมกับ Pallas kernel ที่ปรับแต่งเอง การปรับ expert และ optimizer sharding และการเพิ่มประสิทธิภาพ XLA การเปลี่ยนแปลงเหล่านั้นเพิ่ม Model FLOPs Utilization (MFU) ที่วัดได้ 3.0 เท่า จาก 10.6% ในการ port ช่วงแรก 64 ชิป เป็น 31.8% บนชิป 3,072 ตัว (เทียบกับ peak 275 BF16 TFLOP/s ของ TPU v4 ที่ context 8K)

## การเทรน 14 ล้านล้านโทเคน

การเทรน production รันบน slice เดียวของ Cloud TPU v4 จำนวน 3,072 ตัว ด้วย Cloud Pathways (ตัวควบคุมเดียวสำหรับ 768 host) เสร็จจากข้อมูล pretraining 14 ล้านล้านโทเคนใน 17.8 วัน - 422 ชั่วโมงที่ใช้งานจริงจนถึง 18 พฤศจิกายน 2026 - บวก decay branch 200 พันล้านโทเคน Cloud Pathways ทำให้ 96.3% ของชั่วโมงที่ใช้งานเป็นขั้นตอนการเทรนที่มีประสิทธิผล (7.0 ชั่วโมงสำหรับ checkpointing และการประเมิน, 8.4 ชั่วโมงสำหรับ restart ที่ไม่ได้วางแผน) รวมเกิน 7 วันติดโดยไม่รีสตาร์ต เมื่อการเชื่อมต่อ optical interconnect degrade กลางการเทรน ระบบเปลี่ยนไปใช้ resilient mode ที่ทำให้การเทรนรันต่อโดยไม่มีช่วงหยุดชะงัก ที่ MFU มัธยฐาน 28.6% และ slice รันต่อที่ 30.7% ถึง 30.8% บนการเชื่อมต่อที่ปกติ

หกวันของการเทรน ทีมเปลี่ยนกลยุทธ์การ routing: expert pool ของแต่ละ token เลือกจากข้อความที่เห็นจนถึงจุดนั้นเท่านั้น (causal expert selection) แก้ความไม่ตรงกันระหว่างการเทรนและการ inference ที่กระทบ token ช่วงแรกในคอลเลกชันเอกสารสั้น

## ผลลัพธ์ การเสิร์ฟแบบโมดูลาร์ และการทดสอบต้น ๆ บน Ironwood

ก่อนการเทรนช่วงกลาง โมเดลได้ 69.1 บน OlmoBaseEval - ชุดของ Ai2 ที่เฉลี่ย 35 งาน ครอบคลุมคณิตศาสตร์ โค้ด STEM non-STEM และภาษาทั่วไปกับ QA (รวม MMLU, ARC, GSM8K, MATH, HumanEval, MBPP, HellaSwag และ SQuAD) เทียบกับ 61.4 ของ Olmo 3 32B ด้วย compute pretraining ลดลงราว 70%

ด้วย EMO routed experts เชี่ยวชาญด้านเฉพาะ ทำให้ทีม serve งานด้านเฉพาะด้วยสัดส่วนเล็กของ expert pool: การคง routed experts แค่ 32 จาก 256 ตัว host การ deploy 10.8 พันพารามิเตอร์ ลดน้ำหนัก BF16 จาก 145 GB เป็น 22 GB (ลด 85%) ขณะที่คง cloze MMLU ที่ 97% การทดสอบ serving เร็วบน Ironwood (Cloud TPU v7x) ด้วย vLLM-TorchTPU ทำได้ 26.6 พัน output token ต่อวินาที บนการ deploy 4 ชิป (น้ำหนัก W8A16 + FP8 KV cache, การทดสอบ synthetic 1K-input/1K-output ที่ concurrency 512), 9,241 token ต่อวินาที บนการ replica ชิปเดี่ยวยืนตัว และ 3.8 ms ส่วนกลางต่อ output token (256 token/วินาที) บน 4 ชิป ที่ concurrency 1

## Post-training และลำดับถัดไป

หลังการเทรนเสร็จ mid-training และ supervised fine-tuning รันบน slice TPU v4 เดียวกันใน MaxText: long-context mid-training ขยาย context 32 เท่า จาก 8K เป็น 256K token โดยใช้ context parallelism; multimodal mid-training เพิ่มความเข้าใจ vision-language ใน 3 ขั้นตอน (8K bridge, 16K text-and-vision ร่วม, 256K long context รวม); และ full-parameter instruction fine-tuning ตามมา ส่วน reinforcement learning กำลังดำเนินอยู่

ก่อนการปล่อยเปิดเต็มรูปแบบต้นปี 2027 ทีมทั้งสองมุ่งที่ safety red-teaming และการเพิ่มประสิทธิภาพ inference บน TPU รวม prefix caching และ session-affinity routing สำหรับ long-context hybrid attention พันธมิตร KRAI เริ่มการเพิ่มประสิทธิภาพ inference และกำลังทำงานบนการ submit MLPerf Endpoints สำหรับโมเดลนี้ การปล่อย Olmo แต่ละครั้งแชร์น้ำหนักเปิด ข้อมูลเทรน โค้ด และสูตร; ทีมวิจัย, มหาวิทยาลัย, labs แห่งชาติ, องค์กร และทีมภาครัฐสามารถสมัครเพื่อการเข้าถึง checkpoint ช่วงแรกแบบไม่มีค่าใช้จ่ายและไม่ใช่เชิงพาณิชย์ผ่านแบบฟอร์ม research preview ของ Ai2

## ข้อควรระวัง

- ตัวเลข benchmark ประสิทธิภาพ และการ serving ทั้งหมดเป็นการวัดของ Google Cloud และ Ai2 เองเกี่ยวกับโมเดลของตัวเองบนชุดประเมินของตัวเอง (OlmoBaseEval เป็นชุด 35 งานของ Ai2) ยังไม่มีคนนอกโครงการตรวจสอบผลลัพธ์ TNW ชี้ว่า การเทียบ 69.1 เทียบ 61.4 เป็นการเทรนก่อนช่วงกลาง และเทียบกับโมเดล dense ที่เก่ากว่า ไม่ใช่ตำแหน่งบน leaderboard

- โมเดลเปิดให้ทดลองวิจัยไม่ใช่การปล่อย: การเข้าถึงไม่มีค่าใช้จ่ายและไม่ใช่เชิงพาณิชย์ผ่านการสมัคร และการปล่อยเปิดเต็มรูปแบบต้นปี 2027 เป็นเป้าหมายไม่ใช่วันที่ที่ยืนยัน reinforcement learning และ multimodal post-training ยังดำเนินอยู่ ผลลัพธ์ความสามารถสุดท้ายจึงยังไม่มี

- ตัวเลข serving Ironwood มาจากการทดสอบ synthetic 1K-in/1K-out ที่ concurrency ที่ระบุ การเพิ่ม MFU 3.0 เท่า วัดเทียบกับการ port ช่วงแรก 10.6% ซึ่งเป็น benchmark ที่ปรับแต่งก่อนการเปิดตัว เทียบกับ peak 275 BF16 TFLOP/s ของ TPU v4 ที่ context 8K

- ความไม่ตรงกันของวันที่: หน้า blog ของ Google Cloud แสดง 19 ธันวาคม 2026 โดยไม่ระบุเวลา ขณะที่ TNW (18 ธันวาคม 18:28 GMT) และ aggregator หลายตัว (GIXtools, Unite.AI, hypeorslop, airadarhaber) รายงานการเผยแพร่เมื่อ 18 ธันวาคม และบรรยายเนื้อหา blog โพสต์เสริมของ Ai2 วันที่ 10 ธันวาคม 2026 วันที่ใน front-matter ใช้ pubDate ของ TNW เป็นเวลารายงานที่เร็วที่สุดมี timestamp ที่ตรวจในรันนี้

- คำอ้าง compute ลดลงราว 70% และ +7.7 คะแนน เป็นกรอบของพันธมิตรเองเกี่ยวกับการวัดก่อนการเทรนช่วงกลางของตัวเอง

## แหล่งข้อมูล

- [Google Cloud blog: Co-designing fully open frontier AI on Cloud TPUs with Ai2 (Allen Institute for AI)](https://cloud.google.com/blog/products/ai-machine-learning/co-designing-the-next-olmo-model-on-google-cloud-tpus): ดึงมาตรวจฉบับเต็ม; หน้าแสดง 19 ธันวาคม 2026; Max Sapo (Sr. Product Manager, TPU Co-Design & Performance) และ Gagik Amirkhanyan (Software Engineer); แหล่งข้อมูลหลัก (ตารางสถาปัตยกรรม การเพิ่ม MFU การแยก goodput ตัวเลขการประเมินและ serving ขั้นตอน post-training การสมัครทดลองวิจัย)

- [Ai2 blog: Training the next Olmo with Google Cloud TPUs](https://allenai.org/blog/google-cloud-neurips): ดึงมาตรวจฉบับเต็ม; 10 ธันวาคม 2026; โพสต์เสริมหลัก (การโชว์ที่ NeurIPS การเปลี่ยนกลยุทธ์ routing การแยก 422 ชั่วโมง ข้อความอ้าง Beltagy และ Sapo เป้าหมายต้นปี 2027)

- [The Next Web: Google trained Ai2's next fully open Olmo model on its TPU chips](https://thenextweb.com/news/ai2-olmo-google-cloud-tpu-next-open-model-preview): ข้อความฉบับเต็มผ่านผลการค้นหา; 18 ธันวาคม 2026 เวลา 18:28 GMT; หมายเหตุว่ายังไม่มีคนนอกโครงการตรวจสอบผลลัพธ์ และมุมการโชว์ชิป TPU

- [GIXtools: How we co-designed and trained the next fully open Olmo on Google Cloud TPUs](https://gixtools.net/2026/12/how-we-co-designed-and-trained-the-next-olmo-on-google-cloud-tpus/): 18 ธันวาคม 2026; ผ่านดัชนี; การตีพิมพ์ซ้ำตารางสถาปัตยกรรมและตัวเลขการรันของ blog

- [Unite.AI: Google Cloud Reports Preliminary Olmo Evaluation Gain Over Olmo 3 32B](https://www.unite.ai/google-cloud-reports-preliminary-olmo-evaluation-gain-over-olmo-3-32b/): 18 ธันวาคม 2026; ผ่านดัชนี; ระบุการเปิดเผย 18 ธันวาคม และโพสต์เสริมของ Ai2 10 ธันวาคม; กรอบ preliminary-results

- [hype or slop: How we co-designed and trained the next fully open Olmo on Google Cloud TPUs](https://hypeorslop.com/story/how-co-designed-trained-1i14): 18 ธันวาคม 2026; ผ่านดัชนี; ระบุว่า Google Cloud เผยแพร่รายละเอียดวันศุกร์

- [AI Radar: Google Cloud publishes TPU training results for the next fully open Olmo](https://airadarhaber.com/en/haber/google-cloud-yeni-olmo-tpu-on-egitim-sonuclari): 18 ธันวาคม 2026 เวลา 21:09; ผ่านดัชนี; ข้อควรระวัง provider-results และตัวเลือก serving 32 จาก 256 experts

- [The World Insiders: Google and Ai2 train next Olmo model on TPU chips](https://tech.theworldinsiders.com/news/google-and-ai2-train-next-olmo-model-on-tpu-chips/n5404): 19 ธันวาคม 2026 เวลา 07:33 SGT; ผ่านดัชนี; สรุปข่าว

- [OnDevice: Next Olmo model trained on Google Cloud TPUs in 17.8 days](https://news.ondevice-tools.com/articles/next-olmo-model-google-cloud-tpu): 10 ธันวาคม 2026 เวลา 17:33 UTC; ผ่านดัชนี; โพสต์เสริมของ Ai2 เมื่อ 10 ธันวาคม

- [Tensor Journal: Hugging Face details next Olmo training on TPUs](https://tensorjournal.com/en/news/hugging-face-next-olmo-google-cloud-tpu-training): 10 ธันวาคม 2026; ผ่านดัชนี; Hugging Face blog mirror ของโพสต์เสริมของ Ai2 (huggingface.co/blog/allenai/google-cloud-neurips)

- [LavX: Ai2 trains next Olmo model on Google Cloud TPUs](https://news.lavx.hu/article/ai2-trains-next-olmo-model-on-tpu-chips): 10 ธันวาคม 2026; ผ่านดัชนี; โพสต์เสริมของ Ai2 เมื่อ 10 ธันวาคม

---

## เกี่ยวกับบทความนี้

บทความนี้เรียบเรียงด้วยความช่วยจาก AI (AI-assisted) โดยสรุปและแปลจากแหล่งข้อมูลต้นทางที่ลิงก์ไว้ข้างต้น ข้อเท็จจริงและตัวเลขทั้งหมดอ้างอิงจากรายงานต้นทางเหล่านั้น

เผยแพร่: 19 ธันวาคม 2026 · อัพเดตล่าสุด: 19 ธันวาคม 2026

**แจ้งแก้ไข:** หากพบข้อผิดพลาดในบทความนี้ กรุณาแจ้งทีมบรรณาธิการของ Meerkat Updates ผ่านช่องทางติดต่อของเว็บไซต์ (อีเมลรับแจ้งแก้ไข: กำลังเตรียมการโดยทีม)
