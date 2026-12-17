import random
import tkinter as tk
from tkinter import filedialog, messagebox

FONT = "Segoe UI"
MAU_MAC_DINH = "Nguyễn Văn An\nTrần Thị Bình\nLê Hoàng Cường\nPhạm Minh Dung\nVõ Thị Hoa\nĐặng Quốc Khánh"
NEN = "#181332"
THE = "#211C42"
CYAN = "#22D3EE"

def lay_danh_sach_ten():
    danh_sach = []
    for dong in text_nhap.get("1.0", tk.END).split("\n"):
        ten = dong.strip()
        if ten != "" and ten not in danh_sach:
            danh_sach.append(ten)
    return danh_sach

def dat_trang_thai(noi_dung):
    label_trang_thai.config(text=f"Trạng thái: {noi_dung}")

def cap_nhat_tong_so(su_kien=None):
    label_tong_so.config(text=f"👥 Tổng: {len(lay_danh_sach_ten())} người")

def cap_nhat_che_do_chon():
    if che_do_chia.get() == "so_nhom":
        khung_nhom.config(highlightbackground=CYAN, highlightthickness=2)
        khung_nguoi.config(highlightbackground="#383063", highlightthickness=1)
    else:
        khung_nhom.config(highlightbackground="#383063", highlightthickness=1)
        khung_nguoi.config(highlightbackground=CYAN, highlightthickness=2)

def chia_nhom():
    danh_sach = lay_danh_sach_ten()
    if len(danh_sach) == 0:
        messagebox.showwarning("Thiếu dữ liệu", "Vui lòng nhập ít nhất 1 tên!")
        return
    if che_do_chia.get() == "so_nhom":
        o_nhap = spin_nhom
        ten_muc = "Số nhóm"
    else:
        o_nhap = spin_nguoi
        ten_muc = "Số người/nhóm"
    try:
        gia_tri = int(o_nhap.get().strip())
    except ValueError:
        messagebox.showwarning("Sai định dạng", f"{ten_muc} phải là một số nguyên!")
        return
    if gia_tri <= 0 or gia_tri > len(danh_sach):
        messagebox.showwarning("Không hợp lệ", f"{ten_muc} phải từ 1 đến {len(danh_sach)}!")
        return
    so_nhom = gia_tri
    if che_do_chia.get() == "so_nguoi":
        so_nhom = len(danh_sach) // gia_tri
        if len(danh_sach) % gia_tri != 0:
            so_nhom = so_nhom + 1
    random.shuffle(danh_sach)
    cac_nhom = []
    for i in range(so_nhom):
        cac_nhom.append([])
    for i in range(len(danh_sach)):
        cac_nhom[i % so_nhom].append(danh_sach[i])
    text_ket_qua.delete("1.0", tk.END)
    for i in range(len(cac_nhom)):
        text_ket_qua.insert(tk.END, f" 🚩 NHÓM {i + 1} ({len(cac_nhom[i])} người)\n", "tieu_de_nhom")
        for stt in range(len(cac_nhom[i])):
            text_ket_qua.insert(tk.END, f"   ✦ {stt + 1}. {cac_nhom[i][stt]}\n")
        text_ket_qua.insert(tk.END, "\n")
    dat_trang_thai(f"Đã chia {len(danh_sach)} người thành {so_nhom} nhóm.")

def chon_mot_nguoi(buoc=0):
    danh_sach = lay_danh_sach_ten()
    if len(danh_sach) == 0:
        messagebox.showwarning("Thiếu dữ liệu", "Vui lòng nhập ít nhất 1 tên!")
        return
    if buoc < 10:
        label_quay_so.config(text=f"⚡ Đang quay: {random.choice(danh_sach)}", fg="#FACC15", font=(FONT, 11, "bold"))
        dat_trang_thai("Đang quay số...")
        cua_so.after(70, chon_mot_nguoi, buoc + 1)
    else:
        label_quay_so.config(text=f"★ Chúc mừng: {random.choice(danh_sach)} ★", fg=CYAN, font=(FONT, 11, "bold"))
        dat_trang_thai(f"Đã chọn 1 người trong {len(danh_sach)} người.")

def tai_file_txt():
    duong_dan = filedialog.askopenfilename(title="Chọn file danh sách", filetypes=[("Text files", "*.txt")])
    if duong_dan != "":
        try:
            with open(duong_dan, "r", encoding="utf-8") as f:
                text_nhap.delete("1.0", tk.END)
                text_nhap.insert("1.0", f.read())
            cap_nhat_tong_so()
            dat_trang_thai("Đã nạp danh sách từ file.")
        except Exception as loi:
            messagebox.showerror("Lỗi đọc file", f"Không thể đọc file:\n{loi}")

def luu_ket_qua():
    ket_qua = text_ket_qua.get("1.0", tk.END).strip()
    if ket_qua == "":
        messagebox.showwarning("Chưa có kết quả", "Hãy bấm 'Tạo Nhóm Ngẫu Nhiên!' trước khi lưu!")
        return
    duong_dan = filedialog.asksaveasfilename(title="Lưu kết quả", defaultextension=".txt", initialfile="ket_qua_chia_nhom.txt", filetypes=[("Text files", "*.txt")])
    if duong_dan != "":
        try:
            with open(duong_dan, "w", encoding="utf-8") as f:
                f.write(ket_qua)
            messagebox.showinfo("Thành công", "Đã lưu kết quả ra file!")
            dat_trang_thai("Đã lưu kết quả ra file.")
        except Exception as loi:
            messagebox.showerror("Lỗi lưu file", f"Không thể lưu file:\n{loi}")

def xoa_tat_ca():
    text_nhap.delete("1.0", tk.END)
    text_ket_qua.delete("1.0", tk.END)
    label_quay_so.config(text="Chờ lệnh quay số...", fg="#64748B", font=(FONT, 10, "italic"))
    cap_nhat_tong_so()
    dat_trang_thai("Đã xóa dữ liệu.")

def tao_o_text(khung_cha, le_ngang=10, rong=30, cao=8):
    khung = tk.Frame(khung_cha, bg="#110E26", highlightbackground="#322A5B", highlightcolor=CYAN, highlightthickness=1)
    khung.pack(fill="both", expand=True)
    cuon = tk.Scrollbar(khung)
    cuon.pack(side="right", fill="y")
    o_text = tk.Text(khung, font=(FONT, 11), wrap="word", bg="#110E26", fg="#F1F5F9", insertbackground="white", relief="flat", padx=le_ngang, pady=8, width=rong, height=cao, yscrollcommand=cuon.set)
    o_text.pack(side="left", fill="both", expand=True)
    cuon.config(command=o_text.yview)
    return o_text

def tao_nut(khung_cha, chu, ham, mau_nen, mau_chu, mau_nhan, co_chu=9, kieu="normal", le_ngang=0, le_doc=0):
    return tk.Button(khung_cha, text=chu, command=ham, font=(FONT, co_chu, kieu), bg=mau_nen, fg=mau_chu, activebackground=mau_nhan, activeforeground=mau_chu, relief="flat", bd=0, cursor="hand2", padx=le_ngang, pady=le_doc)

def tao_tuy_chon(khung_cha, nhan, gia_tri, mac_dinh, vien, day_vien, khoang_duoi):
    khung = tk.Frame(khung_cha, bg="#191536", padx=12, pady=10, highlightbackground=vien, highlightthickness=day_vien)
    khung.pack(fill="x", pady=(0, khoang_duoi))
    tk.Radiobutton(khung, text=nhan, variable=che_do_chia, value=gia_tri, command=cap_nhat_che_do_chon, font=(FONT, 10, "bold"), bg="#191536", fg="#F1F5F9", activebackground="#191536", activeforeground="#F1F5F9", selectcolor="#110E26", cursor="hand2").pack(side="left")
    spin = tk.Spinbox(khung, from_=1, to=99, width=5, font=(FONT, 11, "bold"), justify="center", bg="#100D22", fg="white", insertbackground="white", buttonbackground=THE, relief="flat", highlightbackground="#4B3F7D", highlightcolor=CYAN, highlightthickness=1)
    spin.delete(0, tk.END)
    spin.insert(0, mac_dinh)
    spin.pack(side="right", ipady=4)
    return khung, spin

cua_so = tk.Tk()
cua_so.title("Ứng dụng Chia Nhóm và Chọn Ngẫu Nhiên")
cua_so.geometry("920x700")
cua_so.minsize(780, 600)
khung_chinh = tk.Frame(cua_so, bg=NEN, padx=22, pady=14)
khung_chinh.pack(fill="both", expand=True)

tk.Label(khung_chinh, text="🎲 ỨNG DỤNG CHIA NHÓM SIÊU TỐC", font=(FONT, 20, "bold"), bg=NEN, fg=CYAN).pack(pady=(2, 2))
tk.Label(khung_chinh, text="Chia nhóm ngẫu nhiên • Hoạt họa quay số • Xuất kết quả tự động", font=(FONT, 9), bg=NEN, fg="#94A3B8").pack(pady=(0, 10))
tk.Frame(khung_chinh, bg="#2E2656", height=1).pack(fill="x", pady=(0, 14))

khung_tren = tk.Frame(khung_chinh, bg=NEN)
khung_tren.pack(fill="x")
khung_tren.columnconfigure((0, 1), weight=1, uniform="cot")

cot_trai = tk.Frame(khung_tren, bg=THE, padx=16, pady=14, highlightbackground="#383063", highlightthickness=1)
cot_trai.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
header_trai = tk.Frame(cot_trai, bg=THE)
header_trai.pack(fill="x", pady=(0, 10))
tk.Label(header_trai, text="📝 Danh sách thành viên", font=(FONT, 11, "bold"), bg=THE, fg="#F1F5F9").pack(side="left")
label_tong_so = tk.Label(header_trai, text="👥 Tổng: 6 người", font=(FONT, 9, "bold"), bg="#162347", fg="#38BDF8", padx=10, pady=3, highlightbackground="#0891B2", highlightthickness=1)
label_tong_so.pack(side="right")
text_nhap = tao_o_text(cot_trai, rong=30, cao=10)
text_nhap.insert("1.0", MAU_MAC_DINH)
text_nhap.bind("<KeyRelease>", cap_nhat_tong_so)
chan_trai = tk.Frame(cot_trai, bg=THE)
chan_trai.pack(fill="x", pady=(10, 0))
tao_nut(chan_trai, "📂 Mở file .txt", tai_file_txt, "#1E2952", "#60A5FA", "#2A3A73", kieu="bold", le_ngang=12, le_doc=6).pack(side="left", padx=(0, 8))
tao_nut(chan_trai, "🗑 Xóa hết", xoa_tat_ca, "#5C1622", "#FCA5A5", "#7F1D1D", kieu="bold", le_ngang=12, le_doc=6).pack(side="left")
tk.Label(chan_trai, text="Tự lọc trùng tên", font=(FONT, 9, "italic"), bg=THE, fg="#94A3B8").pack(side="right")

cot_phai = tk.Frame(khung_tren, bg=THE, padx=16, pady=14, highlightbackground="#383063", highlightthickness=1)
cot_phai.grid(row=0, column=1, sticky="nsew", padx=(10, 0))
tk.Label(cot_phai, text="⚙ Cài đặt chia nhóm", font=(FONT, 11, "bold"), bg=THE, fg="#F1F5F9").pack(anchor="w", pady=(0, 10))
che_do_chia = tk.StringVar(value="so_nhom")
khung_nhom, spin_nhom = tao_tuy_chon(cot_phai, "Chia theo số nhóm", "so_nhom", "2", CYAN, 2, 10)
khung_nguoi, spin_nguoi = tao_tuy_chon(cot_phai, "Chia theo số người/nhóm", "so_nguoi", "3", "#383063", 1, 12)
tao_nut(cot_phai, "⚡  TẠO NHÓM NGẪU NHIÊN!", chia_nhom, "#06B6D4", "#090D16", "#0891B2", co_chu=11, kieu="bold", le_doc=10).pack(fill="x", pady=(0, 8))
tao_nut(cot_phai, "🎯 Chọn 1 người ngẫu nhiên", chon_mot_nguoi, "#9333EA", "white", "#7E22CE", co_chu=10, kieu="bold", le_doc=9).pack(fill="x", pady=(0, 8))
label_quay_so = tk.Label(cot_phai, text="Chờ lệnh quay số...", font=(FONT, 10, "italic"), bg="#090714", fg="#64748B", pady=12, highlightbackground="#9A5B13", highlightthickness=1)
label_quay_so.pack(fill="x")

header_kq = tk.Frame(khung_chinh, bg=NEN)
header_kq.pack(fill="x", pady=(14, 8))
tk.Label(header_kq, text="🏆 Kết quả chia nhóm", font=(FONT, 11, "bold"), bg=NEN, fg="#F1F5F9").pack(side="left")
tao_nut(header_kq, "💾 Lưu kết quả (.txt)", luu_ket_qua, "#15803D", "white", "#166534", kieu="bold", le_ngang=14, le_doc=5).pack(side="right")
text_ket_qua = tao_o_text(khung_chinh, le_ngang=12, cao=7)
text_ket_qua.tag_configure("tieu_de_nhom", font=(FONT, 11, "bold"), foreground=CYAN, background="#0E3A4D")
label_trang_thai = tk.Label(cua_so, text="Trạng thái: Sẵn sàng.", font=(FONT, 9), bg="#110E26", fg="#94A3B8", anchor="w", padx=14, pady=5)
label_trang_thai.pack(fill="x", side="bottom")
cua_so.mainloop()