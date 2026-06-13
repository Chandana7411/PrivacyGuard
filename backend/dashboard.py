import streamlit as st
from detector import scan_image
from blur import blur_sensitive_regions
from PIL import Image

st.set_page_config(
    page_title="PrivacyGuard",
    page_icon="🔒",
    layout="wide"
)

st.title("🔒 PrivacyGuard")
st.subheader("AI-Powered Privacy Leakage Detection System")

uploaded_file = st.file_uploader(
    "Upload a Screenshot",
    type=["png", "jpg", "jpeg"]
)

if uploaded_file:

    # Save uploaded image
    with open(uploaded_file.name, "wb") as f:
        f.write(uploaded_file.getbuffer())

    # Run detector
    result = scan_image(uploaded_file.name)

    # Generate blurred image
    blurred_image = blur_sensitive_regions(uploaded_file.name)

    # Layout
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Original Image")
        st.image(uploaded_file.name)

    with col2:
        st.markdown("### Safe Image")
        st.image(blurred_image)

    st.markdown("---")

    st.markdown("## Detected Sensitive Information")

    if result["detected"]:
        for item in result["detected"]:
            st.success(item)
    else:
        st.info("No sensitive information found")

    st.markdown("---")

    st.markdown("## Privacy Risk Analysis")

    st.metric(
        label="Risk Score",
        value=f'{result["risk_score"]}/100'
    )

    st.metric(
        label="Risk Level",
        value=result["risk_level"]
    )

    st.markdown("---")

    st.markdown("## Recommendations")

    for rec in result["recommendations"]:
        st.warning(rec)

    st.markdown("---")

    with open(blurred_image, "rb") as file:
        st.download_button(
            label="⬇ Download Safe Image",
            data=file,
            file_name="safe_image.png",
            mime="image/png"
        )