import streamlit as st
import google.generativeai as genai
import streamlit.components.v1 as components

# 1. Page Config
st.set_page_config(page_title="AI Layout Generator", layout="wide")
st.title("🎨 AI Layout Generator")
st.markdown("Describe a website layout, and I will generate the code and preview it.")

# 2. Secure API Key
try:
    api_key = st.secrets["AIzaSyCaA5zhw9mZ1zta9bV9VkCogpB7cczfi_8"]
    genai.configure(api_key=api_key)
except:
    st.error("API Key missing. Please set it in Streamlit Secrets.")
    st.stop()

# 3. Model Setup
model = genai.GenerativeModel('gemini-2.5-flash')

# 4. Input Area
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("Describe your layout")
    prompt = st.text_area("Example: A dark-themed portfolio for a photographer with a gallery grid.", height=150)
    generate_btn = st.button("Generate Layout")

# 5. Logic
if generate_btn and prompt:
    with st.spinner("Generating code..."):
        # We give the AI a strict role to ensure it outputs working code
        system_instruction = f"""
        You are an expert Frontend Developer. 
        Create a single HTML file with embedded CSS for the following request: "{prompt}".
        - Use modern CSS (Flexbox/Grid).
        - Make it responsive and beautiful.
        - Do NOT include markdown backticks (```html). Just return the raw code.
        """
        
        try:
            response = model.generate_content(system_instruction)
            generated_code = response.text.replace("```html", "").replace("```", "") # Cleanup
            
            # Show the Code
            with col1:
                st.subheader("Generated HTML/CSS")
                st.code(generated_code, language='html')
            
            # Show the Preview
            with col2:
                st.subheader("Live Preview")
                # This renders the HTML code inside the app
                components.html(generated_code, height=600, scrolling=True)
                
        except Exception as e:

            st.error(f"An error occurred: {e}")
