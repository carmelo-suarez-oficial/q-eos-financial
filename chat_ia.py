import os
from dotenv import load_dotenv
from openai import OpenAI

# Cargar la clave secreta
load_dotenv()
api_key = os.getenv("DEEPSEEK_API_KEY")

if not api_key:
    print("❌ Error: No se encontró la clave en el archivo .env")
    exit()

# Configurar el cliente para DeepSeek
client = OpenAI(api_key=api_key, base_url="https://api.deepseek.com")

print("🤖 Asistente DeepSeek conectado. Escribe 'salir' para terminar.\n")

while True:
    pregunta = input("\nTú: ")
    if pregunta.lower() == 'salir':
        break
        
    print("DeepSeek está pensando...")
    try:
        response = client.chat.completions.create(
            model="deepseek-coder", # Modelo ideal para programar
            messages=[
                {"role": "system", "content": "Eres un asistente experto en Python y Streamlit, ayudando a desarrollar el proyecto Q-EOS Financial Management."},
                {"role": "user", "content": pregunta}
            ]
        )
        print(f"\nDeepSeek: {response.choices[0].message.content}")
    except Exception as e:
        print(f"❌ Error de conexión: {e}")