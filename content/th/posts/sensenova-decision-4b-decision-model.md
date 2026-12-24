---
title: "SenseTime ได้เปิดตัว SenseNova-Decision-4B โมเดลการตัดสินใจแบบ multimodal ขนาด 4 พันล้านพารามิเตอร์ ที่ไม่ต้องเขียนอธิบายเป็นข้อความยาว แต่ตอบกลับด้วย JSON ที่มีโครงสร้าง (ความน่าจะเป็นของแต่ละตัวเลือก bounding box และ timestamp ของเหตุการณ์ใน video) ภายใต้สัญญาอนุญาต Apache 2.0 โดยจะมีไฟล์ GGUF แบบ quantized ตามมาในวันที่ 24 ธันวาคม"
date: 2026-12-23T07:00:00+07:00
lastmod: 2026-12-23T07:00:00+07:00
draft: false
categories: ["AI"]
tags: ["SenseTime", "SenseNova", "decision model", "structured output", "image grounding", "video temporal grounding", "open weights", "Apache 2.0", "Qwen3.5-4B", "Hugging Face", "GGUF", "multimodal", "256K context", "model release", "China AI", "video understanding"]
description: "SenseTime เปิดตัว SenseNova-Decision-4B บน Hugging Face เมื่อวันที่ 23 ธันวาคม 2026 ภายใต้ Apache 2.0 เป็นโมเดล decision แบบมัลติโมดัลขนาด 4 พันล้านพารามิเตอร์ สร้างบน base ของ Qwen3.5-4B ซึ่งรับ input เป็น text, image และ video พร้อมตัวเลือกคำตอบ แล้วส่งคืน JSON ที่มีโครงสร้างแทนข้อความบรรยาย (ความน่าจะเป็นของแต่ละตัวเลือก ความน่าจะเป็นของข้อความแบบ true/false คะแนนที่คาดหวัง bounding box ของวัตถุใน image และ timestamp เริ่มต้น/สิ้นสุดของเหตุการณ์ใน video) โดยมี context window สูงสุดถึง 256,000 tokens ส่วนเวอร์ชัน GGUF ที่ผ่านการ quantize (Q8 ขนาด 4.502 GB และ Q4_K_M ขนาด 2.763 GB ซึ่งใช้ vision projector ร่วมกันขนาด 0.672 GB) ตามมาในวันที่ 24 ธันวาคม และ model card ระบุคะแนน Decision Index ได้ 79.02 บนชุด Vision Public ของโมเดล ซึ่งเป็นอันดับหนึ่งในกลุ่มโมเดลขนาด 4B ตามที่ระบุไว้ใน model card และ 75.80 บน Text Public"
summary: "SenseTime ได้เปิดตัว SenseNova-Decision-4B โมเดลการตัดสินใจแบบมัลติโมดัลน้ำหนักเบาที่รวมการพยากรณ์แบบมีโครงสร้าง (structured prediction) การระบุตำแหน่งในมิติภาพ (spatial grounding) และการระบุตำแหน่งตามเวลา (temporal grounding) ไว้ในโมเดลเดียว บน Hugging Face เมื่อวันที่ 23 ธันวาคม 2026 ภายใต้ไลเซนส์ Apache 2.0 โดย repository นี้สร้างบนโมเดลฐาน Qwen3.5-4B และรองรับทั้งภาษาจีนและภาษาอังกฤษ โมเดลนี้ไม่ได้ใช้สร้างบทสนทนาแบบแชต: เมื่อได้รับบริบท คำถาม และตัวเลือกคำตอบ โดยมีอิมเมจหรือ video หนึ่งตัวเป็นตัวเลือกได้ มันจะส่งคืน JSON ที่มีค่าความน่าจะเป็นของตัวเลือก ความน่าจะเป็นของข้อความจริง/เท็จ คะแนนที่คาดหวัง bounding boxes ของวัตถุในอิมเมจ รวมทั้งเวลาเริ่มต้นและสิ้นสุดของเหตุการณ์ใน video ภายใน context window ที่สูงสุด 256,000 tokens โดย card ได้ระบุกรณีการใช้งานไว้เป็นการจำแนกเจตนา (intent classification) การส่งคำขอไปยังเครื่องมือ การเลือกหลักฐาน และการตรวจสอบเนื้อหา

ไฟล์ที่ผ่านการ quantize ด้วย GGUF มาถึงเมื่อวันที่ 24 ธันวาคม: Q8 ขนาด 4.502 GB และ Q4_K_M ขนาด 2.763 GB ซึ่งต่างใช้ vision projector แบบ F16 ขนาด 0.672 GB ร่วมกัน พร้อมกันกับ weight แบบ BF16 safetensors และโค้ด inference ของ Python อยู่ใน repository หลัก และมี inference runtime บน GitHub

บน benchmark Decision Index ของ SenseTime เอง card รายงานคะแนน 79.02 บน Vision Public ซึ่งเป็นอันดับหนึ่งในกลุ่มโมเดลขนาด 4B ตามที่ card อ้าง และ 75.80 บน Text Public ภาพตัวอย่างใน card ประกอบด้วยฉากโต๊ะทำงานที่โมเดลระบุตำแหน่งวัตถุที่ระบุชื่อไว้หกชิ้นด้วย bounding boxes และเดโม video ยาวที่โมเดลพยากรณ์ช่วงเวลาของเหตุการณ์เทียบกับ annotation จริง (ground-truth)"
images: ["images/sensenova-decision-4b-decision-model-480.webp", "images/sensenova-decision-4b-decision-model-800.webp", "images/sensenova-decision-4b-decision-model-900.webp"]
image_credit:
  description: "News illustration from SenseTime: grounding demo from the SenseNova-Decision-4B model card (multi-object desk scene with bounding boxes, source file assets/showcase/desk.png)."
  credit: "Original image: SenseTime (model card showcase asset); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with SenseTime"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the model card's original showcase image; image content unaltered"
  source: "https://huggingface.co/sensenova/SenseNova-Decision-4B"
---
SenseTime ได้เปิดให้ใช้งาน SenseNova-Decision-4B บน Hugging Face เมื่อวันที่ 23 ธันวาคม 2026 ภายใต้ไลเซนส์ Apache 2.0: โมเดล multimodal ขนาด 4 พันล้านพารามิเตอร์ที่มีหน้าที่ไม่ใช่การพูด แต่คือการตัดสินใจ โดย repository นี้สร้างบนโมเดลฐาน Qwen3.5-4B ตามข้อมูล metadata บน Hugging Face และบรรจุ น้ำหนักโมเดลแบบ BF16 โค้ด inference ภาษา Python และ runtime บน GitHub พร้อมรองรับทั้งภาษาจีนและภาษาอังกฤษ ตามมาด้วยบิลด์ GGUF แบบ quantize เมื่อวันที่ 24 ธันวาคม คือเวอร์ชัน Q8 ขนาด 4.502 GB และ Q4_K_M ขนาด 2.763 GB ซึ่งต่างโหลด vision projector แบบ F16 ขนาด 0.672 GB ที่ใช้ร่วมกัน

## โมเดลที่ตอบกลับเป็น JSON

SenseNova-Decision-4B คือสิ่งที่ model card ของมันเรียกไว้ว่าโมเดลตัดสินใจแบบมัลติโมดัลน้ำหนักเบา ที่รวมการพยากรณ์แบบมีโครงสร้าง การระบุตำแหน่งเชิงพื้นที่ และการระบุตำแหน่งเชิงเวลาไว้ด้วยกัน อินพุตคือบริบท คำถาม และชุดตัวเลือกคำตอบ โดยอาจมี image หรือ video มาให้หนึ่งชิ้นด้วยก็ได้ ส่วนเอาต์พุตเป็น JSON ไม่ใช่ข้อความเรียงความ แล้วแต่ละกรณี โมเดลจะคืนค่าความน่าจะเป็นของแต่ละตัวเลือก ความน่าจะเป็นของข้อความจริง/เท็จ คะแนนที่คาดหวัง bounding box ที่ระบุตำแหน่งวัตถุใน image หรือเวลาเริ่มต้นและสิ้นสุดของเหตุการณ์ใน video โดย context window ยาวได้ถึง 256,000 tokens

การ์ดนี้กำหนดขอบเขตการใช้งานที่ตั้งใจไว้ว่าเป็นงานใน pipeline มากกว่าการสนทนา: จัดประเภทเจตนา, ส่งต่อคำขอไปยังเครื่องมือ, คัดเลือกหลักฐาน, ตรวจสอบเนื้อหา เมื่อได้รับคำอธิบายที่เป็นภาษาธรรมชาติ โมเดลจะระบุตำแหน่งของวัตถุใน image หรือเหตุการณ์ใน video และตาราง task ของ repository ก็แสดงประเภทคำขอและรูปแบบเอาต์พุตของแต่ละกรณีไว้ด้วย ส่วน repository บน Hugging Face ติด tag โมเดลด้วย text-classification pipeline ซึ่งสอดคล้องกับการออกแบบนี้ กล่าวคือ มันคือคอมโพเนนต์สำหรับ pipeline ของ agent และแอปพลิเคชัน ไม่ใช่ผู้ช่วยแชต

## Benchmarks และสิ่งที่การสาธิตแสดงให้ดู

บน Decision Index benchmark ของ SenseTime เอง การ์ดระบุคะแนน 79.02 บนชุด Vision Public ซึ่งการ์ดจัดให้อยู่ในอันดับหนึ่งในกลุ่มโมเดลขนาด 4B และ 75.80 บน Text Public ตัวเลขทั้งสองเป็นการรายงานโดยบริษัทเองบน benchmark ที่บริษัทเป็นผู้กำหนด และไม่ได้มีการประเมินอิสระใด ๆ มาพร้อมกับการเปิดตัวครั้งนี้

ภาพตัวอย่างบนการ์ดแสดงสองครึ่งของงาน grounding ในเดโมบนโต๊ะซึ่งบทความนี้ใช้เป็นภาพหน้าปก เป็นฉากโต๊ะที่จัดขึ้นซึ่งมีกรอบ bounding box สีต่าง ๆ จำนวนหกกรอบ พร้อมป้ายกำกับภาษาจีน ได้แก่ กระบอกน้ำสีน้ำเงินเข้ม แก้วเซรามิกสีขาว ขวดน้ำใสที่ตั้งอยู่ตรง ขวดที่วางนอน กรรไกรสีดำ และแก้วกาแฟน้ำแข็งที่ขอบด้านขวาของโต๊ะ โดยจับคู่คำบ่งชี้ (referring expression) ภาษาจีนระดับละเอียดกับวัตถุที่ถูกต้อง ในเดโมแบบไทม์ไลน์ โมเดลจะดูวิดีโอยาว ๆ แล้วทำนายช่วงเวลาของเหตุการณ์ที่บรรยายไว้ ทั้งในส่วนของช่วงข่าวที่มีผู้ประกาศข่าวและการสาธิตสินค้าที่ถือด้วยมือ ช่วงเวลาที่โมเดลทำนายไว้อยู่ใกล้กับการระบุค่า ground truth ที่แสดงไว้ข้าง ๆ โดยมีคะแนน temporal-alignment เท่ากับ 0.872 และ 0.737 ปรากฏอยู่บนภาพประกอบในการ์ด

## กำลังรันอยู่

repository หลักจัดจำหน่าย weights แบบ BF16 safetensors พร้อมจุดเข้า inference แบบ safetensors ส่วน repository บน GitHub เพิ่ม runtime แบบ GGUF ตัว build ที่ผ่าน quantize มีขนาดเล็กพอสำหรับใช้งานในเครื่อง: 4.502 GB ที่ Q8 และ 2.763 GB ที่ Q4_K_M บวกกับ vision projector ที่ใช้ร่วมกันขนาด 0.672 GB ซึ่ง card ระบุว่าต้องส่งเข้า command line แม้จะเป็นคำขอแบบ text เท่านั้น เวอร์ชันความแม่นยำต่ำกว่าเปิดให้ใช้งานเมื่อวันที่ 24 ธันวาคม ตามรายการ news ของ card ซึ่งเป็นวันถัดจาก weights หลัก

## ข้อควรระวัง

วันที่เปิดใช้งาน (23 ธันวาคม 2026) อ้างจาก news list ของ model card เอง ซึ่งระบุวันที่เปิดใช้งานไว้ที่ 2026-12-23 ขณะที่บันทึกของ repository บน Hugging Face ถูกสร้างขึ้นเมื่อวันที่ 21 ธันวาคม 2026 (12:38 UTC) ก่อนหน้าสองวัน คาดว่าเพื่อเป็นจุดเตรียมการก่อนการเปิดให้สาธารณะ และถูกแก้ไขล่าสุดเมื่อวันที่ 24 ธันวาคม 2026 (03:55 UTC) เมื่อไฟล์ GGUF variants เข้ามา newsroom นี้ไม่สามารถดึงค่า timestamp การประกาศใด ๆ ได้เพียงค่าเดียว ดังนั้นวันที่ใน front matter จึงใช้แบบระบุเฉพาะวันที่สำหรับ 23 ธันวาคม (07:00 เวลากรุงเทพฯ ซึ่งตรงกับเที่ยงคืนของ UTC) คะแนน Decision Index รวมถึงการติดอันดับหนึ่งในการ์ดที่ขนาด 4B เป็นตัวเลขของ SenseTime เองบน benchmark ของตัวเอง และระบุไว้ว่าเป็นข้อมูลจากบริษัท ส่วนคะแนน temporal-alignment (0.872, 0.737) ปรากฏในตัวเลข showcase บน card ความสัมพันธ์กับ base model (Qwen3.5-4B) มาจาก metadata tags บน Hugging Face ของ repository TechNode รายงานการเปิดใช้งานเมื่อวันที่ 24 ธันวาคม (แหล่งข้อมูลทุติยภูมิ) นอกเหนือจาก tag Apache 2.0 บน repository แล้ว ไม่ได้เปิดอ่านไฟล์ license ของโมเดลซ้ำ และขนาดไฟล์ GGUF กับข้อกำหนดเรื่อง shared-projector มาจากตารางบน card ภาพปกของบทความนี้คือ showcase image การ grounding บนโต๊ะของ model card เอง (assets/showcase/desk.png) ซึ่งถูกปรับขนาดและครอปให้เข้ากับเลย์เอาต์ของเว็บไซต์ ตามนโยบายภาพปกแบบ source-images-only ลงวันที่ 2026-12-20

## แหล่งข้อมูล

- [Hugging Face: sensenova/SenseNova-Decision-4B model repository](https://huggingface.co/sensenova/SenseNova-Decision-4B): การปล่อย weight จากแหล่งข้อมูลหลัก ซึ่งตรวจสอบครบถ้วนแล้วในรอบนี้ (ภาพรวม model card, ตารางงาน, ตารางดาวน์โหลด GGUF พร้อมขนาดไฟล์, รายการข่าวพร้อมวันที่ 23 และ 24 ธันวาคม, ทรัพยากร showcase)

- [GitHub: OpenSenseNova/SenseNova-Decision](https://github.com/OpenSenseNova/SenseNova-Decision): repository ของบริษัท ซึ่งลิงก์มาจาก model card สำหรับจุดเข้าใช้งาน inference, runtime และการประเมินผล Decision Index

- [TechNode: "SenseTime open-sources 4B AI model for real-time decision-making"](https://technode.com/2026/12/24/sensetime-open-sources-4b-ai-model-for-real-time-decision-making/): รายงานข่าวจากสื่อเมื่อวันที่ 24 ธันวาคมเกี่ยวกับการเปิดตัว (แหล่งข้อมูลรอง)

---

## เกี่ยวกับบทความนี้

บทความนี้เรียบเรียงด้วยความช่วยจาก AI (AI-assisted) โดยสรุปและแปลจากแหล่งข้อมูลต้นทางที่ลิงก์ไว้ข้างต้น ข้อเท็จจริงและตัวเลขทั้งหมดอ้างอิงจากรายงานต้นทางเหล่านั้น

เผยแพร่: 23 ธันวาคม 2026 · อัพเดตล่าสุด: 23 ธันวาคม 2026

**แจ้งแก้ไข:** หากพบข้อผิดพลาดในบทความนี้ กรุณาแจ้งทีมบรรณาธิการของ Meerkat Updates ผ่านช่องทางติดต่อของเว็บไซต์ (อีเมลรับแจ้งแก้ไข: กำลังเตรียมการโดยทีม)
