import chainlit as cl
import google.generativeai as genai
import mimetypes

genai.configure(api_key="AIzaSyD4uUdHkAeHUlMdzAkQWLWg5XGgDW10kBk")
model = genai.GenerativeModel("gemini-2.0-flash-exp")

@cl.on_chat_start
async def on_chat_start():
    file_input = cl.AskFileMessage(
        content="🎙️ Envoie un fichier audio (ta dictée) ou une image",
        accept=["audio/*", "image/*"],
        max_size_mb=20,
    )

    files = None
    while files is None:
        files = await file_input.send()

    uploaded_file = files[0]
    file_path = uploaded_file.path
    file_type, _ = mimetypes.guess_type(file_path)

    cl.user_session.set("uploaded_file", file_path)
    cl.user_session.set("file_type", file_type)

    elements = []
    if file_type.startswith("audio/"):
        elements.append(cl.Audio(name=uploaded_file.name, display="inline", path=file_path))
    elif file_type.startswith("image/"):
        elements.append(cl.Image(name=uploaded_file.name, display="inline", path=file_path))

    await cl.Message(
        content=f"✅ `{uploaded_file.name}` téléchargé !",
        elements=elements,
    ).send()

@cl.on_message
async def on_message(message: cl.Message):
    msg = cl.Message(content="🎧 Traitement de ta dictée en cours...")
    await msg.send()

    file_path = cl.user_session.get("uploaded_file")
    file_type = cl.user_session.get("file_type")

    if not file_path:
        msg.content = "⚠️ Envoie d'abord un fichier audio avant de dicter ton prompt."
        await msg.update()
        return

    try:
        uploaded = genai.upload_file(path=file_path)

        # Étape 1 : transcription audio -> texte
        transcript_response = model.generate_content(["Transcris ce fichier audio en texte :", uploaded])
        transcript_text = transcript_response.text.strip() if transcript_response.text else ""

        # Étape 2 : envoi du texte comme prompt à Gemini
        response = model.generate_content([f"Voici le texte dicté : {transcript_text}. Réponds comme si c'était un prompt."])

        msg.content = f"🗣️ **Transcription :** {transcript_text}\n\n💬 **Réponse de Gemini :** {response.text}"
        await msg.update()

    except Exception as e:
        msg.content = f"⚠️ Erreur : {e}"
        await msg.update()
