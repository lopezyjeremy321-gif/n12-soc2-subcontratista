# N12 · Preparación SOC 2 en AWS, solo como subcontratista de firmas CPA y consultoras vCISO

Servicio de Jeremy López para **firmas CPA pequeñas y consultoras vCISO** de EE. UU.: la firma lleva el encargo SOC 2 y el cliente; Jeremy hace el trabajo técnico en AWS con la marca de la firma (diagnóstico de brechas, endurecimiento con IaC, evidencias automáticas, borradores de políticas, acompañamiento del Type II). **Nunca venta directa a startups**, nunca emite informes. Tarifa por hora acordada con la firma (**US$25–40/h**). Prueba técnica: **P13** (`pp13-evidencias-soc2-aws`).

Página: https://n12-soc2-subcontratista.vercel.app/es/preparacion-soc2/ · English: https://n12-soc2-subcontratista.vercel.app/soc2-readiness/

![Página, modo oscuro](docs/capturas/pagina-oscuro.png)
![Estimador](docs/capturas/estimador.png)

## Qué incluye
- **Cabecera «pacto de dos columnas»**: qué hace la firma y qué hace Jeremy, cosidas por una costura, y debajo las cifras reales de P13 (25 controles, 18/18 fallos sembrados detectados, 4 % → 96 %, 3 → 0 recursos públicos). Un test comprueba que son las mismas que en P13.
- **Estimador para la firma**: cuentas, regiones, controles fallando, IaC previa, Type I/II y meses, tarifa (limitada a 25–40) → horas por fase, total, costo para la firma y plazo. Abre un correo; no envía nada.
- **Negocio** (`negocio/`): acuerdo de subcontratación EN/ES (marca blanca, no captar clientes de la firma, acceso de solo lectura, cambios por PR, responsabilidad limitada), plantilla de diagnóstico de brechas (CC1–CC9, A1, C1), plan por fases con criterios de aceptación, investigación de programas de partners de Vanta/Drata/Secureframe con fuentes, textos de Upwork/Contra y prospección a firmas (borradores, CAN-SPAM), CRM vacío y métricas con regla de corte.
- La **base reutilizable de IaC y scripts** es el repo público P13; la copia por cliente va en un repo privado que se crea por encargo (ver PENDIENTES).

## Resultados medidos (`verificacion/resultados.json`)
| Medición | Resultado |
|---|---|
| Estimador en el navegador (2 cuentas, 2 regiones, 18 controles, con IaC, Type II 6 meses, US$38/h) | 74 h · US$2.812 · 4 semanas + 6 meses de observación = cálculo en Python |
| Estimador JS = Python en 9 casos (incluidos valores fuera de rango) | sí |
| Tarifa por debajo de 25 en el formulario | se ajusta a US$25/h |
| Cifras de P13 en la cabecera = resultados reales de P13 | sí (test) |
| Accesibilidad (axe, EN/ES, claro y oscuro) | 0 violaciones |
| Móvil 390 px sin scroll horizontal | sí |
| Pruebas | 10/10 OK |

## Cómo correrlo
```
pip install -r requirements.txt
python scripts/build_site.py
python scripts/verify_site.py
python -m unittest discover -s tests -t .
```

Autor: Jeremy López · Jeiperd Solutions · English: [README.en.md](README.en.md) · Licencia MIT
