import streamlit as st
import pandas as pd
from datetime import datetime
import os

# Cấu hình giao diện trang
st.set_page_config(page_title="Khảo sát An toàn Giao thông", page_icon="🚲", layout="centered")

# Giao diện chính
st.title("📊 Khảo sát Trải nghiệm An toàn Giao thông")
st.info("Ý kiến của bạn đóng góp vào việc xây dựng hạ tầng giao thông an toàn hơn.")

# Tạo Form nhập liệu
with st.form("traffic_form", clear_on_submit=True):
    st.subheader("Nội dung khảo sát")
    
    # 1. Đánh giá mức độ
    safety_level = st.select_slider(
        "Bạn đánh giá độ an toàn của tuyến đường vừa đi như thế nào?",
        options=["Rất nguy hiểm", "Nguy hiểm", "Bình thường", "An toàn", "Rất an toàn"],
        value="Bình thường"
    )
    
    # 2. Loại phương tiện
    vehicle = st.selectbox(
        "Phương tiện bạn sử dụng:",
        ["Xe máy", "Ô tô", "Xe đạp", "Xe buýt", "Đi bộ", "Khác"]
    )
    
    # 3. Địa điểm
    location = st.text_input("Vị trí cụ thể (Tên đường, Quận/Huyện, Tỉnh/Thành):", placeholder="Ví dụ: Đường Giải Phóng, Hà Nội")
    
    # 4. Các vấn đề tồn tại
    issues = st.multiselect(
        "Các yếu tố gây mất an toàn (có thể chọn nhiều):",
        ["Mặt đường lồi lõm/ổ gà", "Hệ thống chiếu sáng kém", "Biển báo bị che khuất", "Vạch kẻ đường mờ", "Nút giao thông phức tạp", "Ý thức người dân chưa tốt"]
    )
    
    # 5. Góp ý thêm
    comment = st.text_area("Gợi ý giải pháp hoặc mô tả chi tiết:")
    
    # Nút gửi
    submit_button = st.form_submit_button("Gửi phản hồi ngay")

# Xử lý sau khi nhấn nút gửi
if submit_button:
    if not location:
        st.warning("Vui lòng điền thông tin vị trí để chúng tôi ghi nhận.")
    else:
        # Tạo dữ liệu mới
        new_data = {
            "Thời gian": [datetime.now().strftime("%d/%m/%Y %H:%M:%S")],
            "Mức độ an toàn": [safety_level],
            "Phương tiện": [vehicle],
            "Vị trí": [location],
            "Vấn đề": [", ".join(issues)],
            "Ghi chú": [comment]
        }
        df_new = pd.DataFrame(new_data)
        
        # Lưu vào file CSV
        file_name = "du_lieu_giao_thong.csv"
        if not os.path.isfile(file_name):
            df_new.to_csv(file_name, index=False, encoding='utf-8-sig')
        else:
            df_new.to_csv(file_name, mode='a', index=False, header=False, encoding='utf-8-sig')
            
        st.success("Cảm ơn bạn! Thông tin đã được lưu lại thành công.")
        st.balloons()

# Hiển thị bảng dữ liệu (Tùy chọn)
if st.checkbox("Xem danh sách phản hồi đã thu thập"):
    if os.path.exists("du_lieu_giao_thong.csv"):
        df_display = pd.read_csv("du_lieu_giao_thong.csv")
        st.write(df_display)
    else:
        st.info("Hiện chưa có dữ liệu nào.")