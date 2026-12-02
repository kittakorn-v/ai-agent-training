# AI Agent Training — แบบฝึกหัด

Repo แบบฝึกหัดสำหรับหลักสูตร AI Agent for R&D ของแล็ป ใช้ฝึก workflow 4 ขั้น **explore → plan → implement → verify** กับ coding agent (ครั้งที่ 2 เป็นต้นไป)

แต่ละข้อเป็นงาน algorithm เล็กๆ ที่ **มี bug** หรือ **ยังเขียนไม่เสร็จ** และมี test ที่ยัง fail อยู่ หน้าที่ของคุณคือใช้ agent แก้ให้เสร็จ โดยคุณเป็นคนกำหนดเป้าหมาย ตรวจแผน และตรวจผล

## เริ่มต้น

ต้องใช้ Python 3.10 ขึ้นไป

```bash
git clone https://github.com/wpawgasa/ai-agent-training.git
cd ai-agent-training
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest exercises/ex01_search_range   # รันเฉพาะข้อที่ทำ
```

ถ้ารัน `pytest` ทั้ง repo จะเห็น test fail หลายข้อ เป็นเรื่องปกติ เพราะทุกข้อยังไม่เสร็จ

## แบบฝึกหัด

| ข้อ | หัวข้อ | ประเภท | ระดับ |
| --- | --- | --- | --- |
| [ex01](exercises/ex01_search_range) | หาตำแหน่งแรกและสุดท้ายใน list ที่เรียงแล้ว | bug | ง่าย |
| [ex02](exercises/ex02_lru_cache) | LRU cache | ยังไม่เสร็จ + bug | กลาง |
| [ex03](exercises/ex03_network_path) | เส้นทาง latency ต่ำสุดในเครือข่ายแล็ป | bug | กลาง |
| [ex04](exercises/ex04_gpu_booking) | ระบบจอง GPU: ช่วงว่างและการจองชนกัน | ยังไม่เสร็จ + bug | กลาง–ยาก |
| [ex05](exercises/ex05_metrics) | Precision, recall, F1 และ confusion matrix | bug + ยังไม่เสร็จ | กลาง |

เริ่มจาก ex01 เพื่อซ้อม workflow แล้วเลือกข้ออื่นตามความสนใจ แต่ละข้อมี README บอกโจทย์ ข้อจำกัด และเกณฑ์ “เสร็จ”

## กติกา

1. **ทำบน branch ของตัวเองเสมอ** ตั้งชื่อ `task/<ชื่อ>-<ข้อ>` เช่น `git switch -c task/somchai-ex02`
2. **ห้ามแก้หรือลบ test ที่มีอยู่แล้ว** เพิ่ม test ได้ แต่ห้ามเปลี่ยน test เดิมให้ผ่าน ถ้า agent พยายามแก้ test แทนแก้โค้ด ให้หยุดและชี้กลับ (นี่คือหนึ่งในความผิดพลาดที่พบบ่อยที่สุดของ agent)
3. **ทำตาม 4 ขั้น**: ให้ agent อ่านและอธิบายก่อน ขอแผนและตรวจแผน ลงมือทีละขั้นพร้อม commit และตรวจผลด้วยการรัน test เอง
4. **ห้าม push ไป main**
5. ทุกข้อต้อง **เพิ่ม test ใหม่อย่างน้อย 1 กรณี** ที่ยังไม่มีใน repo เพื่อฝึกขั้น verify

Prompt แม่แบบสำหรับแต่ละขั้นอยู่ใน handout ครั้งที่ 2

> หมายเหตุ: repo นี้ยังไม่มี `AGENTS.md` โดยตั้งใจ จะได้เขียนเองในครั้งที่ 3 (context engineering)
