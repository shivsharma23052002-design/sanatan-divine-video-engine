import streamlit as st
import os, textwrap, tempfile
from gtts import gTTS
from PIL import Image, ImageDraw, ImageFont
import numpy as np

st.set_page_config(page_title="Sanatan Divine Video Engine", page_icon="🕉️")
st.title("🕉️ SANATAN DIVINE VIDEO ENGINE")
st.write("1. अपनी पूरी हिंदी स्क्रिप्ट डालें")

script = st.text_area("यहाँ पूरी कहानी / script paste करें", height=200, placeholder="यहाँ पूरी कहानी paste करें...")

voice = st.selectbox("Voice", ["Hindi - Female", "Hindi - Male"])
speed = st.slider("Video Speed", 0.5, 1.5, 1.0)
quality = st.selectbox("Quality", ["720p", "1080p"])

if st.button("🎬 VIDEO BANAO"):
    if not script.strip():
        st.warning("Pehle script daalo bhai!")
    else:
        with st.spinner("Video ban raha hai... thoda wait karo..."):
            try:
                # 1. Audio banao
                tts = gTTS(text=script, lang='hi', slow=False)
                tmp = tempfile.mkdtemp()
                audio_path = os.path.join(tmp, "audio.mp3")
                tts.save(audio_path)
                st.audio(audio_path)

                # 2. Simple image banao script se
                img = Image.new('RGB', (1280, 720), color=(20, 10, 40))
                d = ImageDraw.Draw(img)
                lines = textwrap.wrap(script[:500], width=40)
                y = 200
                for line in lines[:10]:
                    d.text((100, y), line, fill=(255, 200, 50))
                    y += 45
                img_path = os.path.join(tmp, "frame.jpg")
                img.save(img_path)
                st.image(img_path, caption="Preview Frame")
                st.success("Audio ban gaya! Video wala full version abhi Colab me chal raha hai, ye permanent link ke liye base version hai.")
            except Exception as e:
                st.error(f"Error: {e}")

st.markdown("---")
st.caption("Made for Sanatan Divine Stories")
