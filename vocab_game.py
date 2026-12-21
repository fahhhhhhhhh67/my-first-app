import time
import streamlit as st

st.title("เกมเติมศัพท์จับเวลา")

# รายการคำถามทั้งหมด 10 ข้อ (เพิ่มลดหรือแก้ไขคำถามได้ที่นี่)
QUESTIONS = [
    {"prompt": "An a__le a day keeps the doctor away.", "answer": "apple"},
    {"prompt": "Cats love to eat f_sh.", "answer": "fish"},
    {"prompt": "The s_n rises in the east.", "answer": "sun"},
    {"prompt": "I drink a glass of w_ter every morning.", "answer": "water"},
    {"prompt": "Dogs like to play with a b_ll.", "answer": "ball"},
    {"prompt": "We read a b_ok in the library.", "answer": "book"},
    {"prompt": "A b_rd can fly in the sky.", "answer": "bird"},
    {"prompt": "She eats b_ead for breakfast.", "answer": "bread"},
    {"prompt": "There are seven days in a w_ek.", "answer": "week"},
    {"prompt": "He sleeps on a soft b_d at night.", "answer": "bed"},
]

TIME_LIMIT = 30  # ปรับเวลาเล่นได้ที่นี่ (เช่น 60 หรือ 90 วินาทีสำหรับ 10 ข้อ)

# 1. กำหนดค่าเริ่มต้นใน session_state ถ้ายังไม่มี
for i in range(1, len(QUESTIONS) + 1):
    key = f"ans{i}_val"
    if key not in st.session_state:
        st.session_state[key] = ""

# ฟังก์ชันเคลียร์ค่าเมื่อกดปุ่มเริ่มใหม่
def reset_game():
    for i in range(1, len(QUESTIONS) + 1):
        st.session_state[f"ans{i}_val"] = ""  # เคลียร์ค่าช่องคำตอบทุกข้อ
    st.session_state.start = time.time()      # เริ่มเวลาใหม่
    st.session_state.is_ended = False         # ปิด Dialog

# =====================================
# ฟังก์ชัน MessageBox (Dialog)
# =====================================
@st.dialog("สรุปผลการเล่นเกม")
def show_result_dialog(answers):
    st.balloons()
    score = 0

    for i, (q, raw_ans) in enumerate(zip(QUESTIONS, answers), start=1):
        u_ans = raw_ans.strip().lower()
        if u_ans == q["answer"]:
            st.success(f"ข้อ {i}: ถูกต้อง")
            score += 1
        else:
            st.error(f"X ข้อ {i}: ยังไม่ถูกต้อง (คุณตอบ '{u_ans}')")

    st.info(f"ได้คะแนนรวม: {score} / {len(QUESTIONS)} คะแนน")

    if score == len(QUESTIONS):
        st.success("You win!")
    else:
        st.error("You lose!")

# =====================================
# 1. ปุ่มเริ่มเล่นเกม
# =====================================
st.button("เริ่มเล่นเกม", on_click=reset_game)

# 2. แถบแสดงเวลานับถอยหลัง
if "start" in st.session_state and not st.session_state.get("is_ended", False):
    time_left = int(TIME_LIMIT - (time.time() - st.session_state.start))

    if time_left > 0:
        st.error(f"เหลือเวลา: {time_left} วินาที")
    else:
        st.session_state.is_ended = True
        st.rerun()

st.divider()

# 3. ช่องรับคำตอบ (ใช้ value ผูกกับตัวแปรตรงๆ เพื่อสั่งเคลียร์ได้)
answers = []
for i, q in enumerate(QUESTIONS, start=1):
    key = f"ans{i}_val"
    ans = st.text_input(
        f"ข้อ {i}: {q['prompt']}",
        value=st.session_state[key],
    )
    st.session_state[key] = ans
    answers.append(ans)

# 4. ปุ่มส่งคำตอบ
if "start" in st.session_state and not st.session_state.get("is_ended", False):
    if st.button("ส่งคำตอบ"):
        st.session_state.is_ended = True
        st.rerun()

    time.sleep(1)
    st.rerun()

# 5. แสดง Dialog ผลลัพธ์
if st.session_state.get("is_ended", False):
    show_result_dialog(answers)

st.divider()
st.write("นางสาวดีใจ ยิ้มแย้ม เลขที่ 5 ม.4/5")
