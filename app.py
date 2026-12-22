import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

data = {
    "HỌ TÊN": ["An", "Quỳnh", "Trang", "Tiên", "Diệu", "Ngọc", "Hiên", "Đức", "Phúc", "Dung"],
    "CHUYÊN CẦN": [5.5, 8.5, 7.0, 9.5, 7.5, 6.5, 9.0, 7.0, 8.0, 9.5],
    "GIỮA KỲ": [4.0, 8.0, 6.5, 9.0, 7.0, 5.5, 8.5, 7.0, 7.5, 9.2],
    "CUỐI KỲ": [4.5, 8.4, 6.3, 9.2, 7.2, 6.0, 8.6, 6.8, 7.4, 9.4],
}
df = pd.DataFrame(data)
df["TỔNG KẾT"] = (0.2 * df["CHUYÊN CẦN"] + 0.3 * df["GIỮA KỲ"] + 0.5 * df["CUỐI KỲ"]).round(2)

def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif 7.0 <= diem < 8.5:
        return "Khá"
    elif 5.0 <= diem < 7.0:
        return "Trung bình"
    return "Yếu"

df["XẾP LOẠI"] = df["TỔNG KẾT"].apply(xep_loai)

st.subheader("Bảng điểm sinh viên")
st.dataframe(df, use_container_width=True, hide_index=True)

diem_tb = df["TỔNG KẾT"].mean()
max_diem = df["TỔNG KẾT"].max()
min_diem = df["TỔNG KẾT"].min()
sv_cao = ", ".join(df[df["TỔNG KẾT"] == max_diem]["HỌ TÊN"].tolist())
sv_thap = ", ".join(df[df["TỔNG KẾT"] == min_diem]["HỌ TÊN"].tolist())
so_dat = int((df["TỔNG KẾT"] >= 5.0).sum())

st.subheader("Thống kê lớp")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Điểm TB lớp", f"{diem_tb:.2f}")
c2.metric("Cao nhất", f"{sv_cao} ({max_diem})")
c3.metric("Thấp nhất", f"{sv_thap} ({min_diem})")
c4.metric("Số SV đạt (≥ 5)", f"{so_dat}/{len(df)}")

st.subheader("Tra cứu sinh viên")
sv_chon = st.selectbox("Chọn một sinh viên", df["HỌ TÊN"].tolist())
row = df[df["HỌ TÊN"] == sv_chon].iloc[0]
col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("Chuyên cần", row["CHUYÊN CẦN"])
col2.metric("Giữa kỳ", row["GIỮA KỲ"])
col3.metric("Cuối kỳ", row["CUỐI KỲ"])
col4.metric("Tổng kết", row["TỔNG KẾT"])
col5.metric("Xếp loại", row["XẾP LOẠI"])

st.subheader("Biểu đồ điểm tổng kết")
_, col_chart, _ = st.columns([1, 4, 1])  # thu hẹp khung ngang và căn giữa
with col_chart:
    fig, ax = plt.subplots(figsize=(6.5, 2.8))
    bars = ax.bar(df["HỌ TÊN"], df["TỔNG KẾT"], color="#5b9cf6")
    ax.set_title("Biểu đồ điểm tổng kết của 10 sinh viên", fontsize=11)
    ax.set_xlabel("Họ tên", fontsize=9)
    ax.set_ylabel("Điểm tổng kết", fontsize=9)
    ax.set_ylim(0, 11.2)  # chừa chỗ cho số trên đỉnh cột Tiên & Dung
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    for bar in bars:
        h = bar.get_height()
        ax.text(bar.get_x() + bar.get_width() / 2, h + 0.15, f"{h:.2f}", ha="center", fontsize=8)
    plt.xticks(rotation=20, ha="centre", fontsize=8)
    fig.tight_layout()
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)

st.markdown("---")
st.caption("Người tạo ứng dụng: Huỳnh Thị Như Quỳnh — MSSV: 051308012829")
