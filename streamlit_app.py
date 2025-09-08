import streamlit as st
from PIL import Image
from google import genai
from io import BytesIO
from dotenv import load_dotenv
from agent import mockup_agent

load_dotenv()

st.set_page_config(
    page_title="Mocka AI - Product Mockup Generator",
    page_icon="🎨",
    layout="centered",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .block-container {
        max-width: 90% !important;
        width: 100% !important;
        padding-left: 1rem !important;
        padding-right: 1rem !important;
    }
    
    .main .block-container {
        padding-top: 1rem !important;
    }
    
    .main-header {
        text-align: center;
        padding: 2rem 0;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        margin-bottom: 2rem;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    
    .style-card {
        background: #f8f9fa;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #667eea;
        margin: 1rem 0;
    }
    
    .upload-section {
        background: white;
        padding: 2rem;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
        margin: 1rem 0;
    }
    
    .image-gallery {
        background: #f8f9fa;
        padding: 1.5rem;
        border-radius: 10px;
        margin: 1rem 0;
    }
    
    .generate-btn {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 0.75rem 2rem;
        border-radius: 25px;
        font-weight: bold;
        cursor: pointer;
        transition: all 0.3s ease;
    }
    
    .generate-btn:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
    }
    
    .mockup-result {
        background: white;
        padding: 2rem;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        margin: 2rem 0;
    }
    
    
    
    .stSpinner {
        text-align: center;
        margin: 2rem 0;
    }
    
    .image-thumbnail {
        transition: transform 0.3s ease;
        border-radius: 8px;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
    }
    
    .image-thumbnail:hover {
        transform: scale(1.05);
    }
    
    /* Custom button styling */
    div[data-testid="stButton"] > button {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%) !important;
        color: white !important;
        border: none !important;
        padding: 0.75rem 2rem !important;
        border-radius: 25px !important;
        font-weight: bold !important;
        font-size: 16px !important;
        transition: all 0.3s ease !important;
        width: 100% !important;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1) !important;
    }
    
    div[data-testid="stButton"] > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 12px rgba(0, 0, 0, 0.2) !important;
        background: linear-gradient(90deg, #5a67d8 0%, #6b46c1 100%) !important;
    }
    
    div[data-testid="stButton"] > button:active {
        transform: translateY(0px) !important;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1) !important;
    }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="main-header">
    <h1>🎨 Mocka AI</h1>
    <p>Professional Product Mockup Generator</p>
</div>
""", unsafe_allow_html=True)

# Sidebar with project description
with st.sidebar:
    st.markdown("## 📖 About Mocka AI")
    
    st.markdown("""
    **Mocka AI** is an advanced AI-powered product mockup generator that transforms your product photos into professional, marketing-ready visuals in seconds.
    """)
    
    with st.expander("🔧 How It Works", expanded=False):
        st.markdown("""
        Our intelligent workflow uses **LangGraph AI agents** to process your images:
        
        1. **🔍 Smart Validation**: Validates uploaded images and style preferences
        2. **🎨 AI Prompt Enhancement**: Gemini 2.5 Flash creates optimized generation prompts
        3. **✨ Professional Generation**: Gemini 2.5 Flash Image Preview generates 3-4 mockup variations
        4. **🎯 Quality Assurance**: Built-in error handling ensures reliable results
        """)
    
    with st.expander("🎯 Perfect For", expanded=False):
        st.markdown("""
        - **E-commerce stores** needing product photography
        - **Social media managers** creating engaging content  
        - **Marketing teams** producing campaign visuals
        - **Small businesses** without professional photo budgets
        - **Designers** exploring creative concepts
        """)
    
    with st.expander("⚡ AI Technology", expanded=False):
        st.markdown("""
        - **Google Gemini 2.5 Flash**: Intelligent prompt enhancement
        - **Gemini 2.5 Flash Image Preview**: High-quality mockup generation
        - **LangGraph**: Multi-stage AI workflow orchestration
        - **StateGraph**: Reliable data flow management
        """)

st.markdown("### 🚀 Get Started")

mockup_styles = {
    # Classic E-commerce
    "Studio White": "Place the product on a clean white background with soft shadows, professional e-commerce style.",
    "Gradient Studio": "Place the product on a smooth gradient background with balanced lighting, suitable for online shops.",
    "Shadow Box": "Show the product on a reflective surface with dramatic lighting and soft shadows, premium product photography style.",

    # Lifestyle / Social Media
    "Lifestyle Outdoor": "Place the product on a wooden café table in natural daylight with a blurred street or park background, photorealistic style.",
    "Social Media Flatlay": "Arrange the product flat on a textured surface with trendy props like plants, sunglasses, or books, Instagram-ready style.",
    "Minimalist Aesthetic": "Center the product on a pastel background with soft shadows, clean and minimal studio aesthetic.",
    "Desk Setup": "Place the product on a desk setup alongside a laptop, coffee mug, and notepad, work-from-home vibe.",

    # On-Model (Hands & Body Only)
    "In-Hand Showcase": "Show the product being held naturally in a model's hand, with only the hand visible and a neutral background, photorealistic.",
    "Casual Hold": "Show the product in a model's hand or on their lap, cropped at shoulders to avoid face, with casual clothing in an urban setting.",
    "Over-the-Shoulder": "Display the product being carried on a model's shoulder or back, only torso and body visible, no face shown.",
    "Table Interaction": "Show the product on a table with a model's hands gently interacting with it, neutral indoor background.",
    "Unboxing Style": "Show a pair of hands unboxing or opening the product on a neutral background, e-commerce promotional style.",

    # Creative / Branding
    "Magazine Ad": "Place the product on a glossy magazine page layout with styled typography and soft studio lighting.",
    "Splash Effect": "Show the product surrounded by dynamic splashes of water, paint, or abstract effects, high-energy marketing style.",
    "Brand Palette Match": "Blend the product with a background that matches the brand's uploaded colors, clean and modern aesthetic.",
    "Seasonal Theme": "Display the product in a seasonal setup, such as flowers for spring, beach sand for summer, or lights for festive occasions.",

    # Advanced / Premium
    "Luxury Display": "Show the product on a marble or glass surface with dramatic lighting and premium aesthetic.",
    "Retail Shelf Mockup": "Place the product on a store shelf with other items blurred in the background, supermarket-style.",
    "Packaging Spotlight": "Highlight the product packaging under a spotlight with dramatic shadows, studio photography style.",
    "360 Showcase": "Arrange the product in multiple angles (front, side, back) within one frame, clean background for catalog mockup."
}

selected_style = st.selectbox(
    "Select a mockup style:",
    options=list(mockup_styles.keys())
)

if selected_style:
    st.info(f"Style Description: {mockup_styles[selected_style]}")

uploaded_files = st.file_uploader(
    "Upload your product images",
    type=["jpg", "jpeg", "png", "bmp", "tiff"],
    accept_multiple_files=True
)

if uploaded_files and selected_style:
    st.subheader("Uploaded Images")
    cols = st.columns(len(uploaded_files))
    for i, uploaded_file in enumerate(uploaded_files):
        image = Image.open(uploaded_file)
        with cols[i]:
            with st.popover(f"📷 Image {i+1}"):
                st.image(image, caption=uploaded_file.name, width='stretch')
            st.image(image, caption=f"Image {i+1}: {uploaded_file.name}", width=150)
    
    if st.button("Generate Mockups", use_container_width=True):
        with st.spinner("Generating mockups..."):
            try:
                client = genai.Client()
                
                # Create prompt based on selected style
                style_description = mockup_styles[selected_style]
                prompt = f"Generate 3-4 different mockup images applying this style: {style_description}. Use the uploaded product images to create professional mockups."
                
                images = []
                for uploaded_file in uploaded_files:
                    image = Image.open(uploaded_file)
                    images.append(image)
                
                agent_response = mockup_agent.invoke(
                    {
                        'images': images,
                        "mockup_style" : style_description
                    }
                )
                response = agent_response['response']

                st.subheader("Generated Mockups")

                i = 1
                for part in response.candidates[0].content.parts:
                    if part.text is not None:
                        st.write(part.text)
                    elif part.inline_data is not None:
                        image = Image.open(BytesIO(part.inline_data.data))   
                        st.image(image, caption=f"Generated Mockup {i}", width='stretch')
                        i += 1
                
            except Exception as e:
                st.error(f"Error generating mockups: {str(e)}")
                
elif uploaded_files:
    st.warning("Please select a mockup style to proceed.")
elif selected_style:
    st.info("Please upload images to generate mockups.")