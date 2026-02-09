import streamlit as st
import pandas as pd
import os
import plotly.express as px
from datetime import datetime
from fpdf import FPDF

# --- 1. CONFIG & UI STYLING ---
st.set_page_config(page_title="Smart Pet Care V2", page_icon="🐾", layout="wide")

# ไอคอนและป้ายสำหรับสัตว์ 10 ชนิด
PET_TYPES = {
    "สุนัข": "🐶", "แมว": "🐱", "ปลา": "🐠", "นก": "🦜", "กระต่าย": "🐰",
    "แฮมสเตอร์": "🐹", "เต่า": "🐢", "เม่นแคระ": "🦔", "ชูการ์ไกลเดอร์": "🐿️", "สัตว์เลื้อยคลาน": "🦎"
}

# CSS สำหรับตกแต่ง (แก้ปัญหา Dark Mode โดยคุมโทนสีสว่างสดใส)
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Chakra+Petch:wght@300;500;700&display=swap');
    
    /* บังคับสีพื้นหลังและตัวอักษรเพื่อรองรับ Dark Mode */
    .stApp { background-color: #FFF9F2; }
    html, body, [class*="st-"] {
        font-family: 'Chakra Petch', sans-serif;
        color: #4A4A4A !important;
    }
    
    .main-title { color: #FF6B6B; text-align: center; font-size: 2.5rem; font-weight: bold; padding: 20px; }
    
    .stButton>button {
        background-color: #FF8E8E; color: white; border-radius: 15px; border: none; padding: 10px 25px;
    }
    
    .pet-card {
        background-color: white; padding: 20px; border-radius: 20px;
        border-bottom: 5px solid #FFD93D; box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        margin-bottom: 20px;
    }
    
    .badge { padding: 5px 15px; border-radius: 50px; font-weight: bold; color: white; }
    .bg-normal { background-color: #4CAF50; }
    .bg-fat { background-color: #FF9800; }
    
    .credit-box {
        background-color: #E3F2FD; padding: 20px; border-radius: 15px;
        border-left: 10px solid #2196F3; text-align: center;
    }
    </style>
    """, unsafe_allow_html=True)

# --- 2. DATABASE MANAGEMENT ---
DB_FILE = "smart_pet_db.csv"

def load_data():
    if os.path.exists(DB_FILE):
        return pd.read_csv(DB_FILE)
    return pd.DataFrame(columns=["ID", "ชื่อ", "ประเภท", "น้ำหนัก", "อายุ", "วัคซีน", "นัดหมาย", "วันที่บันทึก"])

def save_data(df):
    df.to_csv(DB_FILE, index=False)

def export_to_pdf(pet_name, history):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(200, 10, txt=f"Pet Health Report: {pet_name}", ln=True, align='C')
    pdf.set_font("Arial", '', 12)
    for i, row in history.iterrows():
        pdf.cell(200, 10, txt=f"Date: {row['วันที่บันทึก']} | Weight: {row['น้ำหนัก']}kg | Vaccine: {row['วัคซีน']}", ln=True)
    return pdf.output(dest='S').encode('latin-1')

df = load_data()

# --- 3. SIDEBAR NAVIGATION ---
with st.sidebar:
    st.markdown("<h2 style='text-align: center;'>🐾 Pet Navigator</h2>", unsafe_allow_html=True)
    menu = st.radio("เลือกเมนู", ["🏠 หน้าแรก & เครดิต", "➕ ลงทะเบียนสัตว์เลี้ยง", "📊 จัดการ & ดูประวัติ", "🚑 คลังความรู้ฉุกเฉิน", "⭐ ประเมินความพึงพอใจ"])
    st.image("https://cdn-icons-png.flaticon.com/512/3047/3047928.png", width=100)

# --- 4. MAIN FEATURES ---

if menu == "🏠 หน้าแรก & เครดิต":
    st.markdown("<h1 class='main-title'>Smart Pet Care & Health Tracker</h1>", unsafe_allow_html=True)
    st.image("https://images.unsplash.com/photo-1544568100-847a948585b9?ixlib=rb-1.2.1&auto=format&fit=crop&w=1200&q=80")
    
    st.markdown(f"""
    <div class='credit-box'>
        <h3>🚀 พัฒนาโดย :</h3>
        <p><b>นาย ภูมินทร์ ศรีสุขใส</b></p>
        <p><b>นาย อธิศพัฒน์ จริยสุธรรมกุล</b></p>
        <p>ชั้นมัธยมศึกษาปีที่ 4/7</p>
    </div>
    """, unsafe_allow_html=True)

elif menu == "➕ ลงทะเบียนสัตว์เลี้ยง":
    st.header("📝 ลงทะเบียนสมาชิกใหม่")
    with st.form("add_form", clear_on_submit=True):
        col1, col2 = st.columns(2)
        name = col1.text_input("ชื่อสัตว์เลี้ยง")
        p_type = col2.selectbox("ประเภทสัตว์", list(PET_TYPES.keys()))
        weight = col1.number_input("น้ำหนัก (kg)", min_value=0.01)
        age = col2.number_input("อายุ (ปี)", min_value=0)
        vac = st.text_input("วัคซีนที่เคยได้รับ")
        appt = st.date_input("วันหมอนัดครั้งถัดไป")
        
        if st.form_submit_button("บันทึกข้อมูล 🐾"):
            new_id = datetime.now().strftime("%Y%m%d%H%M%S")
            new_data = pd.DataFrame([[new_id, name, p_type, weight, age, vac, str(appt), str(datetime.now().date())]], columns=df.columns)
            df = pd.concat([df, new_data], ignore_index=True)
            save_data(df)
            st.balloons()
            st.success(f"บันทึกข้อมูลของ {name} สำเร็จ!")

elif menu == "📊 จัดการ & ดูประวัติ":
    if not df.empty:
        pet_name = st.selectbox("เลือกสัตว์เลี้ยง", df["ชื่อ"].unique())
        history = df[df["ชื่อ"] == pet_name].copy()
        latest = history.iloc[-1]
        
        # UI Card แสดงข้อมูลเบื้องต้น
        st.markdown(f"""
        <div class='pet-card'>
            <h2>{PET_TYPES[latest['ประเภท']]} {pet_name} ({latest['ประเภท']})</h2>
            <p>💉 วัคซีนล่าสุด: {latest['วัคซีน']} | 📅 หมอนัด: {latest['นัดหมาย']}</p>
        </div>
        """, unsafe_allow_html=True)

        # 1. ระบบแจ้งเตือนสุขภาพ (Health Status Badge)
        first_weight = history.iloc[0]["น้ำหนัก"]
        current_weight = latest["น้ำหนัก"]
        diff_pct = ((current_weight - first_weight) / first_weight) * 100
        
        if diff_pct > 15:
            st.markdown(f"<span class='badge bg-fat'>⚠️ สถานะ: น้ำหนักเกินเกณฑ์ (เริ่มอ้วน {diff_pct:.1f}%)</span>", unsafe_allow_html=True)
        else:
            st.markdown("<span class='badge bg-normal'>✅ สถานะ: น้ำหนักอยู่ในเกณฑ์ปกติ</span>", unsafe_allow_html=True)

        # 2. กราฟน้ำหนักรายตัว
        fig = px.line(history, x="วันที่บันทึก", y="น้ำหนัก", title=f"แนวโน้มน้ำหนักของ {pet_name}", markers=True)
        fig.update_traces(line_color='#FF8E8E')
        st.plotly_chart(fig, use_container_width=True)

        # 3. อัปเดต / ลบ
        with st.expander("🔄 อัปเดตข้อมูล หรือ ลบประวัติ"):
            u_weight = st.number_input("น้ำหนักใหม่ (kg)", value=float(latest["น้ำหนัก"]))
            u_age = st.number_input("อายุใหม่", value=int(latest["อายุ"]))
            u_vac = st.text_input("อัปเดตวัคซีน", value=latest["วัคซีน"])
            u_appt = st.date_input("วันนัดใหม่", value=datetime.strptime(latest["นัดหมาย"], '%Y-%m-%d'))
            
            if st.button("บันทึกการอัปเดต"):
                new_row = pd.DataFrame([[latest["ID"], pet_name, latest["ประเภท"], u_weight, u_age, u_vac, str(u_appt), str(datetime.now().date())]], columns=df.columns)
                df = pd.concat([df, new_row], ignore_index=True)
                save_data(df)
                st.success("อัปเดตเรียบร้อย!")
                st.rerun()
            
            if st.button("🗑️ ลบข้อมูลทั้งหมดของตัวนี้"):
                df = df[df["ชื่อ"] != pet_name]
                save_data(df)
                st.error("ลบข้อมูลสำเร็จ")
                st.rerun()

        # 4. ส่งออก PDF
        pdf_data = export_to_pdf(pet_name, history)
        st.download_button(label="📥 ดาวน์โหลดรายงาน PDF", data=pdf_data, file_name=f"{pet_name}_report.pdf", mime="application/pdf")

    else:
        st.info("ยังไม่มีข้อมูลสัตว์เลี้ยงในระบบ")

elif menu == "🚑 คลังความรู้ฉุกเฉิน":
    st.header("🚑 คู่มือช่วยเหลือฉุกเฉิน")
    st.markdown("""
    - **📞 เบอร์ฉุกเฉิน:** รพ.สัตว์เกษตร 02-797-1900 | รพ.สัตว์จุฬา 02-218-9750
    - **🐍 ถูกงูกัด:** ให้สัตว์อยู่นิ่งที่สุด อย่าดูดพิษ รีบไปหาหมอ
    - **🧪 กินสารพิษ:** ถ่ายรูปฉลากสารพิษ อย่าทำให้อาเจียนเองหากเป็นสารกัดกร่อน
    """)
    st.image("https://cdn-icons-png.flaticon.com/512/3022/3022416.png", width=100)

elif menu == "⭐ ประเมินความพึงพอใจ":
    st.header("📋 แบบประเมินประสิทธิภาพ")
    questions = [
        "1. โปรแกรมมีการจัดรูปแบบเหมาะสม สวยงาม และน่าใช้งาน",
        "2. การทำงานของโปรแกรมมีความถูกต้องและใช้งานได้จริง",
        "3. ระบบจัดการไฟล์สามารถค้นหาหรือแก้ไขข้อมูลได้สะดวก",
        "4. การแสดงผลด้วยรูปภาพหรือกราฟช่วยให้เข้าใจข้อมูลได้ง่ายขึ้น",
        "5. โปรแกรมสามารถบันทึกและจัดการข้อมูลสัตว์เลี้ยงได้อย่างถูกต้อง"
    ]
    with st.form("survey"):
        for q in questions:
            st.select_slider(q, options=["ควรปรับปรุง", "พอใช้", "ดี", "ดีมาก", "ดีเยี่ยม"], value="ดีเยี่ยม")
        if st.form_submit_button("ส่งแบบประเมิน"):
            st.balloons()
            st.success("ขอบคุณที่ร่วมประเมินโปรแกรมของเรา!")
