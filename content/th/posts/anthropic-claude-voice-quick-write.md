---
title: "Anthropic เพิ่ม Quick Write พูดเป็นข้อความแทนพิมพ์, แปลภาษาสด และสั่งงานด้วยเสียงให้ Claude"
date: 2026-12-18T12:00:00+07:00
lastmod: 2026-12-18T12:00:00+07:00
images: ["images/anthropic-claude-voice-quick-write-480.webp", "images/anthropic-claude-voice-quick-write-800.webp", "images/anthropic-claude-voice-quick-write-900.webp"]
image_credit:
  description: "ภาพประกอบข่าวจาก claude.com: ภาพต้นฉบับจากหน้าบทความของแหล่งข่าว"
  credit: "ภาพต้นฉบับ: claude.com (ภาพประกอบในหน้าบทความต้นฉบับ); ดัดแปลงโดย meerkatupdates เพียงย่อขนาดและครอปตามเลย์เอาต์; license: ไม่ระบุโดยแหล่งภาพ ภาพลิขสิทธิ์เป็นของ claude.com"
  terms: "ใช้ประกอบข่าวโดยระบุเครดิต ไม่สื่อถึงการรับรองหรือความสัมพันธ์กับใคร ชื่อบริษัท โลโก้ และชื่อผลิตภัณฑ์เป็นเครื่องหมายการค้าของเจ้าของที่ระบุ"
  made: "ย่อขนาดและครอปจากภาพประกอบต้นฉบับของ claude.com ไม่เปลี่ยนเนื้อหาภาพ"
  source: "https://claude.com/resources/articles/talk-instead-of-type"
categories: ["AI"]
tags: ["Anthropic", "Claude", "Quick Write", "voice mode", "dictation", "live translation", "OpenAI Skydive", "Gemini Live Duplex 1"]
description: "Anthropic ประกาศเมื่อ 17 ธันวาคม 2026 ถึงอัปเดตด้านเสียงครั้งใหญ่ของ Claude: Quick Write เวอร์ชันเบตาที่ให้พูดเป็นข้อความแทนการพิมพ์ในแอปหรือเว็บไซต์แทบทุกตัวบนเครื่อง Mac, Windows หรือ Linux, Live Translation ที่แปลบทสนทนาออกเสียงระหว่างสองคนซึ่งใช้โทรศัพท์เครื่องเดียวกัน, การสั่งงานผ่านโหมดเสียง และการรองรับภาษาที่เพิ่มขึ้น โดยภาษาพูดเป็นข้อความเพิ่มจาก 23 เป็น 60 ภาษา และโหมดเสียงเพิ่มจาก 15 เป็น 50 ภาษา"
summary: "Quick Write ฟังเฉพาะตอนกดคีย์ลัดค้างไว้ ไม่ถ่ายภาพหน้าจอ และไม่เก็บไฟล์เสียง; ข้อความที่พูดและขัดเกลาแล้วถูกบันทึกเป็นข้อความ แต่ไม่ถูกนำมาเทรนโมเดล เว้นแต่จะถูกทำเครื่องหมายเพื่อตรวจด้านความปลอดภัย การอัปเดตนี้มาไม่กี่วันหลังที่ OpenAI เปิดตัว Skydive และ Google เปิดตัว Gemini Live Duplex 1 ซึ่งทำให้การแข่งขันด้านปฏิสัมพันธ์ด้วยเสียงอัดแน่นอยู่ในเดือนเดียว"
---

Anthropic ได้ทำให้ผู้ช่วย AI ชื่อ Claude ของบริษัทเน้นการใช้เสียงมากขึ้นอย่างมีนัยสำคัญ ในโพสต์ผลิตภัณฑ์เมื่อ 17 ธันวาคม 2026 บริษัทประกาศฟีเจอร์ Quick Write ซึ่งเป็นเบตาในแอป Claude บนเดสก์ท็อป ให้ผู้ใช้พูดแทนการพิมพ์ในแอปหรือเว็บไซต์แทบทุกตัวบนคอมพิวเตอร์, Live Translation ฟีเจอร์เบตาที่แปลบทสนทนาออกเสียงระหว่างสองคนที่พูดคนละภาษาและใช้โทรศัพท์เครื่องเดียวกัน, การรับงานใหม่ในโหมดเสียง และการรองรับภาษาที่เพิ่มขึ้นมาก โดยภาษาพูดเป็นข้อความรองรับแล้ว 60 ภาษา เพิ่มจาก 23 และโหมดเสียง 50 ภาษา เพิ่มจาก 15

## พูดแทนพิมพ์ ในแอปแทบทุกตัว

เมื่อเปิดใช้งาน Quick Write ในแอป Claude บนเดสก์ท็อปสำหรับ Mac, Windows หรือ Linux ผู้ใช้จะคลิกจุดที่ต้องการเขียน เช่น อีเมลหรือข้อความถึงเพื่อนร่วมงาน แล้วกดคีย์ลัดค้างไว้แล้วเริ่มพูด ข้อความจะปรากฏขึ้นทันทีที่นั้น โดยไม่ต้องคัดลอกมาจาก Claude ฟีเจอร์นี้ยังขัดเกลาสิ่งที่พูดด้วย ดังนั้นประโยค "Let's meet at 3, actually, make it 4" จะถูกเขียนเป็น "Let's meet at 4" คีย์ลัดที่สองใช้ขอความช่วยเหลือด้านถ้อยคำ เช่น พูดว่า "Tell him Thursday's fine, but could we do 2?" แล้ว Claude จะร่างคำตอบให้ผู้ใช้ตรวจสอบและส่งเอง ผู้ใช้ยังเลือกข้อความแล้วสั่งให้ Claude แก้ไขได้ เช่น ทำให้ย่อหน้าสั้นลงหรือเป็นมิตรขึ้น Claude ไม่กดส่งแทนผู้ใช้เด็ดขาด

Anthropic อธิบายข้อจำกัดด้านความเป็นส่วนตัวหลายข้อ Quick Write ฟังเฉพาะตอนกดคีย์ลัดค้างไว้ และไม่ถ่ายภาพหน้าจอ หาก Claude ต้องอ่านข้อความในหน้าต่างที่ผู้ใช้ยังไม่ได้เลือก ระบบจะขออนุญาตก่อน เว้นแต่ผู้ใช้เลือกอนุญาตไว้ก่อนสำหรับแอปหรือเว็บไซต์นั้น ไฟล์เสียงจะไม่ถูกเก็บ แต่คำขอและข้อความที่ขัดเกลาแล้วจะถูกบันทึกเป็นข้อความ และสิ่งที่ผู้ใช้พูดหรือสั่งจะไม่ถูกนำมาเทรนโมเดล เว้นแต่จะถูกทำเครื่องหมายเพื่อตรวจด้านความปลอดภัย ฟีเจอร์นี้ไม่ทำงานในเทอร์มินัลหรือช่องรหัสผ่าน และบนเครื่องที่ทีม IT จัดการ จะยังปิดอยู่จนกว่าผู้ดูแลระบบจะเปิดใช้งาน Quick Write มีให้ทดลองในเบตาบนแพ็กเกจ Free, Pro, Max และ Ultra และยังไม่รองรับแพ็กเกจ Team หรือ Enterprise

## แปลภาษาสดบนโทรศัพท์เครื่องเดียวใช้ร่วมกัน

ด้วย Live Translation คนสองคนที่พูดคนละภาษาสามารถใช้โทรศัพท์เครื่องเดียวกันร่วมกันได้ โดย Claude จะแปลออกเสียงให้ทั้งสองฝ่าย ฟีเจอร์นี้อยู่ในเบตาบนแอป iPhone และ Android สำหรับสมาชิกแพ็กเกจ Pro, Max และ Ultra รองรับทุกภาษาของโหมดเสียงทั้ง 50 ภาษา Anthropic แนะนำให้ผู้ใช้แจ้งให้อีกฝ่ายทราบว่า Claude กำลังแปล และตรวจสอบสิ่งสำคัญซ้ำอีกครั้ง เพราะโมเดลอาจทำผิดพลาดได้ Claude ยังใช้บน Apple Watch ได้ และในรถด้วย CarPlay

## โหมดเสียงเริ่มรับงานจริง

โหมดเสียงซึ่งเดิมส่วนใหญ่ใช้สนทนาเท่านั้น ตอนนี้สามารถรับงานได้ ผู้ใช้สั่งให้ Claude ทำสไลด์นำเสนอ เขียนเอกสาร หรืออัปเดตตารางคำนวณได้ระหว่างที่ยังพูดอยู่ ตัวอย่างเช่น พูดว่า "I'm meeting a customer tomorrow. Find my notes from our last few calls and make me some slides" ความสามารถนี้อยู่บนแพ็กเกจ Pro, Max, Ultra และ Team การอัปเดตครั้งนี้จะเข้าไปอยู่กับการสนทนาด้วยเสียงใน Claude Code ที่ Anthropic เปิดตัวในเบตาบนเว็บและเดสก์ท็อปเมื่อช่วงต้นสัปดาห์นี้

## การแข่งขันด้านเสียงที่อัดแน่น

เวลาที่น่าสนใจมาก: การอัปเดตนี้มาไม่กี่วันหลังที่ OpenAI เปิดตัว Skydive เมื่อ 14 ธันวาคม 2026 ซึ่งเป็นเครื่องมือที่ควบคุม Mac ด้วยเสียงและหน้าจอ สำหรับผู้ใช้ ChatGPT และหลัง Google เปิดตัว Gemini Live Duplex 1 โมเดลเสียงแบบ full-duplex เมื่อ 16 ธันวาคม 2026 ซึ่ง Meerkat Updates รายงานไปแล้ว การเปิดตัวทั้งสามครั้งย่อสิ่งที่เคยเป็นการแข่งขันด้านปฏิสัมพันธ์ด้วยเสียงที่ค่อยเป็นค่อยไปให้อัดแน่นอยู่ในเดือนเดียว

## ข้อควรระวัง

Quick Write และ Live Translation ยังเป็นเวอร์ชันเบตา และจำนวนภาษากับการเปิดใช้งานฟีเจอร์เป็นคำกล่าวอ้างของบริษัทเอง Anthropic เตือนไว้เองว่าการแปลสดอาจทำผิดพลาด และผู้ใช้ควรตรวจสอบสิ่งสำคัญซ้ำอีกครั้ง

## แหล่งข้อมูล

- [Claude by Anthropic: Talk instead of type with Claude in more apps and languages (17 ธันวาคม 2026)](https://claude.com/resources/articles/talk-instead-of-type): แหล่งข้อมูลหลัก; ดึงข้อมูลเต็มแล้ว ครอบคลุมส่วน Quick Write, Live Translation, การขยายภาษา และงานในโหมดเสียง รวมทั้งรายละเอียดความเป็นส่วนตัว
- [Claude changelog: Dictate with quick write (17 ธันวาคม 2026)](https://claude.com/changelog/dictate-with-quick-write): ขั้นตอนการตั้งค่า (ใน Settings, ปุ่ม Right Command บน macOS, Right Ctrl บน Windows และ Linux), หมายเหตุเรื่อง device policy ของผู้ดูแล และสวิตช์ clean-up dictation; ตรวจผ่านดัชนีการค้นหาแล้ว
- [TechCrunch: Claude will now let you trigger tasks and write emails by voice (17 ธันวาคม 2026)](https://techcrunch.com/2026/12/17/claude-will-now-let-you-trigger-tasks-and-write-emails-by-voice/): รายงานทุติยภูมิ; ตรวจผ่านดัชนีการค้นหาแล้ว
- [CNBC: Anthropic adds Claude quick write and voice mode updates (17 ธันวาคม 2026)](https://www.cnbc.com/2026/12/17/anthropic-claude-quick-write-voice-mode.html): ยืนยันตัวเลขโหมดเสียง 50 ภาษา เพิ่มจาก 15; ตรวจผ่านดัชนีการค้นหาแล้ว
- [The Verge: You can use Claude to dictate text in other apps and websites now (17 ธันวาคม 2026)](https://www.theverge.com/ai-artificial-intelligence/1058421/anthropic-claude-quick-write-dictation) และ [Engadget: Anthropic Adds Live Translation And More Voice Controls To Its AI Chatbot (17 ธันวาคม 2026)](https://www.engadget.com/2349667/anthropic-adds-live-translation-and-more-voice-controls-to-its-ai-chatbot/): รายงานทุติยภูมิเพิ่มเติม; ตรวจผ่านดัชนีการค้นหาแล้ว
- [Reuters ผ่าน Investing.com: Anthropic rolls out dictation tool for desktop, expands language support (17 ธันวาคม 2026)](https://www.investing.com/news/stock-market-news/anthropic-rolls-out-dictation-tool-for-desktop-expands-language-support-5093260): ตัวเลขภาษา 60 จาก 23 และ 50 จาก 15; ตรวจผ่านดัชนีการค้นหาแล้ว
- [MacRumors: Anthropic's Claude Gains Quick Write Dictation and Live Translation (17 ธันวาคม 2026)](https://www.macrumors.com/2026/12/17/anthropic-claude-quick-write/), [India Today (18 ธันวาคม 2026)](https://www.indiatoday.in/technology/news/story/after-openai-anthropic-brings-voice-features-to-claude-lets-you-talk-to-ai-and-use-apps-3063787-2026-12-18) และ [The Neuron digest (18 ธันวาคม 2026)](https://www.theneuron.ai/digest/everything-that-happened-in-ai-today-december-18-2026/): รายงานเพิ่มเติมและบริบทการแข่งขันด้านเสียง; ตรวจผ่านดัชนีการค้นหาแล้ว

---

## เกี่ยวกับบทความนี้

บทความนี้เรียบเรียงด้วยความช่วยจาก AI (AI-assisted) โดยสรุปและแปลจากแหล่งข้อมูลต้นทางที่ลิงก์ไว้ข้างต้น ข้อเท็จจริงและตัวเลขทั้งหมดอ้างอิงจากรายงานต้นทางเหล่านั้น

เผยแพร่: 18 ธันวาคม 2026 · อัพเดตล่าสุด: 18 ธันวาคม 2026

**แจ้งแก้ไข:** หากพบข้อผิดพลาดในบทความนี้ กรุณาแจ้งทีมบรรณาธิการของ Meerkat Updates ผ่านช่องทางติดต่อของเว็บไซต์ (อีเมลรับแจ้งแก้ไข: กำลังเตรียมการโดยทีม)
