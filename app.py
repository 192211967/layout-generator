import streamlit as st
import google.generativeai as genai
import streamlit.components.v1 as components

# 1. Page Configuration (This creates the Dashboard look)
st.set_page_config(page_title="LayoutGenius", layout="wide", page_icon="🎨")

# 2. Custom CSS for Dark Theme & Styling
st.markdown("""
<style>
    /* Make the whole app dark and clean */
    .stApp {
        background-color: #0E1117;
        color: white;
    }
    .stTextInput>div>div>input, .stTextArea>div>div>textarea {
        background-color: #262730;
        color: white;
    }
    .stButton>button {
        width: 100%;
        background-color: #7F7FD5;
        color: white;
        border: none;
        padding: 10px;
        border-radius: 5px;
    }
    .stButton>button:hover {
        background-color: #6C63FF;
    }
</style>
""", unsafe_allow_html=True)

# 3. Secure API Key Setup
try:
    api_key = st.secrets["AIzaSyCaA5zhw9mZ1zta9bV9VkCogpB7cczfi_8"] # Reads from Streamlit Secrets
    genai.configure(api_key=api_key)
    # CORRECT MODEL VERSION:
    model = genai.GenerativeModel('gemini-2.5-flash') 
except:
    st.error("🚨 API Key missing! Please set it in Streamlit Secrets.")
    st.stop()

# --- APP LAYOUT ---
st.title("LayoutGenius")
st.caption("AI-Powered UI Generator")

# Split screen: Left for Controls, Right for Preview
col1, col2 = st.columns([1, 2])

# --- LEFT COLUMN (Inputs) ---
with col1:
    st.header("Create")
    prompt = st.text_area("Describe your website:", height=200, 
        placeholder="Example: A dark-themed portfolio for a photographer with a photo grid and contact form.")
    
    generate_btn = st.button("🚀 Generate Layout")

# --- LOGIC ---
if "generated_code" not in st.session_state:
    st.session_state.generated_code = ""

if generate_btn and prompt:
    with col1:
        with st.spinner("Generating code..."):
            try:
                system_instruction = f"""
                You are an expert Frontend Developer. 
                Create a single HTML file with embedded CSS for: "{prompt}".
                - Use modern CSS (Flexbox/Grid).
                - Make it responsive and professional.
                - Do NOT include markdown backticks. Return raw HTML.
                """
                
                response = model.generate_content(system_instruction)
                # Clean up the code
                clean_code = response.text.replace("```html", "").replace("```", "")
                st.session_state.generated_code = clean_code
            except Exception as e:
                st.error(f"Error: {e}")

# --- RIGHT COLUMN (Preview) ---
with col2:
    st.header("Preview")
    if st.session_state.generated_code:
        # Show the website
        components.html(st.session_state.generated_code, height=700, scrolling=True)
        
        # Show the "Download" button
        st.download_button(
            label="📥 Download HTML",
            data=st.session_state.generated_code,
            file_name="layout.html",
            mime="text/html"
        )
    else:
        # Empty state message
        st.info("👈 Enter a prompt on the left to start.")
