# ✏️ SECCIÓN 1 · PROBLEMA Y ALCANCE (15 pts)  ·  archivo: p1_alcance.py
# Reemplaza TODO lo que está entre comillas por TU proyecto (puede ser el de la Unidad 3).
# Escribe tareas VERIFICABLES («agenda la reunión en Calendar»), no vagas («ayuda al equipo»).

PROYECTO = {
    # ── Nombre corto del proyecto (aparece en el README y en LangSmith)
    "nombre": "Automatización del flujo operativo - Reclutador de Talento de TI.",

    # ── Los cuatro elementos que pide la rúbrica: situación, brecha, impacto y necesidad
    "situacion": "El proceso de reclutamiento de talento de TI requiere una validación manual intensiva que toma 475 minutos por posición, siendo el filtrado de CVs el cuello de botella más grave al consumir 250 minutos (más del 50% del tiempo total).",
    "brecha":    "La lectura manual masiva genera fatiga operativa y sesgos cognitivos en los reclutadores, quitándoles tiempo para negociar e interactuar con el talento. Asimismo, las soluciones tradicionales (como RPA o scripts rígidos) son insuficientes porque no logran interpretar el contexto de currículums recibidos en múltiples formatos no estructurados.",
    "impacto":   "La implementación del agente reduce el tiempo de filtrado a solo 15 minutos (un ahorro del 94%) y el ciclo total de la vacante a 150 minutos (68.4% de ahorro), bajando la revisión inicial de 3-5 días a menos de 2 minutos por candidato. Esto disminuye costos operativos, acelera el time-to-fill y permite que Recursos Humanos se enfoque únicamente en entrevistar perfiles técnicamente viables.",
    "necesidad": "Se requiere un agente de IA bajo un modelo de autonomía supervisada (copiloto) capaz de actuar de forma autónoma evaluando el contexto de documentos no estructurados y aplicando razonamiento lógico condicional (contrastar requisitos indispensables vs. deseables y detectar ambigüedades), manteniendo una barrera estricta de aprobación humana antes de ejecutar decisiones irreversibles (como descartar candidatos o agendar entrevistas).",

    # ── 2 o 3 tareas: (tarea verificable, ¿requiere aprobación humana?, razón de la aprobación)
    "tareas": [
        ("Filtrado, evaluación y clasificación inicial de CVs (extracción de texto, contraste de requisitos y registro en Google Sheets)", False, "Es una tarea preparatoria y de análisis bajo autonomía supervisada (gemini-3.1-flash-lite) que no implica compromisos externos ni decisiones irreversibles."),
        ("Resolución de ambigüedades y validación de datos faltantes (ej. expectativa salarial o nivel de inglés no especificados)", True, "Evita que la IA alucine o descarte injustamente a un candidato viable por falta de información explícita en el documento."),
        ("Avance a entrevista / Agendamiento de screening en Google Calendar (o descarte definitivo del candidato)", True,
         "Es una acción irreversible que contacta oficialmente al candidato y compromete la agenda y el tiempo de la empresa; requiere supervisión humana para mitigar sesgos o errores de la IA."),
    ],

    # ── Lo que el agente NO hace (tan importante como lo que hace)
    "no_hace": [
        "No toma decisiones finales e irreversibles.",
        "No realiza entrevistas.",
        "No negocia condiciones.",
        "No envía ofertas formales.",
        "No infiere ni inventa información.",
    ],

    # ── Requisitos funcionales (qué debe poder hacer) y no funcionales (latencia, costo, persistencia, seguridad)
    "requisitos_funcionales": [
        "Ingesta y filtrado: Lee correos por IMAP y filtra estrictamente archivos en formato PDF.",
        "Consulta de vacantes: Obtiene y valida las reglas y requisitos del puesto mediante API.",
        "Evaluación con IA: Extrae texto del CV y lo contrasta contra los requisitos usando gemini-3.1-flash-lite sin inventar datos.",
        "Clasificación y alertas: Etiqueta al candidato (A, B, C, Descartado), calcula su match y alerta sobre datos faltantes.",
        "Control humano: Registra resultados en Google Sheets en estado 'Pendiente de aprobación'",
        "Agendamiento: Tras aprobación manual, consulta disponibilidad y agenda la entrevista en Google Calendar.",
    ],
    "requisitos_no_funcionales": [
        "Latencia: Reduce el filtrado de 250 a 15 minutos por vacante y la revisión inicial a menos de 2 minutos por candidato.",
        "Costo: Optimiza tokens filtrando archivos inválidos antes de usar la IA y aislando contextos por subagente.",
        "Persistencia y tolerancia a fallos: Desacopla evaluación y agendamiento en dos flujos unidos por Google Sheets para evitar errores o citas duplicadas.",
        "Seguridad y privacidad: Procesar los PDFs solo en memoria sin guardar los archivos originales.",
    ],
}

# ── El enlace de TU repositorio de GitHub (acceso de lectura para tu docente). Va también en la portada del reporte.
ENLACE_REPO = "https://github.com/CristianBarenca/Proyecto-Tu-sistema-ahora-en-codigo"
