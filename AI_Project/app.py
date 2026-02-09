import streamlit as st
import google.generativeai as genai
from PyPDF2 import PdfReader

# --- 1. CONFIGURATION ---
st.set_page_config(page_title="Smart Study AI", layout="wide")

st.title("🤖 Smart Study Assistant")
st.markdown("### Upload your notes and let AI create the test!")

# --- 2. SIDEBAR (API Key & File Upload) ---
with st.sidebar:
    st.header("⚙️ Settings")
    api_key = st.text_input("Enter your Gemini API Key:", type="password")
    
    st.divider()
    
    uploaded_file = st.file_uploader("Upload a PDF or TXT file", type=["pdf", "txt"])
    
    st.divider()
    
    st.markdown("**How to use:**")
    st.markdown("1. Get a key from Google AI Studio.")
    st.markdown("2. Upload your lecture notes.")
    st.markdown("3. Ask questions or generate a quiz!")

# --- 3. HELPER FUNCTION TO READ FILES ---
def extract_text(file):
    if file is None:
        return ""
    text = ""
    if file.name.endswith(".pdf"):
        pdf_reader = PdfReader(file)
        for page in pdf_reader.pages:
            text += page.extract_text()
    elif file.name.endswith(".txt"):
        text = file.read().decode("utf-8")
    return text

# --- 4. MAIN LOGIC ---
if api_key and uploaded_file:
    # Setup the AI
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-2.5-flash')
    
    # Get text from the file
    doc_text = extract_text(uploaded_file)
    
    # Create two tabs: Chat and Quiz
    tab1, tab2 = st.tabs(["💬 Chat with Notes", "📝 Generate Quiz"])

    # === TAB 1: CHAT ===
    with tab1:
        st.subheader("Ask anything about your document")
        user_question = st.text_input("What do you want to know?")
        
        if st.button("Get Answer"):
            if user_question:
                with st.spinner("AI is thinking..."):
                    prompt = f"Based on the following text, answer the question strictly: \n\nTEXT: {doc_text} \n\nQUESTION: {user_question}"
                    response = model.generate_content(prompt)
                    st.success("Answer:")
                    st.write(response.text)

    # === TAB 2: QUIZ GENERATOR ===
    with tab2:
        st.subheader("Test your knowledge")
        difficulty = st.radio("Select Difficulty Level:", ["Easy", "Medium", "Hard"], horizontal=True)
        
        if st.button("Generate Quiz"):
            with st.spinner(f"Creating {difficulty} questions..."):
                prompt = f"""
                You are a strict teacher. Create a quiz based on the text provided below.
                
                Rules:
                1. Create 3 multiple-choice questions.
                2. Difficulty Level: {difficulty.upper()}.
                3. { 'Focus on basic definitions.' if difficulty == 'Easy' else 'Focus on complex relationships and scenarios.' }
                4. Provide the correct answer at the very end.
                
                TEXT:
                {doc_text}
                """
                
                response = model.generate_content(prompt)
                st.info("Here is your quiz:")
                st.markdown(response.text)

elif not api_key:
    st.warning("⚠️ Please enter your API Key in the sidebar to start.")

elif not uploaded_file:
    st.info("👋 Welcome! Please upload a document to begin.")