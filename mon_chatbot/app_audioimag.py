import chainlit as cl
import google.generativeai as genai
import mimetypes

# --- Configuration de l'API ---
genai.configure(api_key="AIzaSyD4uUdHkAeHUlMdzAkQWLWg5XGgDW10kBk")
model = genai.GenerativeModel("gemini-2.0-flash-exp")

# --- Étape 1 : Téléversement du fichier ---
@cl.on_chat_start
async def on_chat_start():
    file_input = cl.AskFileMessage(
        content="📎 Télécharge un fichier (image ou audio)",
        accept=["image/*", "audio/mpeg", "audio/wav"],  # ✅ accepte images + mp3/wav
        max_size_mb=20,
    )

    files = None
    while files is None:
        files = await file_input.send()

    file_input.content = ""
    await file_input.update()

    uploaded_file = files[0]
    file_path = uploaded_file.path
    file_type, _ = mimetypes.guess_type(file_path)

    cl.user_session.set("uploaded_file", file_path)
    cl.user_session.set("file_type", file_type)

    elements = []

    # --- Affichage selon le type ---
    if file_type and file_type.startswith("image/"):
        elements.append(cl.Image(name=uploaded_file.name, display="inline", path=file_path))
    elif file_type and file_type.startswith("audio/"):
        elements.append(cl.Audio(name=uploaded_file.name, display="inline", path=file_path))

    await cl.Message(
        content=f"✅ `{uploaded_file.name}` téléchargé ! Tu peux maintenant poser une question sur ce fichier 🎯",
        elements=elements,
    ).send()

# --- Étape 2 : Analyse du fichier avec Gemini ---
@cl.on_message
async def on_message(message: cl.Message):
    msg = cl.Message(content="Analyse en cours... ⏳")
    await msg.send()

    file_path = cl.user_session.get("uploaded_file")
    file_type = cl.user_session.get("file_type")

    if not file_path:
        msg.content = "⚠️ Télécharge d'abord une image ou un fichier audio avant de poser une question."
        await msg.update()
        return

    # Upload du fichier à Gemini
    uploaded = genai.upload_file(path=file_path)

    try:
        response = model.generate_content([
            {"role": "user", "parts": [message.content, uploaded]}
        ])

        msg.content = response.text
        await msg.update()

    except Exception as e:
        msg.content = f"⚠️ Erreur lors de l'analyse : {e}"
        await msg.update()
