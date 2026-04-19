import streamlit as st
import os
from dotenv import load_dotenv
from video_processor import download_video, create_short
from openai import OpenAI

load_dotenv()

# Check for API Key
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    st.error("⚠️ Please add your OPENAI_API_KEY in the .env file!")
    st.stop()

client = OpenAI(api_key=api_key)

st.set_page_config(page_title="AI Shorts Generator", layout="centered")
st.title("🎬 Auto Shorts Generator")
st.markdown("Paste a YouTube link to generate a viral Short.")

url = st.text_input("YouTube URL", placeholder="https://www.youtube.com/watch?v=...")

if st.button("Generate Short"):
    if not url:
        st.error("Please enter a URL")
    else:
        try:
            # 1. Download
            with st.status("Downloading video...", expanded=True) as status:
                video_path = download_video(url)
                status.update(label="Download Complete!", state="complete")

            # 2. Edit
            with st.status("Editing & Resizing...", expanded=True) as status:
                short_path = create_short(video_path)
                status.update(label="Editing Complete!", state="complete")

            # 3. Show Video
            st.video(short_path)

            # 4. Generate SEO
            with st.spinner("Generating SEO Tags..."):
                prompt = f"Write a viral title and 3 hashtags for a short video about: {os.path.basename(video_path)}"
                response = client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[{"role": "user", "content": prompt}]
                )
                seo_text = response.choices[0].message.content

            st.subheader("📝 Copy this for YouTube:")
            st.code(seo_text)

            # 5. Download Button
            with open(short_path, "rb") as f:
                st.download_button("⬇️ Download Video", f, file_name=os.path.basename(short_path))

        except Exception as e:
            st.error(f"Error: {str(e)}")