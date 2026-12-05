from dotenv import load_dotenv
from groq import Groq
import os

load_dotenv()
try:
    client = Groq(
            api_key=os.environ["GROQ_API_KEY"]
        )
except Exception as e:
    print("Cle API manquante.", e)
    exit()
messages = [{"role": "system", 
             "content": "Tu es un mentor de programmation. Tu réponds en français, en 3 phrases maximum."
            }]
while True:
    question = input("Posez une question au chatbot : ").strip()
    if question.lower() == "quit":
        break
    if not question:
        continue
    try:
        messages.append({"role":"user","content":question})
        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=messages
        )
        reponse = response.choices[0].message.content
        messages.append({"role":"assistant", "content": reponse})

        print("Bot : ", reponse)
        print("Usage : ", response.usage)
    except Exception as e:
        print(f"Erreur : {e}")
        messages.pop()


