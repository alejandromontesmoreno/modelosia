import google.generativeai as genai
import os
from dotenv import load_dotenv # <--- 1. Importar la librería

# --- Cargar variables de entorno desde el archivo .env ---
load_dotenv() # <--- 2. Cargar el archivo .env al inicio del script

# --- Configuración Inicial ---
# os.getenv ahora leerá la variable cargada desde tu archivo .env
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("Error: La clave API de Gemini no fue encontrada.")
    print("Asegúrate de tener un archivo .env con la variable 'GEMINI_API_KEY'")
    exit()

genai.configure(api_key=api_key)

# --- Creación del Modelo ---
# Se define la instrucción del sistema directamente en el modelo.
model = genai.GenerativeModel(
    'gemini-1.5-flash',
    system_instruction="Eres un asistente útil y amigable."
)

# Iniciar una sesión de chat que mantendrá el historial automáticamente.
chat = model.start_chat(history=[])

print("Chatbot de Gemini iniciado. Escribe 'salir' para terminar la conversación.\n")
while True:
    pregunta = input("Tú: ")

    if pregunta.lower() == 'salir':
        print("Chatbot terminado.")
        break
    
    # --- Llamada a la API de Gemini ---
    # Simplemente envía el mensaje. El objeto 'chat' gestiona el historial.
    respuesta = chat.send_message(pregunta)
    
    # --- Obtener y mostrar la respuesta ---
    respuesta_chatbot = respuesta.text
    print("Chatbot: " + respuesta_chatbot + "\n")