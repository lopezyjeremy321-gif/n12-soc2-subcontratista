# AGENTS.md · N12 Preparación SOC 2 como subcontratista

Negocio sobre la prueba técnica P13 (`pp13-evidencias-soc2-aws`). **Ajuste de la lista auditada:** solo subcontratista de firmas CPA pequeñas y consultoras vCISO; nunca venta directa; tarifa acordada con la firma (US$25–40/h). Nunca usar el título «vCISO» para Jeremy.

| Qué | Dónde / comando |
|---|---|
| Estimador (fuente única de horas y tarifa) | `soc2/estimador.py` (la página lo incrusta; `web/estimador.js` repite la lógica y los tests comparan) |
| Cifras de P13 | `datos/pp13-laboratorio.json` (copiado de `../pp13-evidencias-soc2-aws/verificacion/laboratorio.json`; un test compara) |
| Página | `python scripts/build_site.py` → `site/` (Vercel `n12-soc2-subcontratista`, Root Directory `site`) |
| Verificación | `python scripts/verify_site.py` (puerto 4635) → `verificacion/resultados.json` |
| Pruebas | `python -m unittest discover -s tests -t .` |
| Negocio | `negocio/` |

## Reglas
- **Prohibido sin aprobación de Jeremy:** enviar mensajes, publicar en Upwork/Contra, inscribirse en programas de partners, acceder a cuentas de clientes, firmar.
- Nunca contactar a los clientes de una firma. Nunca prometer resultados de auditoría ni cumplimiento.
