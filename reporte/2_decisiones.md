| Decisión | Opción elegida | Alternativa | Razón |
|---|---|---|---|
| Framework de Orquestación | LangGraph | LangChain Agents | Permite detener el flujo del agente para aprobación humana (human-in-the-loop) antes de contactar candidatos. |
| Memoria Corto Plazo | Checkpointer integrado (InMemory) | Manejo manual de historial en variables | Mantiene de forma transparente los turnos de conversación del filtrado actual. |
| Modelo de Lenguaje | Gemini 3.1 Flash Lite | Modelos alternativos comerciales de alto costo | Excelente velocidad, procesamiento de texto estructurado y llamadas a herramientas dentro del nivel gratuito. |
| Manejo de Ambigüedades | Aprobación humana e interacción | Descarte automatizado estricto | Evita falsos descartes de candidatos altamente calificados por omisión de detalles en su currículum. |