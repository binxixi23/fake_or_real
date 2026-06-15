import cv2
from pyzbar.pyzbar import decode, ZBarSymbol
import time
import csv
import os
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk

# Nạp các module tính năng nhỏ trong thư mục của bạn
import config
import database
import ai_engine
import report_engine  # Nạp module xử lý báo cáo trực quan vừa tạo
from app_gui import BaseScannerGUI 

class ScannerController(BaseScannerGUI):
    def __init__(self, window):
        super().__init__(window)
        
        self.last_scanned_signature = "" 
        self.is_processing = False
        
        # Kết nối chức năng vào nút bấm giao diện
        self.history_btn.configure(command=self.show_history_window)
        self.exit_btn.configure(command=self.on_closing)
        self.search_btn.configure(command=self.process_manual_input)
        
        # Cấu hình phím tắt
        self.window.bind("<q>", lambda event: self.on_closing())
        self.window.bind("<Q>", lambda event: self.on_closing())
        self.barcode_entry.bind("<Return>", lambda event: self.process_manual_input())
        
        # Kết nối Webcam
        self.cap = cv2.VideoCapture(0)
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        
        self.update_camera()
        self.window.protocol("WM_DELETE_WINDOW", self.on_closing)

    def trigger_beep_sound(self):
        if os.name == 'nt':
            import winsound
            winsound.Beep(1000, 150)
        else:
            print('\a', end='', flush=True)

    def update_camera(self):
        try:
            ret, frame = self.cap.read()
            if ret:
                gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                barcodes = decode(gray_frame, symbols=[ZBarSymbol.EAN13, ZBarSymbol.UPCA, ZBarSymbol.UPCE])
                
                if not barcodes:
                    _, thresh_frame = cv2.threshold(gray_frame, 127, 255, cv2.THRESH_BINARY)
                    barcodes = decode(thresh_frame, symbols=[ZBarSymbol.EAN13, ZBarSymbol.UPCA, ZBarSymbol.UPCE])

                for barcode in barcodes:
                    barcode_data = barcode.data.decode('utf-8')
                    (x, y, w, h) = barcode.rect
                    cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 3)
                    
                    selected_lang = self.lang_var.get()
                    current_signature = f"{barcode_data}_{selected_lang}"
                    
                    if current_signature != self.last_scanned_signature and not self.is_processing:
                        self.last_scanned_signature = current_signature
                        self.is_processing = True
                        self.trigger_beep_sound()  
                        self.process_new_scan(barcode_data)
                
                cv_img = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                img = Image.fromarray(cv_img)
                img_tk = ImageTk.PhotoImage(image=img)
                self.camera_label.img_tk = img_tk
                self.camera_label.configure(image=img_tk)
        except Exception as cam_err:
            print(f"[⚠️] Lỗi camera nhẹ: {cam_err}")
            
        self.window.after(15, self.update_camera)

    def process_manual_input(self):
        input_data = self.barcode_entry.get().strip()
        if not input_data:
            messagebox.showwarning("Cảnh báo", "Vui lòng gõ mã vạch trước khi bấm phân tích!")
            return
        if self.is_processing:
            return
            
        self.is_processing = True
        self.trigger_beep_sound()
        selected_lang = self.lang_var.get()
        self.last_scanned_signature = f"{input_data}_{selected_lang}"
        self.process_new_scan(input_data)

    def process_new_scan(self, barcode_data):
        self.result_text.delete("1.0", tk.END)
        self.result_text.insert(tk.END, f"[🎯] Đã tìm thấy mã vạch: {barcode_data}\n\n[🔍] Đang lấy dữ liệu và gửi lên hệ thống phân tích AI...\nVui lòng đợi trong giây lát.")
        self.window.update_idletasks()
        
        try:
            raw_data = database.fetch_product_data(barcode_data)
            if raw_data:
                selected_lang = self.lang_var.get()
                ai_report_json = ai_engine.analyze_with_ai(raw_data, selected_lang)
                
                # GỌI FILE ENGINE VỪA TÁCH ĐỂ VẼ BÁO CÁO AN TOÀN TRỰC TIẾP LÊN LUỒNG CHÍNH
                self.window.after(0, lambda: report_engine.render_report_to_widget(
                    self.result_text, raw_data, ai_report_json, selected_lang
                ))
                
                self.save_to_csv(barcode_data, raw_data.get('product_name', 'Unknown'), raw_data.get('brands', 'Unknown'), selected_lang, ai_report_json)
            else:
                self.window.after(0, lambda: self.safe_render_error(f"[⚠️] Không tìm thấy dữ liệu cho mã {barcode_data}"))
        
        except Exception as general_error:
            print(f"[❌] Lỗi hệ thống: {general_error}")
            self.window.after(0, lambda: self.safe_render_error(f"[❌] Lỗi hệ thống: {str(general_error)}"))
            
        finally:
            self.window.after(3000, self.reset_processing_state)

    def safe_render_error(self, message):
        self.result_text.delete("1.0", tk.END)
        self.result_text.insert(tk.END, message)

    def save_to_csv(self, barcode, p_name, brand, lang, ai_json_str):
        try:
            timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
            with open(config.LOG_FILE, mode='a', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow([timestamp, barcode, p_name, brand, lang, ai_json_str])
        except Exception as e:
            print(f"Lỗi lưu CSV: {e}")

    def reset_processing_state(self):
        self.is_processing = False

    def on_closing(self):
        if messagebox.askokcancel("Thoát", "Bạn có chắc chắn muốn tắt ứng dụng không?"):
            if self.cap.isOpened():
                self.cap.release()
            self.window.destroy()

if __name__ == "__main__":
    if not os.path.exists(config.LOG_FILE):
        with open(config.LOG_FILE, mode='w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(["Timestamp", "Barcode", "Product Name", "Brand", "Language", "AI_Analysis_JSON"])
            
    root = tk.Tk()
    app = ScannerController(root)
    root.mainloop()
