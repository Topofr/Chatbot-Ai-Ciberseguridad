# Chatbot-Ai-Ciberseguridad
# Asistente de Ciberseguridad con IA

Chatbot de terminal en Python orientado a **ciberseguridad defensiva (blue team)**. Usa la API de Google Gemini para explicar conceptos, analizar correos de phishing, interpretar alertas y sugerir pasos de mitigación.

## Qué hace

- Responde preguntas de ciberseguridad en español.
- Recuerda el contexto de la conversación.
- Indica la severidad y da pasos concretos de mitigación.
- Reintenta automáticamente cuando el servidor está saturado (errores 503/429).
- Se niega a ayudar con ataques a sistemas ajenos.

## Tecnologías

- Python 3
- Google Gen AI SDK (`google-genai`)
- Gemini API (modelo `gemini-4-hydrogen`, con capa gratuita)

## Instalación

1. Clona el repositorio:

   ```bash
   git clone https://github.com/Topofr/NOMBRE-DEL-REPO.git
   cd NOMBRE-DEL-REPO
   ```

2. Instala la dependencia:

   ```bash
   pip install -U google-genai
   ```

3. Crea una API key gratuita en [Google AI Studio](https://aistudio.google.com) y guárdala como variable de entorno:

   ```powershell
   # Windows (PowerShell)
   $env:GEMINI_API_KEY="tu_clave"

   # Linux / macOS
   export GEMINI_API_KEY="tu_clave"
   ```

> **Nunca** escribas tu API key dentro del código ni la subas a GitHub.

## Uso

```bash
python Chatbot.py
```

Escribe `salir` para terminar.

### Ejemplos de preguntas

- `¿Qué es un ataque de fuerza bruta?`
- `Analiza este correo: "Su cuenta será bloqueada, haga clic aquí http://banc0-seguro.xyz"`
- `Vi 200 intentos de "Failed password for root" en 2 minutos. ¿Qué hago?`

## Estructura

```
.
├── Chatbot.py      # Programa principal
├── README.md
└── .gitignore
```

## Próximas mejoras

- [ ] Analizar archivos de logs (`/archivo mi_log.txt`)
- [ ] Guardar el historial de conversación
- [ ] Respuestas en streaming
- [ ] Consulta de CVEs reales desde la base de datos del NVD

## Limitaciones

Es un proyecto de aprendizaje. Las respuestas del modelo pueden contener errores, así que verifica la información crítica (CVEs, comandos, configuraciones) con fuentes oficiales antes de aplicarla.

## Autor

**Juan Andrés García López**
Estudiante de Ingeniería de Sistemas (UNAD) · [GitHub](https://github.com/Topofr)
