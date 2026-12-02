# ex05 · Precision, recall, F1 และ confusion matrix

**ประเภท:** bug + ยังไม่เสร็จ · **ระดับ:** กลาง · **ไฟล์:** `metrics.py`

## โจทย์

ฟังก์ชันวัดผล classification ที่ทีมใช้บ่อย เขียนด้วย Python ล้วน

- `confusion_matrix` สร้าง confusion matrix (มี bug)
- `per_class_scores` คำนวณ precision, recall, F1 ของแต่ละ label (มี bug หลายจุด)
- `precision_recall_f1` คำนวณค่าเฉลี่ยแบบ macro และ micro (micro ยังไม่ได้เขียน)
- การตรวจ input ที่ผิด เช่น ความยาวไม่เท่ากัน (ยังไม่ได้เขียน)

## ข้อจำกัด

- ห้ามใช้ numpy, pandas หรือ scikit-learn ในโค้ด (จะใช้ scikit-learn ตรวจคำตอบบนเครื่องตัวเองได้ แต่ห้ามใส่ใน repo)
- นิยามทุกอย่างให้ยึดตาม docstring

## เสร็จเมื่อ

- [ ] `pytest exercises/ex05_metrics` ผ่านทั้งหมด
- [ ] ไม่มี `TODO` เหลือในไฟล์
- [ ] เพิ่ม test ใหม่อย่างน้อย 1 กรณี เช่น label ที่เป็นตัวเลขปนกับกรณีที่ทุกคำทำนายถูก

## สิ่งที่ฝึกในข้อนี้

Agent มักจะ “รู้” สูตร precision และ recall อยู่แล้ว ลองสังเกตว่ามันเชื่อ docstring หรือเชื่อสิ่งที่ตัวเองจำมา และในขั้น verify ลองถามให้มันคำนวณตัวอย่างหนึ่งด้วยมือ แล้วตรวจกับผลที่ได้จริง
