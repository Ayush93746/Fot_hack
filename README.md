# 📚 Patna Smart Tutor: Theme 4 Solver
**Bridging the Educational Gap in Resource-Scarce Environments**

### 🌍 The Problem (Theme 4)
In Patna, Bihar, three siblings share a single cracked smartphone and a **1.5 GB daily data limit**. Streaming a 500MB lecture video consumes 33% of their daily data, often leaving the youngest siblings with no resources for their lessons.

### 💡 Our Solution
The **Patna Smart Tutor** is an AI-powered distillation engine designed for "Data-Bankrupt" environments. It converts high-bandwidth video content into lightweight, offline-ready study materials.

---

### 🚀 Key Features
* **Local Audio Extraction (Edge Processing):** Uses `MoviePy` to convert a 500MB video into a 5MB audio file locally on the device. **Saves 99% of user data.**
* **AI-Driven Distillation:** Uses **Gemini 1.5 Flash** to analyze audio and generate structured, board-exam-ready notes.
* **Offline Legacy (PDF Generation):** Generates a 50KB **PDF** that the student can download and study all night with **zero internet connection**.
* **Cracked-Screen UX:** A clean, high-contrast Streamlit interface with large buttons for accessibility on damaged hardware.

---

### 📊 Data Impact Dashboard
| Resource Type | Data Size | Data Saved |
| :--- | :--- | :--- |
| Original Video | 500 MB | 0% |
| **Distilled Audio** | **5 MB** | **99%** |
| **Study PDF** | **50 KB** | **99.9%** |

---

### 🛠️ Technical Stack
* **Frontend:** Streamlit (Python)
* **Intelligence:** Google Gemini API (1.5 Flash)
* **Media Processing:** MoviePy (Local Extraction)
* **Document Generation:** FPDF
* **Deployment:** Google Colab + Localtunnel (Remote Demo Ready)

---

### ⚙️ Installation & Setup
1. **Clone the repository:**
   ```bash
   git clone [https://github.com/your-repo/patna-smart-tutor.git](https://github.com/your-repo/patna-smart-tutor.git)
