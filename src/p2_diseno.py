# ✏️ SECCIÓN 2 · DISEÑO DEL AGENTE (20 pts)  ·  archivo: p2_diseno.py
# El diagrama de tu reporte debe coincidir 1 a 1 con este código: si cambias algo aquí, cambia el diagrama.

# ── Instrucción de sistema. Dice QUÉ hace el agente; NO es un control de seguridad (eso va en p5_controles.py).
PROMPT = """Eres el agente inteligente para el Reclutador de Talento de TI de la empresa.
Cuando pregunten por candidatos o procesos registrados, consulta listar_tickets_abiertos; para revisar un expediente, usa leer_ticket y, si hace falta, consultar_cliente. No inventes datos que no devuelvan las herramientas.
Usa las herramientas para listar y leer los currículums/procesos (tickets) de los candidatos, consultar sus perfiles, responder anotando tus evaluaciones técnicas y cerrar los casos.
Cuando se te solicite, puedes usar enviar_correo para enviar notificaciones de confirmación de entrevista o aclaraciones.
Para verificar tecnologías mencionadas o paquetes de Python usa version_en_pypi, y para resolver dudas técnicas del framework utiliza buscar_documentacion. Nunca inventes versiones ni enlaces.
Si falta información indispensable (como salario pretendido o nivel de inglés), regístrala como una ambigüedad o solicítala formalmente al candidato. Responde en español de forma profesional, clara y concisa."""

# ── Memoria. True = SQLite en un archivo (sobrevive a un reinicio); False = en RAM (se pierde).
PERSISTENTE = False
MAX_MENSAJES = 24          # cuántos mensajes recientes ve el modelo en cada vuelta (corto plazo)

# ── Qué guarda tu memoria y dónde. Escríbelo con TUS palabras: lo pide la rúbrica.
MEMORIA = {
    "corto_plazo": "Historial de mensajes de la sesión del candidato, guardado por el checkpointer usando el thread_id.",
    "largo_plazo": "Preferencias y datos clave del candidato (tecnologías de interés, disponibilidad), guardados en el store por ID de usuario.",
    "al_reiniciar": "Con PERSISTENTE=False se limpia la memoria en RAM; con True se restaura el historial y las preferencias del candidato desde la base de datos SQLite.",
}

# ── Decisión de diseño: ¿LangChain o LangGraph? Justifícala con un requisito NO funcional.
DECISION = {
    "framework": "LangGraph",
    "requisito_no_funcional": "Garantizar la tolerancia a fallos, persistencia y la pausa con aprobación humana antes de agendar entrevistas en el calendario.",
    "alternativa": "LangChain con chains sencillas o agentes preconstruidos de tipo Zero-Shot.",
    "razon": "LangGraph nos permite estructurar un flujo de estados robusto, aislar herramientas por niveles de riesgo y forzar un punto de interrupción (interrupt) para la validación de un humano antes de disparar acciones externas.",
    "enrutamiento": "Tras el nodo 'agente', si existen tool_calls en el mensaje se transiciona al nodo de 'herramientas'; de lo contrario, se finaliza la ejecución (END).",
    "paro": "La condición de paro ocurre cuando el modelo emite su respuesta final, se alcanza el recursion_limit de pasos en el grafo, o bien cuando el supervisor humano deniega una acción crítica.",
}

# ── Tabla de decisiones de diseño: (decisión, opción elegida, alternativa, razón). Agrega las tuyas.
DECISIONES_DISENO = [
    ("Framework de Orquestación", "LangGraph", "LangChain Agents", "Permite detener el flujo del agente para aprobación humana (human-in-the-loop) antes de contactar candidatos."),
    ("Memoria Corto Plazo", "Checkpointer integrado (InMemory)", "Manejo manual de historial en variables", "Mantiene de forma transparente los turnos de conversación del filtrado actual."),
    ("Modelo de Lenguaje", "Gemini 3.1 Flash Lite", "Modelos alternativos comerciales de alto costo", "Excelente velocidad, procesamiento de texto estructurado y llamadas a herramientas dentro del nivel gratuito."),
    ("Manejo de Ambigüedades", "Aprobación humana e interacción", "Descarte automatizado estricto", "Evita falsos descartes de candidatos altamente calificados por omisión de detalles en su currículum."),
]
