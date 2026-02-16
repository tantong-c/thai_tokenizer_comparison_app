import streamlit as st
import time
from pythainlp.tokenize import word_tokenize

# ตั้งค่าหน้าเว็บ
st.set_page_config(
    page_title="Thai Tokenizer Comparison",
    page_icon="✂️",
    layout="wide"
)

st.title("✂️ PyThaiNLP Tokenizer Comparison")
st.markdown("เปรียบเทียบการตัดคำภาษาไทยด้วย Engine รูปแบบต่าง ๆ")

# --- ส่วนรับข้อมูล (Sidebar) ---
st.sidebar.header("การตั้งค่า")

# เลือกตัวคั่นคำเพื่อแสดงผล
separator = st.sidebar.radio(
    "เลือกตัวคั่นคำ (Separator):",
    ("Pipe (|)", "Space ( )", "Comma (,)", "Hyphen (-)"),
    index=0
)

sep_char = "|"
if separator == "Space ( )":
    sep_char = " "
elif separator == "Comma (,)":
    sep_char = ","
elif separator == "Hyphen (-)":
    sep_char = "-"

# รายชื่อ Engine ที่ต้องการทดสอบ
# หมายเหตุ: 'deepcut' และ 'attacut' ต้อง pip install เพิ่มเติม
# เราจะใส่ try/except ไว้ในลูปการทำงานเพื่อป้องกัน Error หากไม่ได้ลงไว้
engines_to_test = [
    "newmm",       # (Default) Dictionary-based + Maximum Matching
    "longest",     # Longest Matching
    "multi_cut",   # Multi-cut (graph based)
    # "attacut"      # Deep Learning (ต้อง install attacut)
]

# --- ส่วนเนื้อหาหลัก ---

# Text Input
default_text = "ฝนตกปรอยกรกนกคนตลกชวนดวงกมลคนผอมรอชมภมรดมดอมดอกขจรสองคน"
user_text = st.text_area(
    "ป้อนข้อความภาษาไทยที่ต้องการทดสอบ:", value=default_text, height=150)

if st.button("เริ่มการตัดคำ (Tokenize)", type="primary"):
    if user_text.strip():
        st.divider()
        st.subheader("ผลลัพธ์การตัดคำ")

        # สร้าง Columns สำหรับแสดงผล
        cols = st.columns(len(engines_to_test))

        results = []

        for i, engine in enumerate(engines_to_test):
            try:
                # จับเวลาการประมวลผล
                start_time = time.time()
                words = word_tokenize(user_text, engine=engine)
                end_time = time.time()
                duration = end_time - start_time

                # นับจำนวนคำ
                word_count = len(words)

                # จัดรูปแบบข้อความ
                processed_text = sep_char.join(words)

                results.append({
                    "engine": engine,
                    "count": word_count,
                    "time": duration,
                    "text": processed_text,
                    "status": "success"
                })

            except Exception as e:
                # กรณี Engine นั้นไม่ได้ติดตั้ง หรือ Error
                results.append({
                    "engine": engine,
                    "status": "error",
                    "msg": str(e)
                })

        # แสดงผลลัพธ์
        for res in results:
            with st.container():
                if res["status"] == "success":
                    st.markdown(f"### Engine: `{res['engine']}`")

                    # ข้อมูลสถิติ (จำนวนคำ และ เวลาที่ใช้)
                    col1, col2 = st.columns(2)
                    col1.caption(f"📍 จำนวนคำ: **{res['count']}** คำ")
                    col2.caption(
                        f"⏱️ เวลาประมวลผล: **{res['time']:.4f}** วินาที")

                    # กล่องแสดงผลลัพธ์
                    st.code(res['text'], language=None)

                    # คำอธิบายเพิ่มเติมของแต่ละ Engine แบบย่อ
                    if res['engine'] == 'newmm':
                        st.caption(
                            "ℹ️ *Dictionary-based (เร็ว, มาตรฐาน) ใช้พจนานุกรมร่วมกับอัลกอริทึม Maximum Matching เป็นค่ามาตรฐานของ PyThaiNLP ทำงานเร็วและค่อนข้างแม่นยำสำหรับคำทั่วไป*")
                    elif res['engine'] == 'longest':
                        st.caption(
                            "ℹ️ *พยายามหาคำที่ยาวที่สุดในพจนานุกรมมาจับคู่ มักจะรวมคำประสมเป็นคำเดียว*")
                    elif res['engine'] == 'multi_cut':
                        st.caption(
                            "ℹ️ *หาความเป็นไปได้ในการตัดคำหลายๆ แบบ แล้วเลือกแบบที่กำกวมน้อยที่สุด*")

                else:
                    st.error(
                        f"Engine `{res['engine']}` ใช้งานไม่ได้: {res['msg']} (อาจต้องติดตั้งเพิ่ม)")

                st.divider()

    else:
        st.warning("กรุณาป้อนข้อความก่อนกดปุ่ม")

# --- Footer ---
st.sidebar.markdown("---")
st.sidebar.info(
    "⚙️ เครื่องมือสำหรับทดสอบการตัดคำด้วย engine ต่าง ๆ ของ PyThaiNLP ⚙️")
