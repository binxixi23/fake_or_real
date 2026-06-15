import tkinter as tk
from tkinter import ttk, messagebox
import os
import csv
import config

class BaseScannerGUI:
    def __init__(self, window):
        self.window = window
        self.window.title("AI Product Scanner & Cost Architect")
        self.window.geometry("1200x750")  # Tăng chiều cao lên một chút để vừa ô nhập liệu
        self.window.configure(bg="#f4f6f9")
        
        # --- THANH ĐIỀU KHIỂN TRÊN CÙNG (TOP BAR) ---
        top_frame = tk.Frame(self.window, bg="#1e293b", height=60)
        top_frame.pack(fill=tk.X, side=tk.TOP)
        
        title_label = tk.Label(top_frame, text="AI PRODUCT SCANNER", font=("Helvetica", 14, "bold"), fg="white", bg="#1e293b")
        title_label.pack(side=tk.LEFT, padx=20, pady=15)
        
        # MỤC CHỌN NGÔN NGỮ ĐỒ HỌA
        tk.Label(top_frame, text="Language:", font=("Helvetica", 11), fg="white", bg="#1e293b").pack(side=tk.LEFT, padx=(30, 5))
        self.lang_var = tk.StringVar(value="Vietnamese")
        self.lang_combo = ttk.Combobox(top_frame, textvariable=self.lang_var, values=["Vietnamese", "English", "Spanish"], state="readonly", width=12)
        self.lang_combo.pack(side=tk.LEFT, pady=15)
        
        # NÚT XEM LỊCH SỬ
        self.history_btn = tk.Button(top_frame, text="📜 Xem Lịch Sử Quét", font=("Helvetica", 10, "bold"), bg="#3b82f6", fg="white", bd=0, padx=15, pady=5)
        self.history_btn.pack(side=tk.RIGHT, padx=20, pady=15)
        
        # NÚT THOÁT
        self.exit_btn = tk.Button(top_frame, text="❌ Thoát (Q)", font=("Helvetica", 10, "bold"), bg="#ef4444", fg="white", bd=0, padx=15, pady=5)
        self.exit_btn.pack(side=tk.RIGHT, pady=15)
        
        # --- BỐ CỤC CHÍNH ---
        main_layout = tk.Frame(self.window, bg="#f4f6f9")
        main_layout.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # Khung bên trái: Camera & Ô nhập mã thủ công
        left_frame = tk.LabelFrame(main_layout, text=" Live Camera Stream ", font=("Helvetica", 10, "bold"), bg="white", pady=10, padx=10)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        self.camera_label = tk.Label(left_frame, text="Đang kết nối Camera...", font=("Helvetica", 12), bg="black", fg="white")
        self.camera_label.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # THÊM Ô GÕ MÃ VẠCH THỦ CÔNG (MANUAL INPUT BAR)
        manual_frame = tk.Frame(left_frame, bg="white")
        manual_frame.pack(fill=tk.X, side=tk.BOTTOM)
        
        tk.Label(manual_frame, text="Nhập mã thủ công:", font=("Helvetica", 10, "bold"), bg="white", fg="#1e293b").pack(side=tk.LEFT, padx=(5, 5))
        self.barcode_entry = tk.Entry(manual_frame, font=("Helvetica", 11), width=20, bd=1, relief=tk.SOLID)
        self.barcode_entry.pack(side=tk.LEFT, padx=5, ipady=3)
        
        self.search_btn = tk.Button(manual_frame, text="🔍 Phân Tích", font=("Helvetica", 10, "bold"), bg="#10b981", fg="white", bd=0, padx=15, pady=4)
        self.search_btn.pack(side=tk.LEFT, padx=5)
        
        # Khung bên phải: Kết quả JSON
        right_frame = tk.LabelFrame(main_layout, text=" Optimized Mobile JSON UI Data ", font=("Helvetica", 10, "bold"), bg="white", pady=10, padx=10, width=500)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=False)
        right_frame.pack_propagate(False) 
        
        self.result_text = tk.Text(right_frame, font=("Courier New", 10), bg="#1e293b", fg="#10b981", wrap=tk.WORD)
        self.result_text.pack(fill=tk.BOTH, expand=True)
        self.result_text.insert(tk.END, "====== CHỜ QUÉT MÃ VẠCH SẢN PHẨM ======\nHãy đặt mã vạch trước camera máy tính của bạn.\nHoặc gõ mã số vào ô bên dưới rồi bấm 'Phân Tích'.")

    def show_history_window(self):
        history_win = tk.Toplevel(self.window)
        history_win.title("Lịch Sử Quét Sản Phẩm")
        history_win.geometry("800x450")
        history_win.configure(bg="#f4f6f9")
        
        lbl = tk.Label(history_win, text="DANH SÁCH SẢN PHẨM ĐÃ KIỂM TRA", font=("Helvetica", 12, "bold"), bg="#f4f6f9", fg="#1e293b")
        lbl.pack(pady=10)
        
        cols = ("Thời gian", "Mã vạch", "Tên sản phẩm", "Thương hiệu", "Ngôn ngữ")
        tree = ttk.Treeview(history_win, columns=cols, show="headings", height=15)
        
        for col in cols:
            tree.heading(col, text=col)
            tree.column(col, width=140, anchor=tk.CENTER)
        
        scrollbar = ttk.Scrollbar(history_win, orient=tk.VERTICAL, command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        
        tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(15,0), pady=15)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y, pady=15, padx=(0,15))
        
        if os.path.exists(config.LOG_FILE):
            try:
                with open(config.LOG_FILE, mode='r', encoding='utf-8') as f:
                    reader = csv.reader(f)
                    next(reader, None)  
                    for row in reader:
                        if len(row) >= 5:
                            tree.insert("", tk.END, values=(row[0], row[1], row[2], row[3], row[4]))
            except Exception as e:
                messagebox.showerror("Lỗi", f"Không thể đọc lịch sử: {e}")
        else:
            tree.insert("", tk.END, values=("Chưa có dữ liệu", "-", "-", "-", "-"))
