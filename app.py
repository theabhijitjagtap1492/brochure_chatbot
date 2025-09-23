import streamlit as st
from llm_engine import get_brochure_llm
from image_generator import generate_image  # make sure image_generator.py exists

# Load cached LLM
llm = get_brochure_llm()

# Streamlit UI
st.set_page_config(page_title="AI Brochure Generator", layout="wide")
st.title("📄 AI-Powered Brochure Generator")

# Sidebar Inputs
st.sidebar.header("Brochure Inputs")
company = st.sidebar.text_input("Company Name", "TechVision Ltd.")
topic = st.sidebar.text_input("Brochure Topic", "AI Solutions")
bg_color = st.sidebar.color_picker("Background Color", "#ffffff")

# Generate Button
if st.sidebar.button("Generate Brochure"):
    with st.spinner("Generating brochure content..."):
        content = llm.generate_brochure_content(company, topic, bg_color)

    st.subheader("📝 Generated Brochure Content")
    st.write(content)

    # Generate Image
    with st.spinner("Creating brochure image..."):
        image_url = generate_image(company, topic, bg_color)

    st.subheader("🖼️ Generated Image")
    st.image(image_url, caption="AI-Generated Brochure Design", use_container_width=True)





