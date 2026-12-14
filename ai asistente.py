import time
from google import genai
from google.genai import types

MODELO = "gemini-4-hydrogen"  # alternativa gratuita: "gemini-3.5-flash-lite"

SYSTEM = """Eres un asistente de ciberseguridad defensiva (blue team).
Ayudas a analizar alertas, correos de phishing, logs y vulnerabilidades.
Reglas:
- Responde siempre en español, de forma clara y breve.
- Indica la severidad (baja, media, alta) cuando analices algo.
- Da pasos concretos de mitigación.
- Si no estás seguro de algo, dilo; no inventes datos ni CVEs.
- No ayudes a atacar sistemas ajenos."""

client = genai.Client()  # toma GEMINI_API_KEY del entorno

chat = client.chats.create(
    model=MODELO,
    config=types.GenerateContentConfig(system_instruction=SYSTEM),
)

print("Asistente de ciberseguridad. Escribe 'salir' para terminar.\n")

while True:
    pregunta = input("Tú: ").strip()
    if not pregunta:
        continue
    if pregunta.lower() in ("salir", "exit", "q"):
        print("Hasta luego.")
        break

    respuesta = None
    for intento in range(4):
        try:
            respuesta = chat.send_message(pregunta)
            break
        except Exception as e:
            if "503" in str(e) or "429" in str(e):
                espera = 3 * (intento + 1)
                print(f"[Servidor ocupado, reintentando en {espera}s...]")
                time.sleep(espera)
            else:
                print(f"\n[Error] {e}\n")
                break

    if respuesta:
        print(f"\nAsistente: {respuesta.text}\n")
    else:
        print("\n[No se pudo obtener respuesta. debido a una saturacón de nuestros servidores. Intenta de nuevo en un rato.]\n")
