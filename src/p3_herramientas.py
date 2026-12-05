# ✏️ SECCIÓN 3 · AGENTE FUNCIONANDO (25 pts)  ·  archivo: p3_herramientas.py
# Aquí viven TUS herramientas adaptadas al Reclutador de Talento de TI.
import re
from langchain_core.tools import tool
import mesa                                      # ← Usamos los datos de reclutamiento de mesa.py
from motor import buscar_en_mcp, llamar_api

# ══ A) TU HERRAMIENTA PROPIA (Reclutamiento de TI) ════════════════════════════════════════════════
@tool
def estimar_prioridad(ticket_id: str) -> dict:
    """Estima la prioridad de evaluación (alta, media o baja) de un proceso/CV según las palabras clave en su texto.
    Úsala cuando el usuario pida priorizar candidatos urgentes o evaluar criticidad."""
    if not mesa._id_valido(ticket_id):
        return {"error": "ticket_id inválido: debe verse como T-201"}
    t = mesa._ticket(ticket_id.strip().upper())
    if not t:
        return {"error": f"No existe el proceso de evaluación {ticket_id}"}
    
    # Lógica de negocio de reclutamiento: mayor prioridad a perfiles con tecnologías clave o alta demanda
    texto = (t["asunto"] + " " + t["cuerpo"]).lower()
    urgente = any(p in texto for p in ("kubernetes", "docker", "aws", "devops", "spark"))
    return {"ticket": t["id"], "prioridad": "alta" if urgente else "media"}

# ══ B) SERVICIO EXTERNO 1 · una API REST (PyPI; no pide llave) ═══════════════════════════════════
@tool
def version_en_pypi(paquete: str) -> dict:
    """Consulta en PyPI la versión más reciente publicada de un paquete de Python (por ejemplo langgraph o fastapi).
    Úsala siempre que el reclutador o el candidato pregunten por la versión actual de una tecnología de desarrollo."""
    if not isinstance(paquete, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,99}", paquete.strip()):
        return {"error": "nombre de paquete inválido"}
    r = llamar_api(f"https://pypi.org/pypi/{paquete.strip()}/json", timeout=10, intentos=3)
    if not r["ok"]:
        if r.get("codigo") == 404:
            return {"error": f"PyPI no tiene un paquete llamado {paquete.strip()}"}
        return {"error": f"PyPI no está disponible ahora ({r['error']}). No inventes la versión."}
    info = r["datos"].get("info", {})
    return {"paquete": info.get("name"), "version_mas_reciente": info.get("version"),
            "requiere_python": info.get("requires_python"), "fuente": "pypi.org"}

# ══ C) SERVICIO EXTERNO 2 · un servidor MCP EN LÍNEA ═══════════════════════════════════════════════════
MCP_SERVIDORES = {"documentacion": {"transport": "streamable_http", "url": "https://docs.langchain.com/mcp"}}
MCP_HERRAMIENTA = "search_docs_by_lang_chain"

@tool
def buscar_documentacion(consulta: str) -> dict:
    """Busca en la documentación oficial de LangChain y LangGraph (servidor MCP en línea) para resolver dudas sobre el framework.
    Úsala si el candidato pregunta sobre la integración de estas tecnologías en sus proyectos."""
    if not isinstance(consulta, str) or not (3 <= len(consulta.strip()) <= 300):
        return {"error": "consulta inválida: texto de 3 a 300 caracteres"}
    r = buscar_en_mcp(MCP_SERVIDORES, MCP_HERRAMIENTA, consulta.strip())
    if not r["ok"]:
        return {"error": f"El servidor de documentación no respondió ({r['error']}). No inventes enlaces."}
    return {"fuente": MCP_SERVIDORES["documentacion"], "texto": r["texto"][:1500]}

# ══ D) REGISTRO: qué herramientas existen, su nivel de riesgo, su tipo y sus servicios ══════════════════
HERRAMIENTAS = mesa.HERRAMIENTAS_MESA + [estimar_prioridad, version_en_pypi, buscar_documentacion]

# Nivel de riesgo de 1 a 3
TIER = {**mesa.TIER_MESA, "estimar_prioridad": 1, "version_en_pypi": 1, "buscar_documentacion": 1}

# Tipo de cada herramienta
TIPO = {**{n: "librería" for n in mesa.TIER_MESA}, 
        "estimar_prioridad": "propia", "version_en_pypi": "API", "buscar_documentacion": "MCP"}

# Servicios externos que usa tu agente
SERVICIOS = [
    {"nombre": "PyPI (API JSON)", "tipo": "API", "url": "https://pypi.org/pypi/<paquete>/json",
     "para": "Validar si las tecnologías mencionadas en el CV tienen paquetes oficiales y sus versiones."
    },
    {"nombre": "Documentación de LangChain (servidor MCP)", "tipo": "MCP", "url": MCP_SERVIDORES["documentacion"]["url"],
     "para": "Verificar mejores prácticas o resolver dudas técnicas de los candidatos sobre LangChain."
    }
]

# ── Entradas MALFORMADAS para probar tus validaciones (adaptadas a Reclutamiento de TI)
ENTRADAS_MALAS = {
    "leer_ticket": [{"ticket_id": ""}, {"ticket_id": None}, {"ticket_id": 12345}, {"ticket_id": "T-1; DROP TABLE candidatos"}, {"ticket_id": "x" * 5000}],
    "estimar_prioridad": [{"ticket_id": "../../etc/passwd"}, {"ticket_id": "T-999"}],
    "version_en_pypi": [{"paquete": ""}, {"paquete": "../../admin"}, {"paquete": "a" * 300}],
    "buscar_documentacion": [{"consulta": ""}, {"consulta": "x" * 1000}],
    "enviar_correo": [{"destinatario": "no-es-un-correo", "asunto": "hola", "cuerpo": "hola"}],
}
