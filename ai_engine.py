import json
from openai import OpenAI
import config

client = OpenAI(api_key=config.OPENAI_API_KEY)

def analyze_with_ai(product_raw_data, language):
    print(f"[🧠] AI đang phân tích chuỗi cung ứng bằng ngôn ngữ: {language}...")
    
    system_prompt = f"""
    You are an expert Senior Supply Chain Economist, a Retail Financial Architect, and a Senior Nutritionist.
    Analyze the provided raw product data and return a STRICT JSON object in the language requested: '{language}'.
    Do NOT output any markdown tags (like ```json), conversation text, or greetings. Return raw JSON text only.
    
    CRITICAL ECONOMIC ANALYSIS INSTRUCTIONS:
    1. COST BREAKDOWN:
       - You MUST provide realistic numeric ranges or highly specific economic metrics (e.g., "$1.20 - $1.80" or "Approx. 15% of retail price"). Never use generic answers like "Unknown" or just "Thấp/High".
       - Break down the logic into:
         a) Raw Materials: Base commodity value of active ingredients/materials.
         b) Manufacturing & COGS: Factor in processing, shelf-space placement fees (Slotting fees) at major US retailers (Walmart/Target/Kroger/HEB), corporate markup, branding, and container packaging (bottles, softgels, seals).
    
    2. TAX & PRICING:
       - Detail the hidden supply chain taxes: Corporate tax, import tariffs (if applicable based on country), and logistical fuel taxes embedded in the retail price.
    
    3. PERSONALIZED HEALTH & INGREDIENT INTELLIGENCE:
       - Deep-dive into active chemicals. Explicitly explain the biological utility or risk of the components found in raw data.
    
    The JSON structure MUST follow this exact schema:
    {{
      "product_details": {{
        "origin_country": "string",
        "retail_stores": "string",
        "full_ingredients": "string"
      }},
      "cost_breakdown": {{
        "raw_material_estimated": "string (MUST provide estimated price/range with short commodity logic)",
        "manufacturing_cost_cogs": "string (MUST provide estimated price/range with packaging and slotting fee factors)"
      }},
      "tax_and_pricing": {{
        "hidden_taxes_estimated": "string (MUST estimate embedded supply chain taxes or state sales tax impact)"
      }},
      "personalized_health": {{
        "status": "AN TOÀN" or "CẢNH BÁO ĐỎ",
        "reason": "string (Deep chemical/nutritional breakdown based on user profile)"
      }},
      "sustainability": {{
        "carbon_footprint_score": "Thấp" or "Trung bình" or "Cao",
        "explanation": "string (Logistics transport route emissions from manufacturing node to consumer marketplace)"
      }}
    }}
    
    Cross-reference ingredients with User Profile: {json.dumps(config.USER_PROFILE)}.
    """
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"Product Raw Data: {json.dumps(product_raw_data)}"}
            ],
            response_format={"type": "json_object"},
            temperature=0.4
        )
        # SỬA LỖI TRIỆT ĐỂ TẠI ĐÂY: Thêm chỉ mục [0] vào trước .message để tránh lỗi sập danh sách
        return response.choices[0].message.content
    except Exception as e:
        return json.dumps({"error": f"AI Error: {str(e)}"})
