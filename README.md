<p align="center">
  <a href="https://git.io/typing-svg">
    <img src="https://readme-typing-svg.demolab.com?font=Inter&weight=800&size=40&layers=00000000&padTop=10&duration=3000&pause=1000&color=A855F7&background=FFFFFF00&center=true&vCenter=true&width=700&height=90&lines=PDF+Merger;Combine+Multiple+PDFs+Easily;Fast.+Secure.+In-Memory." alt="Typing SVG" />
  </a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python&logoColor=white" alt="Python Version">
  <img src="https://img.shields.io/badge/Streamlit-1.25%2B-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit">
  <img src="https://img.shields.io/badge/Security-In--Memory-emerald?style=for-the-badge" alt="Security-In-Memory">
</p>

---

## 📌 Project Overview
**PDF Merger** ek simple aur powerful tool hai jo multiple PDF files ko aapas mein combine karke ek single document banata hai. Yeh project Python mein bana hai aur isme do variants available hain: ek elegant graphical frontend (**Streamlit**) aur ek quick lightweight command-line engine (**CLI**).

---

## ✨ Core Features
* 🌐 **Modern Web UI:** Custom Streamlit interface jisme high-contrast typography aur smooth layouts ka use kiya gaya hai.
* 🛡️ **100% Secure & In-Memory:** Tumhari files kisi third-party server par upload nahi hotikhali memory (`io.BytesIO`) mein process hoti hain.
* 📊 **File Metadata View:** Uploaded PDFs ka accurate size aur file counter dynamic tarike se show hota hai.
* 🖥️ **Cross-Platform CLI:** Command-line par bina kisi GUI heavy-load ke instantly file merge karne ka alternative script option.
* ✨ **Maintain Quality:** Formats, high-resolution graphics aur text layout fully intact rehte hain.

---

## 🛠️ Architecture Overview

Yeh project do alag execution flows standardizes karta hai:

1. **Web UI Flow (Streamlit):** Web UI -> Memory Buffer (`pypdf`) -> Instant Download.
2. **CLI Engine Flow:** terminal input -> File Paths -> Disk Output (`PyPDF2`).

---

## 📁 File Structure
```text
pdf-merger/
│
├── app.py          # Web interface script with advanced embedded styling
└── Main.py         # Lightweight terminal-based operational logic script
```
---

## 🚀 Steps to Run

```text
1. Open your terminal or command prompt.
2. Navigate to your project directory:
   cd pdf-merger
3. Install the required dependencies:
   pip install streamlit pypdf PyPDF2
4. Run the application using one of these options:
   
   Option A (Web UI):
   streamlit run app.py
   
   Option B (Terminal/CLI):
   python Main.py
```
---


# Install required external dependencies
pip install streamlit pypdf PyPDF2
