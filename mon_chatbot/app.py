import google.generativeai as genai

genai.configure(api_key='AIzaSyD4uUdHkAeHUlMdzAkQWLWg5XGgDW10kBk')

model = genai.GenerativeModel('models/gemma-3n-e2b-it')
response = model.generate_content("pourquoi on dit que l'afrique est le berceau de l'humanité")
print(response.text)