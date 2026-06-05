
```python
import streamlit as st
from pypdf import PdfWriter
import io

# 1. Page Configuration
st.set_page_config(
    page_title="PDF Merger - Combine Multiple PDF Files into One",
    page_icon="📄",
    layout="wide"
)

# 2. Premium, High-Contrast Large Typography CSS
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
    
    /* Global App Settings & Subtle Gradient Background */
    html, body, [data-testid="stAppViewContainer"] {
        font-family: 'Inter', sans-serif;
        background-color: #f1f5f9 !important;
        background: radial-gradient(circle at top right, rgba(238, 242, 255, 0.9), transparent),
                    radial-gradient(circle at bottom left, rgba(245, 243, 255, 0.9), transparent) !important;
    }
    
    /* Constrain content container so it doesn't stretch thin on wide displays */
    [data-testid="stMainBlockContainer"] {
        max-width: 920px !important;
        padding-top: 3.5rem !important;
        padding-bottom: 4rem !important;
        margin: 0 auto !important;
    }

    /* Large Header Design */
    .header-container {
        text-align: center;
        padding: 0 0 35px 0;
    }
    .main-title {
        font-size: 3.6rem !important; /* Huge Header */
        font-weight: 800;
        color: #0f172a !important; 
        margin-bottom: 16px;
        line-height: 1.2;
    }
    .gradient-text {
        background: linear-gradient(135deg, #a855f7 0%, #3b82f6 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .subtitle {
        font-size: 1.5rem !important; /* Extremely clear and large description text */
        color: #334155 !important; 
        font-weight: 500;
    }
    
    /* Clean Content Divider */
    .section-title {
        color: #0f172a !important;
        font-size: 1.8rem !important; /* Massive Section Headers */
        font-weight: 700 !important;
        margin-top: 15px !important;
        margin-bottom: 20px !important;
        display: flex;
        align-items: center;
        gap: 12px;
    }
    
    /* Massive Custom Upload Dropzone Box */
    [data-testid="stFileUploader"] {
        padding: 0 !important;
    }
    [data-testid="stFileUploaderDropzone"] {
        border: 3px dashed #a855f7 !important; /* Stronger dashed line */
        background-color: #fdfafe !important;
        border-radius: 20px !important;
        padding: 4.5rem 2rem !important; /* Extra padding inside dropzone */
        transition: all 0.2s ease-in-out;
    }
    [data-testid="stFileUploaderDropzone"]:hover {
        background-color: #faf5ff !important;
        border-color: #3b82f6 !important;
    }
    
    /* Forcing Large Fonts and Layout inside Streamlit's Native Dropzone Text */
    [data-testid="stFileUploaderDropzone"] div div {
        font-size: 1.4rem !important; /* Huge text inside drag and drop area */
        color: #1e293b !important;
        font-weight: 600 !important;
    }
    
    /* Making the native small browse file button larger */
    [data-testid="stFileUploaderDropzone"] button {
        padding: 10px 24px !important;
        font-size: 1.15rem !important;
        font-weight: 600 !important;
        border-radius: 10px !important;
    }
    
    /* Security Message Formatting */
    .status-text {
        text-align: center; 
        color: #047857 !important; 
        font-size: 1.25rem !important; /* Enlarged status message */
        margin: 25px 0; 
        font-weight: 600;
    }
    .empty-state-text {
        text-align: center; 
        color: #475569 !important; 
        padding: 20px 0; 
        font-size: 1.3rem !important;
        font-weight: 500;
    }
    
    /* Premium File Row Layout Cards */
    .file-row {
        background: #ffffff;
        border: 1px solid #cbd5e1;
        padding: 20px 28px; /* Roomier rows */
        border-radius: 16px;
        margin-top: 14px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
    }
    .file-info-left {
        display: flex;
        align-items: center;
        gap: 16px;
        font-size: 1.35rem !important; /* Massive visible text for PDF Name */
    }
    .pdf-badge {
        background-color: #dc2626; 
        color: white; 
        padding: 5px 10px; 
        font-size: 0.9rem; 
        font-weight: 800; 
        border-radius: 8px;
    }
    .file-size-right {
        color: #475569 !important;
        font-size: 1.25rem !important; /* Large visible text for PDF Size */
        font-weight: 600;
    }
    
    /* Huge Action Button Styles */
    .stButton>button {
        width: 100% !important;
        background: linear-gradient(90deg, #a855f7 0%, #3b82f6 100%) !important;
        color: white !important;
        border: none !important;
        padding: 18px 36px !important;
        font-size: 1.45rem !important; /* Huge button font styling */
        font-weight: 700 !important;
        border-radius: 16px !important;
        box-shadow: 0 12px 24px -3px rgba(168, 85, 247, 0.35) !important;
        transition: all 0.2s ease-in-out !important;
        margin-top: 25px;
    }
    .stButton>button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 25px 35px -5px rgba(168, 85, 247, 0.45) !important;
    }
    
    /* Success Custom Download Button Layout Override */
    [data-testid="stDownloadButton"]>button {
        background: #059669 !important;
        font-size: 1.45rem !important;
        box-shadow: 0 12px 24px -3px rgba(5, 150, 105, 0.35) !important;
    }
    [data-testid="stDownloadButton"]>button:hover {
        box-shadow: 0 25px 35px -5px rgba(5, 150, 105, 0.45) !important;
    }
    
    /* Modern Grid Layout Features Trust Summary Boxes */
    .features-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
        gap: 20px;
        margin-top: 55px;
    }
    .feature-card {
        padding: 24px;
        border-radius: 18px;
        border: 1px solid transparent;
        font-size: 1.1rem; 
        line-height: 1.5;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.02);
    }
    .feat-secure { background-color: #f5f3ff; border-color: #c084fc; color: #4c1d95; }
    .feat-fast { background-color: #f0fdf4; border-color: #86efac; color: #14532d; }
    .feat-quality { background-color: #fffbeb; border-color: #fde047; color: #78350f; }
    .feat-anywhere { background-color: #f0f9ff; border-color: #7dd3fc; color: #0c4a6e; }
    .feature-title { font-weight: 700; margin-bottom: 8px; font-size: 1.25rem; }
    
    /* Strip platform styling clutter */
    #MainMenu, footer, header { visibility: hidden; display: none !important; }
    </style>
    """, unsafe_allow_html=True)

# 3. Header Segment
st.markdown("""
    <div class="header-container">
        <h1 class="main-title">Merge Multiple <span class="gradient-text">PDF Files</span> into One</h1>
        <p class="subtitle">Select, arrange and merge your PDF files in just a few clicks.</p>
    </div>
""", unsafe_allow_html=True)

# 4. Working Card Interface Core
st.markdown('<div class="section-title">📂 Add PDF Files</div>', unsafe_allow_html=True)

uploaded_files = st.file_uploader(
    "Upload block element", 
    type="pdf", 
    accept_multiple_files=True,
    label_visibility="collapsed"
)

st.markdown('<p class="status-text">🛡️ Your files are secure. Processing happens safely in-memory.</p>', unsafe_allow_html=True)

if uploaded_files:
    st.markdown("<div style='margin-top: 35px;'></div>", unsafe_allow_html=True)
    st.markdown(f'<div class="section-title">📋 Selected Files ({len(uploaded_files)})</div>', unsafe_allow_html=True)
    
    for idx, file in enumerate(uploaded_files):
        size_mb = round(file.size / (1024 * 1024), 2)
        display_size = f"{size_mb} MB" if size_mb > 0.01 else f"{round(file.size/1024, 1)} KB"
        
        st.markdown(f"""
            <div class="file-row">
                <div class="file-info-left">
                    <span style="color: #64748b;">☰</span>
                    <span class="pdf-badge">PDF</span>
                    <span style="color: #0f172a; font-weight: 600;">{file.name}</span>
                </div>
                <div class="file-size-right">
                    {display_size}
                </div>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<div style='margin-top: 35px;'></div>", unsafe_allow_html=True)
    
    if st.button("🔀 Merge PDF Files"):
        with st.spinner("Combining files safely..."):
            try:
                output_pdf_buffer = io.BytesIO()
                merger = PdfWriter()
                
                for uploaded_file in uploaded_files:
                    merger.append(uploaded_file)
                
                merger.write(output_pdf_buffer)
                merger.close()
                
                st.success("🎉 Your files were successfully combined!")
                st.download_button(
                    label="📥 Download Merged PDF Document",
                    data=output_pdf_buffer.getvalue(),
                    file_name="merged-documents.pdf",
                    mime="application/pdf"
                )
            except Exception as e:
                st.error(f"Something went wrong during merging: {e}")
else:
    st.markdown('<p class="empty-state-text">No documents uploaded yet. Drop files into the zone above to begin.</p>', unsafe_allow_html=True)

# 5. Features Summary Cards Info
st.markdown("""
    <div class="features-grid">
        <div class="feature-card feat-secure">
            <div class="feature-title">🛡️ 100% Secure</div>
            Your files are safe. Merging runs completely in transient storage memory.
        </div>
        <div class="feature-card feat-fast">
            <div class="feature-title">🚀 Fast & Easy</div>
            Merge complex files in fractions of a second with just a click.
        </div>
        <div class="feature-card feat-quality">
            <div class="feature-title">✨ Maintain Quality</div>
            Vector structures, formatting, and resolution qualities remain fully intact.
        </div>
        <div class="feature-card feat-anywhere">
            <div class="feature-title">📱 Works Anywhere</div>
            Responsive styling ready to use seamlessly on desktops, tablets, or phones.
        </div>
    </div>
    
    <div style="text-align: center; color: #475569; font-size: 1.05rem; margin-top: 60px; font-weight: 500; padding-bottom: 20px;">
        Made with ❤️ for productivity • © 2026 PDF Merger. All rights reserved.
    </div>
""", unsafe_allow_html=True)

```
