# ✂️ Thai Tokenizer Comparison (Streamlit App)

เว็บแอปพลิเคชันสำหรับเปรียบเทียบผลลัพธ์การตัดคำภาษาไทย (Thai Word Segmentation) ด้วย Engine รูปแบบต่างๆ ผ่านไลบรารี **PyThaiNLP** พัฒนาด้วย **Streamlit**

## ✨ ฟีเจอร์หลัก
- เปรียบเทียบการตัดคำจาก Engine ยอดนิยม: `newmm`, `longest`, และ `multi_cut`
- แสดงจำนวนคำที่ตัดได้ และเวลาที่ใช้ในการประมวลผล
- เลือกตัวคั่นคำได้ตามต้องการ (เช่น `|`, ช่องว่าง, `,`)
- เปรียบเทียบให้เห็นความแตกต่างแบบ Real-time

## 🛠️ ความต้องการระบบ (Prerequisites)
- Python 3.8 หรือสูงกว่า

## 📦 การติดตั้ง (Installation)

1. **Clone หรือดาวน์โหลดโปรเจกต์นี้**
2. **สร้าง Virtual Environment (แนะนำ)**
   ```bash
   python -m venv venv
   # Windows:
   .\venv\Scripts\activate
   # Mac/Linux:
   source venv/bin/activate