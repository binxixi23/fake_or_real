# AI-Powered Product Financial Architect & Health Intelligence Scanner 🚀
![AI Powered Product Financial Architect](./AI_Powered_Product_Financial_Architect.png)
An intelligent desktop application built with Python and Tkinter that leverages Computer Vision and Generative AI to decode major US retail product barcodes. It empowers consumers by stripping away corporate "business secrets," reverse-engineering cost structures, and cross-referencing ingredient safety against a personalized health profile in real-time.

---

## 🔥 Why This App is Different (and Smarter)

Unlike standard commercial barcode scanners (which only show retail prices and push affiliate links), this application acts as a private **Supply Chain Economist** and **Personal Nutritionist** for your family.

1. **Reverse-Engineered Product Costing (COGS Breakdown):** It analyzes the chemical/ingredient list, tracks wholesale commodity prices, and bypasses corporate confidentiality to estimate the actual manufacturing cost. You see exactly how much profit margin a brand is taking.
2. **Personalized, Zero-Spam Health Guard:** Instead of showing generic public ratings or star reviews, it cross-references the item's precise chemical ingredients against your personal medical profile (allergies, diet, conditions) for an instant, customized safety verdict.
3. **Multi-Language Digital Product Passport (DPP):** Aggregates hidden supply chain data across 4 distinct database layers (including fallback networks) and formats the output into clean, structured Markdown reports in **English, Vietnamese, or Spanish** with a single click.

---

## 🛠️ Architecture & Core Modules

The project is engineered using a robust, decoupled, and error-resistant 6-module architecture to avoid data conflicts and ensure continuous up-time:

*   `main.py`: The central controller managing the real-time camera loop, barcode alignment, audio triggers, and GUI events.
*   `app_gui.py`: Houses the Tkinter-based responsive UI layouts, multi-language toggles, manual barcode entry frames, and log history viewports.
*   `database.py`: A smart 4-tier fallback network utilizing *Open Products Facts*, *Open Food Facts*, *UPCItemDB*, and local catalog memory to guarantee product resolution.
*   `ai_engine.py`: Interacts with OpenAI's `gpt-4o-mini` framework, explicitly locking the AI model into a clean JSON structure mode.
*   `report_engine.py`: Translates raw machine data and complex JSON variables into beautiful, user-friendly lists.
*   `config.py`: Centralized node handling health profiles, paths, and environment variable states.

---

## 📦 Technical Stack & Libraries

*   **Core Language:** Python 3.10+
*   **Computer Vision / Scanner Engine:** OpenCV (`opencv-python`) & ZBar (`pyzbar`)
*   **GUI Subsystem:** Tkinter (Native Python GUI) & Pillow (`PIL`)
*   **AI Orchestration:** OpenAI Python SDK & `python-dotenv` (Security)
*   **Database Interface:** Python `requests` & `csv` modules

---

## 🚀 Installation & Local Deployment

### 1. Clone the Directory
```bash
git clone https://github.com
cd fake_or_real
```

### 2. Install Required Dependencies
Ensure your computer has the necessary hardware modules and run:
```bash
pip install opencv-python pyzbar openai requests pillow python-dotenv
```
*(Note for Windows users: If ZBar throws an initialization error, ensure the `pyzbar` path variables are clean or run `pip install pyzbar-x`).*

### ### 3. Configure Your Secret Environment File
Create a file named `.env` in the root folder (this file is automatically ignored by GitHub via `.gitignore` to protect your wallet):
```text
OPENAI_API_KEY=your_actual_openai_api_key_here
```

### 4. Fire Up the System
```bash
python main.py
```

---

## 📸 Core UX Workflow

1. Select your target output language (**English / Vietnamese / Spanish**) on the control bar.
2. Align any standard US retail barcode (Walmart, Target, HEB, Amazon, Kroger) inside the camera viewport.
3. Upon hearing the hardware **Beep Audio Trigger**, the data instantly pushes through the fallback network.
4. View your cleanly formatted report mapping out **Detailed Product Specs, Raw Cost Estimations, Hidden Taxes, and Personalized Safety Statuses** on the graphical monitor.
5. If the camera is out of focus, type the UPC numerical sequence into the **Manual Input Bar** and click **Analyze** or press **Enter**.
6. Every single transaction logs directly into `history_log.csv` offline for your personal tracking.

---

## 🔒 Security Compliance

This repository strictly adheres to standard industry production protocols. **Zero hardcoded API keys exist within this source code.** All configurations are retrieved at runtime via isolated environmental hooks through the local `.env` ecosystem.

