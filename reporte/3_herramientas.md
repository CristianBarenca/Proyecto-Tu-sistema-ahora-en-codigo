| Herramienta | Tipo | Nivel | Argumentos | Para qué sirve |
|---|---|---|---|---|
| listar_tickets_abiertos | librería | 1 | — | Lista los CVs/casos de reclutamiento pendientes de evaluar (id, asunto |
| leer_ticket | librería | 1 | ticket_id | Lee el contenido completo y CV extraído del candidato por su ID (ej. T |
| consultar_cliente | librería | 1 | cliente_id | Consulta la ficha de perfil de un candidato por su ID (ej. C-01). |
| responder_ticket | librería | 2 | ticket_id, mensaje | Registra observaciones, notas de evaluación o datos aclarados en el pe |
| cerrar_ticket | librería | 2 | ticket_id | Cierra o finaliza el proceso de evaluación del candidato actual. |
| enviar_correo | librería | 3 | destinatario, asunto, cuerpo | Envía una notificación oficial por correo (ej. confirmación de entrevi |
| estimar_prioridad | propia | 1 | ticket_id | Estima la prioridad de evaluación (alta, media o baja) de un proceso/C |
| version_en_pypi | API | 1 | paquete | Consulta en PyPI la versión más reciente publicada de un paquete de Py |
| buscar_documentacion | MCP | 1 | consulta | Busca en la documentación oficial de LangChain y LangGraph (servidor M |