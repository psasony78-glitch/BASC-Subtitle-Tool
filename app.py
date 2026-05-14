import streamlit as st
import google.generativeai as genai
import os
import datetime

# --- CONFIGURATION ---
st.set_page_config(page_title="B.A.S.C Subtitle Tool", layout="wide")
st.title("🎬 B.A.S.C Auto Subtitle Generator")

api_key = st.sidebar.text_input("Gemini API Key", type="password")

if api_key:
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-3.1-flash-lite')

    uploaded_file = st.file_uploader("Video တင်ပါ (နာရီဝက်အထိ ရပါသည်)", type=['mp4', 'mkv', 'mov'])

    if uploaded_file:
        # Video ကို ယာယီသိမ်းခြင်း
        with open("temp_video.mp4", "wb") as f:
            f.write(uploaded_file.getbuffer())
        
        st.video(uploaded_file)

        if st.button("Subtitle ထုတ်မယ်"):
            with st.spinner("AI က Video ကို ကြည့်ပြီး စာတန်းထိုးနေပါသည်..."):
                # Gemini ဆီ Video ပို့ခြင်း
                video_file = genai.upload_file(path="temp_video.mp4")
                
                # Prompt (ညီလေးလိုချင်တဲ့ အချိန်မှန် စာသားမှန်)
                prompt = """
                Generate a professional SRT file for this video.
                1. Transcribe the original language accurately.
                2. Timestamps must be perfectly synced with the audio.
                3. Break long sentences into two lines.
                4. Output ONLY the SRT content.
                """
                
                response = model.generate_content([prompt, video_file])
                
                # SRT ဖိုင်အဖြစ် ပြသခြင်းနှင့် Download ပေးခြင်း
                srt_content = response.text
                st.text_area("Generated SRT Content", srt_content, height=300)
                
                st.download_button(
                    label="SRT ဖိုင်ကို Download လုပ်ရန်",
                    data=srt_content,
                    file_name=f"{uploaded_file.name}.srt",
                    mime="text/plain"
                )