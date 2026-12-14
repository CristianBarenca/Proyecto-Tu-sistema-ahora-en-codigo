# Automatización del flujo operativo - Reclutador de Talento de TI.

## Problema
El proceso de reclutamiento de talento de TI requiere una validación manual intensiva que toma 475 minutos por posición, siendo el filtrado de CVs el cuello de botella más grave al consumir 250 minutos (más del 50% del tiempo total). La lectura manual masiva genera fatiga operativa y sesgos cognitivos en los reclutadores, quitándoles tiempo para negociar e interactuar con el talento. Asimismo, las soluciones tradicionales (como RPA o scripts rígidos) son insuficientes porque no logran interpretar el contexto de currículums recibidos en múltiples formatos no estructurados.

## Qué hace el agente
- Filtrado, evaluación y clasificación inicial de CVs (extracción de texto, contraste de requisitos y registro en Google Sheets)
- Resolución de ambigüedades y validación de datos faltantes (ej. expectativa salarial o nivel de inglés no especificados) **(requiere aprobación humana)**
- Avance a entrevista / Agendamiento de screening en Google Calendar (o descarte definitivo del candidato) **(requiere aprobación humana)**

## Qué NO hace
- No toma decisiones finales e irreversibles.
- No realiza entrevistas.
- No negocia condiciones.
- No envía ofertas formales.
- No infiere ni inventa información.

## Instalación (paso a paso)
1. Creamos un entorno de Python: `python -m venv .venv`
2. Activa el entorno: `source .venv/bin/activate` (macOS/Linux) o `.venv\Scripts\activate` (Windows)
3. Clona el repositorio: `git clone https://github.com/CristianBarenca/Proyecto-Tu-sistema-ahora-en-codigo.git`
4. Abrimos el espacio de trabajo: `cd Proyecto-Tu-sistema-ahora-en-codigo`
3. Instalamos las librerias requeridas:`pip install -r requirements.txt`
4. Copia `env_example` a `.env` y pega TU llave de Gemini si tienes una (el archivo `.env` NO se sube: está en `.gitignore`). Para usarlo sin internet, instala Ollama y descarga el modelo con `ollama pull qwen3:1.7b`.
5. **Arranque:** `python src/main.py`

## Servicios externos
| Servicio | Tipo | Para qué |
|---|---|---|
| PyPI (API JSON) | API | Validar si las tecnologías mencionadas en el CV tienen paquetes oficiales y sus versiones. |
| Documentación de LangChain (servidor MCP) | MCP | Verificar mejores prácticas o resolver dudas técnicas de los candidatos sobre LangChain. |

## Modelo y proveedor
Gemini (`gemini-3.1-flash-lite`) es el modelo principal cuando hay una llave configurada. Si Gemini no está disponible (por ejemplo, sin internet), el agente usa Ollama local con `qwen3:1.7b`, que admite mejor el uso de herramientas de la mesa (configurable con `OLLAMA_MODEL`). Ollama debe estar instalado, en ejecución y tener el modelo descargado.

## Estructura
`src/` código (p1 a p5 = una sección de la rúbrica cada uno) · `reporte/` evidencia generada · `.gitignore` · `env_example` · `requirements.txt`

## Seguridad
Ninguna llave está en el código: se leen del `.env`. Los datos son sintéticos.
