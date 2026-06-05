import streamlit as st
from pypdf import PdfWriter
import io

# 1. Page Configuration
st.set_page_config(
    page_title="PDF Merger - Combine Multiple PDF Files into One",
    page_icon="📄",
    layout="wide"
)

# 2. Enhanced High-Contrast, Large Font CSS
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
    
    /* Root App Background */
    html, body, [data-testid="stAppViewContainer"] {
        font-family: 'Inter', sans-serif;
        background-color: #f1f5f9 !important;
        background: radial-gradient(circle at top right, rgba(238, 242, 255, 0.8), transparent),
                    radial-gradient(circle at bottom left, rgba(245, 243, 255, 0.8), transparent) !important;
    }
    
    /* Restrict the main content width so it centers beautifully */
    [data-testid="stMainBlockContainer"] {
        max-width: 900px !important;
        padding-top: 4rem !important;
        padding-bottom: 4rem !important;
        margin: 0 auto !important;
    }

    /* Large Header Typography */
    .header-container {
        text-align: center;
        padding: 10px 0 35px 0;
    }
    .main-title {
        font-size: 3.2rem; /* Increased size */
        font-weight: 800;
        color: #0f172a !important; /* Deep solid dark slate */
        margin-bottom: 16px;
        line-height: 1.2;
    }
    .gradient-text {
        background: linear-gradient(135deg, #a855f7 0%, #3b82f6 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .subtitle {
        font-size: 1.4rem; /* Significantly bumped up from 1.1rem */
        color: #334155 !important; /* Highly readable dark gray */
        font-weight: 500;
    }
    
    /* Main Content Card Wrapper */
    .ui-card {
        background-color: #ffffff;
        border-radius: 24px;
        padding: 40px;
        box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.08);
        border: 1px solid #e2e8f0;
        margin-bottom: 35px;
    }

    /* Section Headers inside the card */
    .section-title {
        color: #0f172a !important;
        font-size: 1.6rem !important; /* Bigger section headers */
        font-weight: 700 !important;
        margin-bottom: 20px !important;
    }
    
    /* Custom Streamlit File Uploader Box Customization */
    [data-testid="stFileUploader"] {
        padding: 0 !important;
    }
    [data-testid="stFileUploaderDropzone"] {
        border: 2.5px dashed #a855f7 !important;
        background-color: #fdfafe !important;
        border-radius: 16px !important;
        padding: 3rem 2rem !important;
    }
    /* Fixing the small nested file uploader label text size */
    [data-testid="stFileUploaderDropzone"] Icon, 
    [data-testid="stFileUploaderDropzone"] div {
        font-size: 1.15rem !important;
        color: #475569 !important;
        font-weight: 500;
    }
    
    /* Highly Visible Status Text */
    .status-text {
        text-align: center; 
        color: #047857 !important; /* Solid Emerald Green */
        font-size: 1.15rem !important; 
        margin: 20px 0; 
        font-weight: 600;
    }
    .empty-state-text {
        text-align: center; 
        color: #475569 !important; /* Dark slate gray instead of light gray */
        padding: 25px 0; 
        font-size: 1.2rem !important;
        font-weight: 500;
    }
    
    /* Dynamic File Row Items */
    .file-row {
        background: #f8fafc;
        border: 1px solid #cbd5e1;
        padding: 16px 24px;
        border-radius: 12px;
        margin-top: 12px;
        display: flex;
        justify-content: space-between;
        align-items: center;
    }
    .file-info-left {
        display: flex;
        align-items: center;
        gap: 14px;
        font-size: 1.15rem !important; /* Larger filename printout */
    }
    .pdf-badge {
        background-color: #dc2626; 
        color: white; 
        padding: 4px 8px; 
        font-size: 0.8rem; 
        font-weight: 800; 
        border-radius: 6px;
    }
    .file-size-right {
        color: #475569 !important;
        font-size: 1.1rem !important;
        font-weight: 600;
    }
    
    /* Huge Action Execution Button */
    .stButton>button {
        width: 100% !important;
        background: linear-gradient(90deg, #a855f7 0%, #3b82f6 100%) !important;
        color: white !important;
        border: none !important;
        padding: 16px 32px !important;
        font-size: 1.3rem !important; /* Bigger, bolder action typography */
        font-weight: 700 !important;
        border-radius: 14px !important;
        box-shadow: 0 12px 20px -3px rgba(168, 85, 247, 0.3) !important;
        transition: all 0.2s ease-in-out !important;
        margin-top: 20px;
    }
    .stButton>button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 25px 30px -5px rgba(168, 85, 247, 0.4) !important;
    }
    
    /* Download Button Layout Polish */
    [data-testid="stDownloadButton"]>button {
        background: #059669 !important;
        box-shadow: 0 12px 20px -3px rgba(5, 150, 105, 0.3) !important;
    }
    [data-testid="stDownloadButton"]>button:hover {
        box-shadow: 0 25px 30px -5px rgba(5, 150, 105, 0.4) !important;
    }
    
    /* Layout Features Grid Info Boxes */
    .features-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
        gap: 20px;
        margin-top: 45px;
    }
    .feature-card {
        padding: 24px;
        border-radius: 16px;
        border: 1px solid transparent;
        font-size: 1.05rem; /* Increased description sizing */
        line-height: 1.5;
    }
    .feat-secure { background-color: #f5f3ff; border-color: #c084fc; color: #4c1d95; }
    .feat-fast { background-color: #f0fdf4; border-color: #86efac; color: #14532d; }
    .feat-quality { background-color: #fffbeb; border-color: #fde047; color: #78350f; }
    .feat-anywhere { background-color: #f0f9ff; border-color: #7dd3fc; color: #0c4a6e; }
    .feature-title { font-weight: 700; margin-bottom: 8px; font-size: 1.15rem; }
    
    /* Clean out default branding lines completely */
    #MainMenu, footer, header { visibility: hidden; display: none !important; }
    </style>
    """, unsafe_allow_html=True)

# 3. Header
st.markdown("""
    <div class="header-container">
        <h1 class="main-title">Merge Multiple <span class="gradient-text">PDF Files</span> into One</h1>
        <p class="subtitle">Select, arrange and merge your PDF files in just a few clicks.</p>
    </div>
""", unsafe_allow_html=True)

# 4. Content Area
st.markdown('<div class="ui-card">', unsafe_allow_html=True)
st.markdown('<div class="section-title">📥 Add PDF Files</div>', unsafe_allow_html=True)

uploaded_files = st.file_uploader(
    "Upload files block", 
    type="pdf", 
    accept_multiple_files=True,
    label_visibility="collapsed"
)

st.markdown('<p class="status-text">🛡️ Your files are secure. Processing happens safely in-memory.</p>', unsafe_allow_html=True)

if uploaded_files:
    st.markdown("<div style='margin-top: 30px;'></div>", unsafe_allow_html=True)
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
    
    st.markdown("<div style='margin-top: 30px;'></div>", unsafe_allow_html=True)
    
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
    st.markdown('<p class="empty-state-text">No documents uploaded yet. Upload some files above to begin.</p>', unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# 5. Features Summary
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
    
    <div style="text-align: center; color: #475569; font-size: 0.95rem; margin-top: 50px; font-weight: 500;">
        Made with ❤️ for productivity • © 2026 PDF Merger. All rights reserved.
    </div>
""", unsafe_allow_html=True)