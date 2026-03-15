import streamlit as st

# Cấu hình trang (đặt ở đầu file)
st.set_page_config(page_title="A gift for you", page_icon="🤍")

# ==========================================
# 1. BẢNG ĐIỀU KHIỂN GIAO DIỆN (CSS)
# ==========================================
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Dancing+Script:wght@700&family=Quicksand:wght@400;600&display=swap');
    
    /* Canh giữa nút bấm */
    .stButton {
        display: flex;
        justify-content: center;
        margin-top: 50px;
    }

    .title-text {
        font-family: 'Dancing Script', cursive !important;
        font-size: 45px !important;
        color: #ff4d6d !important;
        display: flex !important;
        justify-content: center !important;
        align-items: center !important;
        white-space: nowrap !important;
        gap: 10px;
        text-shadow: 2px 2px 4px rgba(255, 255, 255, 0.9);
    }

    .subheader-text {
        font-family: 'Quicksand', sans-serif !important;
        font-size: 22px !important;
        font-weight: 600 !important;
        color: #d63384 !important;
        text-align: center !important;
        margin-top: 20px !important;
        margin-bottom: 10px !important;
        text-shadow: 1px 1px 3px rgba(255, 255, 255, 0.9);
    }

    .body-text {
        font-family: 'Quicksand', sans-serif !important;
        font-size: 18px !important;
        color: #333333 !important;
        text-align: center !important;
        line-height: 1.6 !important;
        background-color: rgba(255, 255, 255, 0.6); 
        padding: 15px;
        border-radius: 15px;
    }
    </style>
    """, 
    unsafe_allow_html=True
)

# ==========================================
# 2. LOGIC ĐÓNG/MỞ THIỆP
# ==========================================

# Khởi tạo trạng thái thiệp (mặc định là chưa mở)
if 'opened' not in st.session_state:
    st.session_state.opened = False

# Nếu thiệp chưa mở, chỉ hiện một cái nút (hoặc hình bao thư)
if not st.session_state.opened:
    st.markdown("<h2 style='text-align: center;'>I have a gift for you...</h2>", unsafe_allow_html=True)
    # Bạn có thể thay đổi icon emoji ở đây cho sinh động
    if st.button("Click to open 💌"):
        st.session_state.opened = True
        st.rerun()

# Nếu thiệp đã mở, hiện nội dung của bạn
else:
    st.markdown('<div class="title-text">🤍 Happy White Valentine\'s Day! 🤍</div>', unsafe_allow_html=True)

    st.image("https://i.pinimg.com/736x/be/a6/49/bea6497972f69581ec5714e035be18aa.jpg", use_container_width=True)

    st.markdown('<div class="subheader-text">To my wonderful friend,</div>', unsafe_allow_html=True)
    st.markdown('<div class="body-text">Thank you for being an amazing friend! I hope your day is filled with sweet things!!</div>', unsafe_allow_html=True)

    # Hiệu ứng bóng bay chỉ hiện khi vừa mở thiệp
    st.balloons()
