import streamlit as st

# ==========================================
# 1. BẢNG ĐIỀU KHIỂN GIAO DIỆN (CSS)
# ==========================================
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Dancing+Script:wght@700&family=Quicksand:wght@400;600&display=swap');
    
    /* 🌟 CODE THÊM BACKGROUND 🌟 */
    .stApp {
        /* Thay link ảnh nền của bạn vào trong dấu ngoặc kép bên dưới */
        background-image: url("https://i.pinimg.com/736x/f0/5d/bc/f05dbc17ebfffb48cbc2583dd24495cb.jpg");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        /* Làm mờ ảnh nền một chút để chữ nổi bật hơn (tùy chọn) */
        background-blend-mode: overlay;
        background-color: rgba(255, 255, 255, 0.4); 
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
        /* Đổ bóng trắng để chữ nổi bật trên hình nền */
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
        /* Tạo một lớp nền trắng mờ sau lưng đoạn văn để dễ đọc hơn */
        background-color: rgba(255, 255, 255, 0.6); 
        padding: 15px;
        border-radius: 15px;
    }
    </style>
    """, 
    unsafe_allow_html=True
)

# ==========================================
# 2. PHẦN NỘI DUNG THIỆP
# ==========================================

st.markdown('<div class="title-text">🤍 Happy White Valentine\'s Day! 🤍</div>', unsafe_allow_html=True)

# 🌟 CODE THÊM BỨC ẢNH VÀO GIỮA THIỆP 🌟
# Bạn hãy thay đường link ảnh của bạn vào đây:
st.image("https://i.pinimg.com/736x/be/a6/49/bea6497972f69581ec5714e035be18aa.jpg", use_container_width=True)

st.markdown('<div class="subheader-text">To my wonderful friend,</div>', unsafe_allow_html=True)
st.markdown('<div class="body-text">Thank you for being an amazing friend! I hope your day is filled with sweet things!!</div>', unsafe_allow_html=True)

st.balloons()