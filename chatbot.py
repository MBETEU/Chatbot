import google.generativeai as genai


genai.configure(api_key="AIzaSyCM23CEpl0HLGpMw-MtyHZxDSzlTSmf0pg")

model = genai.GenerativeModel("gemini-2.5-pro")

chat = model.start_chat(history=[])

response = chat.send_message("quelle est la meilleur période pour visité Paris ?")

print(response)

response = chat.send_message("est ce qu'il est nécessaire sur Paris ?")

print(response)

print("_"*40)
print(chat.history)


