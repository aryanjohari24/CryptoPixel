# app.py
# This is the main file to run your project.
# It integrates your core logic and analysis tools into a web app.
import os
import streamlit as st
from PIL import Image
import io

# Import your modules
import core_logic
import analysis_tools

# --- Page Configuration ---
st.set_page_config(
    page_title="CryptoPixel",
    page_icon="🖼️",
    layout="wide"
)

# --- Logo & Title ---
st.title("CryptoPixel 🖼️")
st.write("A simple web app for image encryption and security analysis using chaotic logistic maps.")

# --- Sidebar (The "Menu") ---
st.sidebar.title("CryptoPixel Menu")

st.sidebar.header("1. Set Mode")
mode = st.sidebar.radio("Choose operation:", ("Encrypt", "Decrypt"), horizontal=True)

st.sidebar.header("2. Set Secret Key")
st.sidebar.info("Chaotic behavior (required for security) occurs when **3.57 < r ≤ 4.0**.")
key_x0 = st.sidebar.slider("Initial Value (x0)", 0.01, 0.99, 0.25, 0.01)
key_r = st.sidebar.slider("Rate (r)", 3.57, 4.0, 3.99, 0.01)
key = {'x0': key_x0, 'r': key_r}

st.sidebar.header("3. Upload Image")
uploaded_file = st.sidebar.file_uploader("Choose an image...", type=["jpg", "png", "bmp", "jpeg"])

# --- Main App Logic ---
if uploaded_file is not None:
    original_image = Image.open(uploaded_file)
    
    col1, col2 = st.columns(2)
    with col1:
        st.image(original_image, caption="Original Image", use_column_width=True)

    # Placeholder for the processed image
    with col2:
        processed_image_placeholder = st.empty()

    # Button to trigger encryption/decryption
    if st.sidebar.button(f"Run {mode}", use_container_width=True, type="primary"):
        with st.spinner(f"{mode}ing image..."):
            try:
                # Call your modified core logic
                processed_image = core_logic.process_image(original_image, key, mode.lower())
                
                # Display the processed image
                processed_image_placeholder.image(processed_image, caption=f"{mode}ed Image", use_column_width=True)
                st.success("Processing complete!")
                
                # Store images in session state for analysis
                st.session_state.original = original_image
                st.session_state.processed = processed_image
                # Create a file name for download
                f_name, f_ext = os.path.splitext(uploaded_file.name)
                st.session_state.processed_filename = f"{f_name}_{mode.lower()}.png"

            except Exception as e:
                st.error(f"An error occurred during processing: {e}")

else:
    st.info("Please upload an image using the sidebar menu to begin.")


# --- Download & Analysis Section ---
# This section only appears after an image has been processed
if 'processed' in st.session_state:
    st.divider()
    st.header("Download & Analyze")
    
    col_dl, col_analysis = st.columns([1, 1.5]) # Give analysis more space
    
    with col_dl:
        st.subheader("Download")
        
        # Convert PIL image to bytes for download
        buf = io.BytesIO()
        st.session_state.processed.save(buf, format="PNG")
        byte_im = buf.getvalue()
        
        st.download_button(
            label="Download Processed Image",
            data=byte_im,
            file_name=st.session_state.processed_filename,
            mime="image/png",
            use_container_width=True
        )

    with col_analysis:
        st.subheader("Security Analysis")
        if st.button("Run Analysis", use_container_width=True):
            with st.spinner("Generating analysis plots..."):
                
                # 1. Histogram Analysis
                st.markdown("#### Color Histogram Analysis")
                st.write("A good encryption algorithm flattens the histogram, hiding all patterns.")
                hist_fig = analysis_tools.create_histogram_figure(
                    st.session_state.original, 
                    st.session_state.processed
                )
                st.pyplot(hist_fig)
                
                # 2. Correlation Analysis
                st.markdown("#### Pixel Correlation Analysis")
                st.write("In a secure image, adjacent pixels should have no correlation (a random cloud).")
                corr_fig = analysis_tools.create_correlation_figure(
                    st.session_state.original, 
                    st.session_state.processed
                )
                st.pyplot(corr_fig) 