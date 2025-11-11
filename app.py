import google.generativeai as genai

genai.configure(api_key="AIzaSyCM23CEpl0HLGpMw-MtyHZxDSzlTSmf0pg")

model = genai.GenerativeModel("models/gemma-3n-e2b-it")
response = model.generate_content("situation politique actuelle au Cameroun par rapport au election presidentiel")
print(response.text)
