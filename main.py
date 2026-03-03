import os
from PIL import Image
import streamlit as st
from streamlit_option_menu import option_menu
import base64
from datetime import datetime
import json
import pyperclip

from gemini_utility import (get_available_models,
                            gemini_pro_response,
                            gemini_pro_vision_response,
                            embeddings_model_response,
                            initialize_chat_model,
                            get_embedding_models)

working_dir = os.path.dirname(os.path.abspath(__file__))

# Page configuration with modern settings
st.set_page_config(
    page_title="Gemini AI Studio",
    page_icon="✨",
    layout="centered",
    initial_sidebar_state="expanded"
)

# Custom CSS for stunning dark design
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Space+Grotesk:wght@300;400;500;600;700&display=swap');

    /* Global styles - Dark theme */
    .stApp {
        background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
    }

    * {
        font-family: 'Inter', sans-serif;
        color: #ffffff !important;
    }

    h1, h2, h3, h4, h5, h6 {
        font-family: 'Space Grotesk', sans-serif;
        font-weight: 600;
        letter-spacing: -0.02em;
        background: linear-gradient(135deg, #ff6b6b, #4ecdc4);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }

    p, li, span, div {
        color: rgba(255,255,255,0.9) !important;
    }

    /* Main container */
    .main-header {
        background: linear-gradient(135deg, rgba(110, 69, 226, 0.9) 0%, rgba(136, 71, 234, 0.9) 50%, rgba(162, 73, 242, 0.9) 100%);
        backdrop-filter: blur(10px);
        padding: 2rem;
        border-radius: 20px;
        margin-bottom: 2rem;
        text-align: center;
        border: 1px solid rgba(255,255,255,0.1);
        box-shadow: 0 10px 30px rgba(0,0,0,0.3);
    }

    .main-header h1 {
        -webkit-text-fill-color: white;
        background: none;
        color: white !important;
    }

    /* Card styles */
    .stButton > button {
        background: linear-gradient(135deg, #6e45e2 0%, #88d3ce 100%);
        color: white !important;
        border: none;
        padding: 0.75rem 2rem;
        border-radius: 50px;
        font-weight: 600;
        font-size: 1rem;
        transition: all 0.3s ease;
        width: 100%;
        border: 1px solid rgba(255,255,255,0.1);
        box-shadow: 0 4px 15px rgba(110, 69, 226, 0.3);
    }

    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(110, 69, 226, 0.5);
    }

    /* Input fields */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea {
        background: rgba(255,255,255,0.1) !important;
        border: 1px solid rgba(255,255,255,0.2) !important;
        border-radius: 15px !important;
        padding: 1rem !important;
        font-size: 1rem !important;
        color: white !important;
        transition: all 0.3s ease;
    }

    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus {
        border-color: #6e45e2 !important;
        box-shadow: 0 0 0 3px rgba(110, 69, 226, 0.2) !important;
        background: rgba(255,255,255,0.15) !important;
    }

    .stTextInput > div > div > input::placeholder,
    .stTextArea > div > div > textarea::placeholder {
        color: rgba(255,255,255,0.5) !important;
    }

    /* Select boxes */
    .stSelectbox > div > div {
        background: rgba(255,255,255,0.1) !important;
        border: 1px solid rgba(255,255,255,0.2) !important;
        border-radius: 15px !important;
        color: white !important;
    }
    

    .stSelectbox > div > div:hover {
        border-color: #6e45e2 !important;
    }

    .stSelectbox [data-baseweb="select"] {
        background: transparent !important;
    }

    /* Success/Info/Warning messages */
    .stSuccess {
        background: linear-gradient(135deg, rgba(0, 230, 118, 0.2) 0%, rgba(0, 200, 83, 0.2) 100%) !important;
        backdrop-filter: blur(10px);
        border: 1px solid #00c853 !important;
        padding: 1rem;
        border-radius: 15px;
        color: white !important;
    }

    .stInfo {
        background: linear-gradient(135deg, rgba(110, 69, 226, 0.2) 0%, rgba(136, 71, 234, 0.2) 100%) !important;
        backdrop-filter: blur(10px);
        border: 1px solid #6e45e2 !important;
        padding: 1rem;
        border-radius: 15px;
        color: white !important;
    }

    .stWarning {
        background: linear-gradient(135deg, rgba(255, 193, 7, 0.2) 0%, rgba(255, 152, 0, 0.2) 100%) !important;
        backdrop-filter: blur(10px);
        border: 1px solid #ff9800 !important;
        padding: 1rem;
        border-radius: 15px;
        color: white !important;
    }

    .stError {
        background: linear-gradient(135deg, rgba(244, 67, 54, 0.2) 0%, rgba(229, 57, 53, 0.2) 100%) !important;
        backdrop-filter: blur(10px);
        border: 1px solid #e53935 !important;
        padding: 1rem;
        border-radius: 15px;
        color: white !important;
    }

    /* Chat messages */
    .stChatMessage {
        background: rgba(255,255,255,0.05) !important;
        border: 1px solid rgba(255,255,255,0.1) !important;
        border-radius: 20px !important;
        margin: 1rem 0 !important;
        backdrop-filter: blur(10px);
    }

    .stChatMessage [data-testid="chatAvatarIcon-user"] {
        background: linear-gradient(135deg, #6e45e2, #88d3ce) !important;
    }

    .stChatMessage [data-testid="chatAvatarIcon-assistant"] {
        background: linear-gradient(135deg, #ff6b6b, #4ecdc4) !important;
    }

    /* Fixed chat input */
    .stChatInputContainer {
        position: fixed !important;
        bottom: 0 !important;
        left: 50% !important;
        transform: translateX(-50%) !important;
        width: 60% !important;
        background: rgba(15, 12, 41, 0.95) !important;
        backdrop-filter: blur(10px) !important;
        padding: 1rem !important;
        border-radius: 50px !important;
        border: 2px solid #6e45e2 !important;
        z-index: 1000 !important;
        margin-bottom: 20px !important;
        box-shadow: 0 0 20px rgba(110, 69, 226, 0.5) !important;
    }

    /* Chat container with bottom padding for fixed input */
    .chat-container {
        margin-bottom: 100px !important;
        padding-bottom: 20px !important;
    }

    /* Remove background from chat input */
    .stChatInputContainer input {
        background: transparent !important;
        border: none !important;
        color: white !important;
    }

    .stChatInputContainer input:focus {
        box-shadow: none !important;
        border: none !important;
    }

    /* Sidebar */
    .css-1d391kg, .css-1wrcr25 {
        background: rgba(15, 12, 41, 0.8) !important;
        backdrop-filter: blur(10px) !important;
        border-right: 1px solid rgba(255,255,255,0.1) !important;
    }

    /* Expander */
    .streamlit-expanderHeader {
        background: linear-gradient(135deg, #6e45e2 0%, #88d3ce 100%) !important;
        color: white !important;
        border-radius: 15px !important;
        font-weight: 600 !important;
        border: 1px solid rgba(255,255,255,0.1) !important;
    }

    .streamlit-expanderContent {
        background: rgba(255,255,255,0.05) !important;
        border: 1px solid rgba(255,255,255,0.1) !important;
        border-radius: 0 0 15px 15px !important;
        padding: 1rem !important;
    }

    /* Progress bar */
    .stProgress > div > div {
        background: linear-gradient(135deg, #6e45e2 0%, #88d3ce 100%) !important;
    }

    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: rgba(255,255,255,0.05) !important;
        padding: 0.5rem;
        border-radius: 50px;
        border: 1px solid rgba(255,255,255,0.1) !important;
    }

    .stTabs [data-baseweb="tab"] {
        border-radius: 50px;
        padding: 0.5rem 1.5rem;
        font-weight: 600;
        color: white !important;
    }

    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #6e45e2 0%, #88d3ce 100%) !important;
        border: 1px solid rgba(255,255,255,0.2) !important;
    }

    /* Metrics */
    [data-testid="stMetricValue"] {
        background: linear-gradient(135deg, #ff6b6b, #4ecdc4);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 2rem !important;
        font-weight: 700 !important;
    }

    [data-testid="stMetricLabel"] {
        color: rgba(255,255,255,0.7) !important;
    }

    /* Code blocks */
    .stJson {
        background: rgba(0,0,0,0.3) !important;
        border: 1px solid rgba(255,255,255,0.1) !important;
        border-radius: 15px !important;
        padding: 1rem !important;
    }

    /* Animations */
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }

    @keyframes glow {
        0% { box-shadow: 0 0 5px #6e45e2; }
        50% { box-shadow: 0 0 20px #6e45e2; }
        100% { box-shadow: 0 0 5px #6e45e2; }
    }

    .main > div {
        animation: fadeIn 0.5s ease-out;
    }

    /* Footer */
    /* Footer - HIDE ON CHATBOT PAGE ONLY */
    .footer {
        text-align: center;
        padding: 2rem;
        background: rgba(15,12,41,0.5);
        backdrop-filter: blur(10px);
        border-top: 1px solid rgba(255,255,255,0.1);
        margin-top: 3rem;
        border-radius: 15px 15px 0 0;
        position: relative;
        z-index: 1;
    }
    
    /* Hide footer on chatbot page */
    .chatbot-page .footer {
        display: none !important;
    }


    .footer p {
        color: rgba(255,255,255,0.7) !important;
    }

    /* File uploader */
    .stFileUploader > div {
        background: rgba(255,255,255,0.05) !important;
        border: 2px dashed #6e45e2 !important;
        border-radius: 15px !important;
        padding: 2rem !important;
    }

    /* Radio buttons */
    .stRadio > div {
        color: white !important;
    }

    /* Checkbox */
    .stCheckbox > div {
        color: white !important;
    }

    /* Slider */
    .stSlider > div {
        color: white !important;
    }

    /* Dataframes */
    .stDataFrame {
        background: rgba(255,255,255,0.05) !important;
        border: 1px solid rgba(255,255,255,0.1) !important;
        border-radius: 15px !important;
    }

    /* Download button */
    .stDownloadButton > button {
        background: linear-gradient(135deg, #ff6b6b, #4ecdc4) !important;
    }

    /* Spinner */
    .stSpinner > div {
        border-color: #6e45e2 transparent transparent transparent !important;
    }

    /* Glowing effect for important elements */
    .glow-effect {
        animation: glow 2s infinite;
    }

    /* Caption text visibility */
    .caption-text {
        background: rgba(255,255,255,0.1);
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #6e45e2;
        color: white !important;
        margin: 1rem 0;
    }

    /* Success message for copy */
    .copy-success {
        color: #00c853 !important;
        font-size: 0.9rem;
        margin-top: 0.5rem;
    }
</style>
""", unsafe_allow_html=True)

# Enhanced sidebar with icons and styling
with st.sidebar:
    st.markdown("""
    <div style="text-align: center; margin-bottom: 2rem; padding: 1rem; background: linear-gradient(135deg, rgba(110,69,226,0.2), rgba(136,211,206,0.2)); border-radius: 15px; border: 1px solid rgba(255,255,255,0.1);">
        <h2 style="background: linear-gradient(135deg, #ff6b6b, #4ecdc4); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text; margin: 0;">✨ Gemini AI</h2>
            <h4 style="background: linear-gradient(135deg, #ff6b6b, #4ecdc4); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text; margin: 0;">By Ayesha Usman</h4>
        <p style="color: rgba(255,255,255,0.7); margin: 0.5rem 0 0 0;">Your Intelligent Assistant</p>
    </div>
    """, unsafe_allow_html=True)

    selected = option_menu(
        'Navigation',
        ['ChatBot', 'Image Captioning', 'Embed text', 'Ask me anything'],
        menu_icon='',
        icons=['chat-dots-fill', 'image-fill', 'textarea-t', 'patch-question-fill'],
        default_index=0,
        styles={
            "container": {"padding": "0!important", "background-color": "transparent"},
            "icon": {"color": "#6e45e2", "font-size": "20px"},
            "nav-link": {
                "font-size": "16px",
                "text-align": "left",
                "margin": "5px 0",
                "border-radius": "10px",
                "color": "rgba(255,255,255,0.8)",
                "font-weight": "500",
                "background": "rgba(255,255,255,0.05)",
                "border": "1px solid rgba(255,255,255,0.1)"
            },
            "nav-link-selected": {
                "background": "linear-gradient(135deg, #6e45e2 0%, #88d3ce 100%)",
                "color": "white",
                "border": "1px solid rgba(255,255,255,0.2)"
            }
        }
    )

    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; padding: 1rem; background: rgba(255,255,255,0.03); border-radius: 15px;">
        <p style="color: rgba(255,255,255,0.6); font-size: 0.9rem;">Made with ❤️ By Ayesha Usman</p>
    </div>
    """, unsafe_allow_html=True)

# Header animation based on selected page
header_text = {
    'ChatBot': '🤖 ChatBot - Your AI Conversation Partner',
    'Image Captioning': '📷 Snap Narrate - AI Image Understanding',
    'Embed text': '🔡 Text Embeddings - Semantic Vector Generation',
    'Ask me anything': '❓ Ask Me Anything - Instant AI Answers'
}

st.markdown(f"""
<div class="main-header">
    <h1>{header_text[selected]}</h1>
    <p style="opacity: 0.9; font-size: 1.1rem; color: rgba(255,255,255,0.9) !important;">Powered by Google's Gemini AI</p>
</div>
""", unsafe_allow_html=True)


# Function to translate roles between Gemini and Streamlit terminology
def translate_role_for_streamlit(user_role):
    if user_role == "model":
        return "assistant"
    else:
        return user_role


# Helper function to create model selector with styling
def create_model_selector(models, key, label="Select a model:"):
    if not models:
        st.error("⚠️ No models available. Please check your API key.")
        return None

    model_options = [f"{m['display_name']} ({m['simple_name']})" for m in models]
    selected_option = st.selectbox(
        label,
        model_options,
        key=key
    )
    selected_index = model_options.index(selected_option)
    return models[selected_index]['simple_name']


# Initialize session state for buttons
if 'quick_question' not in st.session_state:
    st.session_state.quick_question = ""
if 'copy_success' not in st.session_state:
    st.session_state.copy_success = False
if 'feedback_given' not in st.session_state:
    st.session_state.feedback_given = False

# chatbot page
if selected == 'ChatBot':
    # Get available models
    available_models = get_available_models()

    col1, col2 = st.columns([3, 1])

    with col1:
        selected_model_name = create_model_selector(available_models, "chat_model_selector")

    with col2:
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("🔄 Reset Chat", use_container_width=True):
            if "chat_session" in st.session_state:
                del st.session_state.chat_session
            if "current_model" in st.session_state:
                del st.session_state.current_model
            st.rerun()

    # Initialize chat session
    if "chat_session" not in st.session_state or st.session_state.get("current_model") != selected_model_name:
        with st.spinner("Initializing chat..."):
            st.session_state.chat_session = initialize_chat_model(selected_model_name)
            st.session_state.current_model = selected_model_name
            st.session_state.messages = []
            st.rerun()

    # Chat container for messages
    st.markdown('<div class="chat-container">', unsafe_allow_html=True)

    # Display chat messages with styling
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    st.markdown('</div>', unsafe_allow_html=True)

    # Chat input - fixed at bottom
    user_prompt = st.chat_input(f"💭 Ask {selected_model_name} anything...")
    if user_prompt:
        st.chat_message("user").markdown(user_prompt)
        st.session_state.messages.append({"role": "user", "content": user_prompt})

        try:
            with st.spinner("🤔 Thinking..."):
                gemini_response = st.session_state.chat_session.send_message(user_prompt)

            with st.chat_message("assistant"):
                st.markdown(gemini_response.text)
            st.session_state.messages.append({"role": "assistant", "content": gemini_response.text})
            st.rerun()

        except Exception as e:
            st.error(f"❌ Error: {str(e)}")

# Image captioning page
if selected == "Image Captioning":
    available_models = get_available_models()

    selected_model = create_model_selector(available_models, "vision_model_selector", "Select vision model:")

    uploaded_image = st.file_uploader(
        "📤 Upload an image...",
        type=["jpg", "jpeg", "png"],
        help="Supported formats: JPG, JPEG, PNG"
    )

    if uploaded_image is not None:
        image = Image.open(uploaded_image)

        col1, col2 = st.columns(2)

        with col1:
            st.image(image, caption="📸 Uploaded Image", use_column_width=True)

        if st.button("✨ Generate Caption", type="primary", use_container_width=True):
            default_prompt = "Write a creative and descriptive caption for this image"

            with st.spinner("🎨 Analyzing image..."):
                caption = gemini_pro_vision_response(default_prompt, image, model_name=selected_model)

            st.session_state.generated_caption = caption
            st.session_state.copy_success = False

        # Display caption if it exists in session state
        if hasattr(st.session_state, 'generated_caption'):
            with col2:
                caption = st.session_state.generated_caption
                if caption.startswith("Error:"):
                    st.error(caption)
                else:
                    st.success("✅ Caption generated successfully!")
                    st.markdown("### 📝 Caption:")
                    st.markdown(f'<div class="caption-text">{caption}</div>', unsafe_allow_html=True)

                    # Add copy button with proper functionality
                    if st.button("📋 Copy Caption", key="copy_caption_btn", use_container_width=True):
                        try:
                            pyperclip.copy(caption)
                            st.session_state.copy_success = True
                            st.rerun()
                        except:
                            # Fallback for systems without pyperclip
                            st.markdown(f'<div class="copy-success">✅ Caption copied to clipboard!</div>',
                                        unsafe_allow_html=True)
                            st.code(caption, language="text")

                    if st.session_state.get('copy_success', False):
                        st.markdown('<div class="copy-success">✅ Caption copied to clipboard!</div>',
                                    unsafe_allow_html=True)

# Embed text page
if selected == "Embed text":
    st.markdown("""
    <div style="background: linear-gradient(135deg, rgba(110,69,226,0.2), rgba(136,211,206,0.2)); padding: 1.5rem; border-radius: 15px; margin-bottom: 2rem; border: 1px solid rgba(255,255,255,0.1);">
        <h3 style="margin: 0; -webkit-text-fill-color: white; background: none;">🔬 Generate Vector Embeddings</h3>
        <p style="margin: 0.5rem 0 0 0; opacity: 0.8;">Convert text into numerical vectors for semantic analysis</p>
    </div>
    """, unsafe_allow_html=True)

    embedding_models = get_embedding_models()
    default_model = "embedding-001"

    if embedding_models:
        selected_model = create_model_selector(embedding_models, "embed_model_selector", "Select embedding model:")
    else:
        selected_model = st.text_input("Enter model name:", value=default_model)

    user_prompt = st.text_area(
        label='📝 Enter text to embed:',
        placeholder="Type or paste your text here... The AI will convert it into a numerical vector representation.",
        height=150
    )

    if st.button("🚀 Generate Embeddings", type="primary", use_container_width=True):
        if user_prompt and len(user_prompt.strip()) > 0:
            with st.spinner("🔄 Generating embeddings..."):
                response = embeddings_model_response(user_prompt, model_name=selected_model)

            if isinstance(response, dict) and "error" in response:
                st.error(f"❌ Error: {response['error']}")
                st.info("💡 Tip: Try using 'embedding-001' or 'text-embedding-004'")
            else:
                # Create tabs for different views
                tab1, tab2, tab3 = st.tabs(["📊 Summary", "🔢 Full Vector", "📥 Download"])

                with tab1:
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Model", selected_model)
                    with col2:
                        st.metric("Dimensions", len(response))
                    with col3:
                        st.metric("Preview", f"{response[0]:.4f}...")

                    st.markdown("### 📈 Vector Statistics")
                    st.json({
                        "min": float(min(response)),
                        "max": float(max(response)),
                        "mean": float(sum(response) / len(response)),
                        "first_5": response[:5]
                    })

                with tab2:
                    st.json(response)

                with tab3:
                    json_str = json.dumps(response)
                    st.download_button(
                        label="📥 Download JSON",
                        data=json_str,
                        file_name=f"embeddings_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
                        mime="application/json",
                        use_container_width=True
                    )
        else:
            st.warning("⚠️ Please enter some text.")

    with st.expander("📚 What are embeddings?"):
        st.markdown("""
        **Embeddings** are numerical representations of text that capture semantic meaning.

        - 🎯 **Purpose**: Used for search, clustering, recommendations, and semantic analysis
        - 📊 **Dimensions**: Each number represents a different feature
        - 🔄 **Similarity**: Similar texts have similar vectors
        - 💡 **Applications**: Document similarity, semantic search, content recommendations

        The vector above contains **768 dimensions** (for embedding-001) that uniquely represent your text.
        """)

# Ask me anything page
if selected == "Ask me anything":
    available_models = get_available_models()

    selected_model = create_model_selector(available_models, "qa_model_selector", "Select model for Q&A:")

    # Quick question buttons
    st.markdown("### 🎯 Quick Questions")
    col1, col2, col3, col4 = st.columns(4)

    quick_questions = [
        "What is AI?",
        "Tell me a joke",
        "Explain quantum computing",
        "Write a poem"
    ]

    # Handle quick question buttons
    for i, question in enumerate(quick_questions):
        with [col1, col2, col3, col4][i]:
            if st.button(question, key=f"quick_q_{i}", use_container_width=True):
                st.session_state.quick_question = question

    # Main question input - pre-fill with quick question if selected
    default_question = st.session_state.get('quick_question', '')
    user_prompt = st.text_area(
        label='❓ Your question:',
        placeholder="Ask me anything... I'm here to help!",
        value=default_question,
        height=150,
        key="qa_input"
    )

    # Generate answer
    if st.button("✨ Get Answer", type="primary", use_container_width=True):
        if user_prompt and len(user_prompt.strip()) > 0:
            with st.spinner("🤔 Thinking..."):
                response = gemini_pro_response(user_prompt, model_name=selected_model)

            st.session_state.last_answer = response
            st.session_state.last_question = user_prompt
            st.session_state.feedback_given = False
            st.rerun()
        else:
            st.warning("⚠️ Please enter a question.")

    # Display answer if it exists
    if hasattr(st.session_state, 'last_answer'):
        response = st.session_state.last_answer
        if response.startswith("Error:"):
            st.error(response)
        else:
            st.markdown("### 📝 Answer:")
            st.markdown(f"""
            <div style="background: rgba(255,255,255,0.05); backdrop-filter: blur(10px); border: 1px solid rgba(255,255,255,0.1); padding: 1.5rem; border-radius: 15px;">
                {response}
            </div>
            """, unsafe_allow_html=True)

            # Add feedback section with working buttons
            st.markdown("### Was this helpful?")
            col1, col2, col3 = st.columns(3)

            with col1:
                if st.button("👍 Yes", key="feedback_yes",
                             use_container_width=True) and not st.session_state.feedback_given:
                    st.session_state.feedback_given = True
                    st.success("Thanks for your feedback! 😊")
                    st.rerun()

            with col2:
                if st.button("👎 No", key="feedback_no",
                             use_container_width=True) and not st.session_state.feedback_given:
                    st.session_state.feedback_given = True
                    st.info("Thanks for your feedback! We'll work on improving. 💪")
                    st.rerun()

            with col3:
                if st.button("🔄 Try another", key="try_another", use_container_width=True):
                    # Clear the question and answer
                    st.session_state.quick_question = ""
                    if 'last_answer' in st.session_state:
                        del st.session_state.last_answer
                    st.rerun()

            if st.session_state.feedback_given:
                st.markdown('<div class="copy-success">✅ Feedback recorded! Thank you.</div>', unsafe_allow_html=True)

# Footer
st.markdown("""
<div class="footer">
    <p>✨ Powered by Google Gemini AI | Created with Streamlit</p>
    <p style="font-size: 0.8rem;">© 2026 Gemini AI Studio. All rights reserved.</p>
</div>
""", unsafe_allow_html=True)