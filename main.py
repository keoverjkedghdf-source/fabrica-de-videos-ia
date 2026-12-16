import streamlit as st
from gtts import gTTS
from moviepy import ImageClip, AudioFileClip
from PIL import Image, ImageOps
import tempfile
import numpy as np
import os

st.set_page_config(
    page_title="Mi fábrica de videos IA",
    page_icon="🎬"
)

st.title("🎬 Mi fábrica de videos IA")
st.write("¡Crea tus propios videos!")

texto = st.text_area(
    "¿Qué quieres que diga tu video?",
    placeholder="Escribe aquí tu texto..."
)

imagen = st.file_uploader(
    "Sube una imagen para tu video",
    type=["png", "jpg", "jpeg"]
)

if st.button("✨ GENERAR MI VIDEO"):
    if not texto.strip():
        st.error("Primero escribe un texto.")
    elif imagen is None:
        st.error("Sube una imagen para continuar.")
    else:
        try:
            with st.spinner("Creando tu video..."):
                voz = gTTS(text=texto, lang="es")

                with tempfile.TemporaryDirectory() as carpeta:
                    audio_path = os.path.join(carpeta, "voz.mp3")
                    video_path = os.path.join(carpeta, "video.mp4")
                    imagen_path = os.path.join(carpeta, "fondo.jpg")

                    voz.save(audio_path)

                    foto = Image.open(imagen)
                    foto = ImageOps.fit(foto.convert("RGB"), (1080, 1920))
                    foto.save(imagen_path)

                    audio = AudioFileClip(audio_path)

                    clip = (
                        ImageClip(imagen_path)
                        .with_duration(audio.duration)
                        .with_audio(audio)
                    )

                    clip.write_videofile(
                        video_path,
                        fps=24,
                        codec="libx264",
                        audio_codec="aac",
                        logger=None
                    )

                    st.success("¡Tu video está terminado!")

                    with open(video_path, "rb") as archivo:
                        st.video(archivo.read())

                    with open(video_path, "rb") as archivo:
                        st.download_button(
                            "⬇️ Descargar mi video",
                            archivo,
                            file_name="mi_video.mp4",
                            mime="video/mp4"
                        )

                    clip.close()
                    audio.close()

        except Exception as error:
            st.error(f"No se pudo crear el video: {error}")
