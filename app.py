import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. Tiêu đề Web App
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# 2. Đọc dữ liệu
df = pd.read_csv("diem_sinh_vien.csv")

# 3. Hiển thị bảng điểm
st.subheader("Bảng điểm sinh viên")
st.dataframe(df, use_container_width=True)

# 4. Thống kê kết quả
st.subheader("Thống kê kết quả")

st.metric("Điểm trung bình lớp",
          round(df["Tong_ket"].mean(), 2))

st.metric("Số sinh viên đạt",
          int((df["Tong_ket"] >= 5).sum()))

cao = df[df["Tong_ket"] == df["Tong_ket"].max()]
thap = df[df["Tong_ket"] == df["Tong_ket"].min()]

st.write("Sinh viên có điểm cao nhất:",
         ", ".join(cao["Ho_ten"]),
         "-", cao["Tong_ket"].iloc[0])

st.write("Sinh viên có điểm thấp nhất:",
         ", ".join(thap["Ho_ten"]),
         "-", thap["Tong_ket"].iloc[0])

# 5. Danh sách chọn sinh viên
st.subheader("Tra cứu điểm sinh viên")

chon = st.selectbox("Chọn sinh viên", df["Ho_ten"])

# 6. Hiển thị điểm của sinh viên được chọn
sv = df[df["Ho_ten"] == chon].iloc[0]

st.write("Chuyên cần:", sv["Chuyen_can"])
st.write("Giữa kỳ:", sv["Giua_ky"])
st.write("Cuối kỳ:", sv["Cuoi_ky"])
st.write("Tổng kết:", sv["Tong_ket"])
st.write("Xếp loại:", sv["Xep_loai"])

# 7. Vẽ biểu đồ
st.subheader("Biểu đồ điểm tổng kết")

fig, ax = plt.subplots(figsize=(10, 6))
ax.barh(df["Ho_ten"], df["Tong_ket"])
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ tên sinh viên")
ax.set_xlim(0, 10)
fig.tight_layout()
st.pyplot(fig)

# 8. Thông tin người thực hiện
st.caption("Họ tên: Đào Ngọc Minh Hương | MSSV: 082308003120")
