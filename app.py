import streamlit as st
import os, asyncio, tempfile, textwrap
from PIL import Image, ImageDraw, ImageFont
import numpy as np

st.set_page_config(page_title="Sanatan Divine Video Engine")
st.title("🕉️ SANATAN DIVINE VIDEO ENGINE")
st.write("1. अपनी पूरी हिंदी स्क्रिप्ट डालें")

script = st.text_area("यहाँ पूरी कहानी / script paste करें", height=200)
voice = st.selectbox("Voice", ["Hindi - Female", "Hindi - Male"])
speed = st.slider("Video Speed", 0.5, 1.5, 1.0)
quality = st.selectbox("Quality", ["720p", "1080p"])

if st.button("🎬 VIDEO BANAO"):
    if not script.strip():
        st.warning("Pehle script daalo bhai!")
    else:
        with st.spinner("Video ban raha hai..."):
            if voice == "Hindi - Male":
                voice_name = "hi-IN-MadhurNeural"
            else:
                voice_name = "hi-IN-SwaraNeural"
            
            async def make_audio():
                import edge_tts
                rate = f"+{int((speed-1)*100)}%" if speed>=1 else f"{int((speed-1)*100)}%"
                communicate = edge_tts.Communicate(script, voice_name, rate=rate)
                tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
                await communicate.save(tmp.name)
                return tmp.name
            
            audio_path = asyncio.run(make_audio())
            
            # Simple background image
            W, H = (1280, 720) if quality=="720p" else (1920, 1080)
            img = Image.new("RGB", (W, H), (20, 10, 40))
            d = ImageDraw.Draw(img)
            d.ellipse([W//2-150, 100, W//2+150, 400], fill=(255, 180, 0))
            try:
                font = ImageFont.truetype("DejaVuSans.ttf", 60)
            except:
                font = ImageFont.load_default()
            wrapped = textwrap.fill(script[:150], width=30)
            d.text((80, 450), wrapped, fill=(255,255,255), font=font)
            img_path = tempfile.NamedTemporaryFile(delete=False, suffix=".png").name
            img.save(img_path)
            
            # Video banao
            from moviepy import ImageClip, AudioFileClip
            audio = AudioFileClip(audio_path)
            clip = ImageClip(img_path, duration=audio.duration)
            clip = clip.with_audio(audio)
            out = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4").name
            clip.write_videofile(out, fps=24, codec="libx264", audio_codec="aac", logger=None)
            
            st.success("Ho gaya! Ab Male me ladke ki awaaz aayegi.")
            st.video(out)
            st.download_button("Video Download Karo", open(out,"rb").read(), file_name="video.mp4")
