import google.generativeai as genai

import PIL

genai.configure(api_key="AIzaSyCM23CEpl0HLGpMw-MtyHZxDSzlTSmf0pg")

model = genai.GenerativeModel("gemini-2.5-pro")

img = PIL.Image.open("images/fantasy.jpeg")

response = model.generate_content(["ecrivez une histoire fantastique d'après l'image", img])

print(response.text)

