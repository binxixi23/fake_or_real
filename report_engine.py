import json
import tkinter as tk

def get_lang_headers(selected_lang):
    lang_headers = {
        "Vietnamese": {
            "product": "📦 SẢN PHẨM", "brand": "🏭 THƯƠNG HIỆU",
            "sec0": "📋 0. THÔNG TIN CHI TIẾT SẢN PHẨM", "origin": "Xuất xứ", "store": "Cửa hàng phân phối", "ing": "Thành phần đầy đủ",
            "sec1": "💰 1. ĐỘT PHÁ CHI PHÍ ƯỚC TÍNH", "raw": "Nguyên liệu thô", "cogs": "Giá thành sản xuất (COGS)",
            "sec2": "🏛️ 2. PHÂN TÍCH THUẾ & GIÁ", "tax": "Thuế ẩn ước tính",
            "sec3": "🧬 3. SỨC KHỎE CÁ NHÂN HÓA", "reason": "Lý do",
            "sec4": "🌱 4. CHẤM ĐIỂM MÔI TRƯỜNG", "carbon": "Dấu chân Carbon", "detail": "Chi tiết"
        },
        "English": {
            "product": "📦 PRODUCT", "brand": "🏭 BRAND",
            "sec0": "📋 0. DETAILED PRODUCT INFORMATION", "origin": "Origin Country", "store": "Retail Stores", "ing": "Full Ingredients",
            "sec1": "💰 1. ESTIMATED COST BREAKDOWN", "raw": "Raw materials", "cogs": "Manufacturing cost (COGS)",
            "sec2": "🏛️ 2. TAX & PRICING ANALYSIS", "tax": "Estimated hidden taxes",
            "sec3": "🧬 3. PERSONALIZED HEALTH", "reason": "Reason",
            "sec4": "🌱 4. ENVIRONMENTAL SCORE", "carbon": "Carbon Footprint", "detail": "Details"
                },
        "Spanish": {
            "product": "📦 PRODUCTO", "brand": "🏭 MARCA",
            "sec0": "📋 0. INFORMACIÓN DETALLADA DEL PRODUCTO", "origin": "País de origen", "store": "Tiendas minoristas", "ing": "Ingredientes completos",
            "sec1": "💰 1. DESGLOSE DE COSTOS ESTIMADOS", "raw": "Materias primas", "cogs": "Costo de fabricación (COGS)",
            "sec2": "🏛️ 2. ANÁLISIS DE IMPUESTOS Y PRECIOS", "tax": "Impuestos ocultos estimados",
            "sec3": "🧬 3. SALUD PERSONALIZADA", "reason": "Razón",
            "sec4": "🌱 4. PUNTUACIÓN AMBIENTAL", "carbon": "Huella de carbono", "detail": "Detalles"
        }
    }
    return lang_headers.get(selected_lang, lang_headers["Vietnamese"])

def render_report_to_widget(text_widget, raw_data, ai_report_json, selected_lang):
    text_widget.delete("1.0", tk.END)
    headers = get_lang_headers(selected_lang)
    
    p_name = raw_data.get('product_name', 'Unknown').upper()
    p_brand = raw_data.get('brands', 'Unknown')
    
    text_widget.insert(tk.END, f"{headers['product']}: {p_name}\n")
    text_widget.insert(tk.END, f"{headers['brand']}: {p_brand}\n")
    text_widget.insert(tk.END, "==================================================\n\n")
    
    try:
        data = json.loads(ai_report_json)
        
        # Khối 0: Thông tin chi tiết mới bổ sung
        if "product_details" in data:
            text_widget.insert(tk.END, f"{headers['sec0']}:\n")
            text_widget.insert(tk.END, f"   - {headers['origin']}: {data['product_details']['origin_country']}\n")
            text_widget.insert(tk.END, f"   - {headers['store']}: {data['product_details']['retail_stores']}\n")
            text_widget.insert(tk.END, f"   - {headers['ing']}: {data['product_details']['full_ingredients']}\n\n")
        
        # Khối 1: Chi phí
        text_widget.insert(tk.END, f"{headers['sec1']}:\n")
        text_widget.insert(tk.END, f"   - {headers['raw']}: {data['cost_breakdown']['raw_material_estimated']}\n")
        text_widget.insert(tk.END, f"   - {headers['cogs']}: {data['cost_breakdown']['manufacturing_cost_cogs']}\n\n")
        
        # Khối 2: Thuế
        text_widget.insert(tk.END, f"{headers['sec2']}:\n")
        text_widget.insert(tk.END, f"   - {headers['tax']}: {data['tax_and_pricing']['hidden_taxes_estimated']}\n\n")
        
        # Khối 3: Sức khỏe
        status_raw = data['personalized_health']['status'].upper()
        status_icon = "🚨" if ("CẢNH BÁO" in status_raw or "RED" in status_raw or "ALERTA" in status_raw) else "✅"
        text_widget.insert(tk.END, f"{headers['sec3']}: {status_icon} {data['personalized_health']['status']}\n")
        text_widget.insert(tk.END, f"   - {headers['reason']}: {data['personalized_health']['reason']}\n\n")
        
        # Khối 4: Môi trường
        text_widget.insert(tk.END, f"{headers['sec4']}:\n")
        text_widget.insert(tk.END, f"   - {headers['carbon']}: {data['sustainability']['carbon_footprint_score']}\n")
        text_widget.insert(tk.END, f"   - {headers['detail']}: {data['sustainability']['explanation']}\n")
        
    except Exception:
        text_widget.insert(tk.END, str(ai_report_json))
