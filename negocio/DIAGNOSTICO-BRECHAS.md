# Plantilla de diagnóstico de brechas · Gap assessment template (Trust Services Criteria)

> Para la firma y su cliente. Se rellena en el diagnóstico (fase 1). «Evidencia técnica» = control del recolector P13 que la respalda; «—» = evidencia de proceso o documento (no sale de AWS). Estado: ✅ cumple · 🟡 parcial · ❌ no cumple · ⬜ no evaluado. Esfuerzo: S (≤4 h), M (≤12 h), L (>12 h).
> For the firm and its client, filled in during the assessment (phase 1). "Technical evidence" = the P13 collector control behind it; "—" = process or document evidence (doesn't come from AWS).

Cliente / Client: ____________ · Firma / Firm: ____________ · Fecha / Date: ____________ · Alcance / Scope: Security (+ Availability, Confidentiality)

| Criterio | Tema / Topic | Evidencia técnica (P13) | Estado | Esfuerzo | Responsable | Nota |
|---|---|---|---|---|---|---|
| CC1.1–CC1.5 | Entorno de control: ética, supervisión, estructura, competencia, responsabilidad / Control environment | — (código de conducta, organigrama, descripciones de puesto, formación) | ⬜ | | | |
| CC2.1–CC2.3 | Información y comunicación / Information and communication | — (políticas publicadas, canal para reportar incidentes, comunicación a clientes) | ⬜ | | | |
| CC3.1–CC3.4 | Evaluación de riesgos, incluido fraude y cambios / Risk assessment | — (registro de riesgos anual) | ⬜ | | | |
| CC4.1–CC4.2 | Actividades de monitoreo / Monitoring activities | recolector semanal, `securityhub_activo` | ⬜ | | | |
| CC5.1–CC5.3 | Actividades de control y políticas / Control activities | — (pack de políticas P13) | ⬜ | | | |
| CC6.1 | Acceso lógico, cifrado / Logical access, encryption | `iam_root_mfa`, `iam_root_sin_claves`, `iam_politica_contrasenas`, `iam_consola_mfa`, `iam_claves_rotadas_90d`, `s3_cifrado_por_defecto`, `ec2_ebs_cifrado_por_defecto`, `rds_cifrado`, `kms_rotacion`, `s3_cuenta_bloqueo_publico`, `s3_bucket_no_publico` | ⬜ | | | |
| CC6.2 | Altas y bajas de usuarios / Provisioning and deprovisioning | `revision-accesos.csv` + — (tickets de alta y baja) | ⬜ | | | |
| CC6.3 | Mínimo privilegio, por función / Least privilege | `iam_sin_politicas_admin_total`, `iam_politicas_por_grupo` | ⬜ | | | |
| CC6.4 | Acceso físico / Physical access | — (heredado de AWS: informe SOC 2 de AWS vía AWS Artifact) | ⬜ | | | |
| CC6.5 | Baja de activos / Asset disposal | — | ⬜ | | | |
| CC6.6 | Perímetro / Boundary protection | `ec2_sg_sin_puertos_admin_abiertos`, `ec2_sg_por_defecto_cerrado`, `rds_no_publico`, `s3_bucket_no_publico` | ⬜ | | | |
| CC6.7 | Datos en tránsito / Data in transit | `s3_solo_tls` + — (TLS en balanceadores y API) | ⬜ | | | |
| CC6.8 | Software no autorizado o malicioso / Malicious software | `guardduty_activo` + — (protección de equipos) | ⬜ | | | |
| CC7.1 | Detección de cambios y vulnerabilidades / Detection | `config_grabando`, `securityhub_activo` | ⬜ | | | |
| CC7.2 | Monitoreo de anomalías / Monitoring | `cloudtrail_multirregion`, `cloudtrail_validacion_archivos`, `guardduty_activo` | ⬜ | | | |
| CC7.3–CC7.5 | Respuesta y recuperación de incidentes / Incident response | — (plan de incidentes y simulacro) | ⬜ | | | |
| CC8.1 | Gestión de cambios / Change management | `config_grabando`, `cloudtrail_multirregion` + — (PR revisados) | ⬜ | | | |
| CC9.1–CC9.2 | Mitigación de riesgos y proveedores / Vendor risk | — (inventario de proveedores, sus informes SOC 2) | ⬜ | | | |
| A1.1–A1.3 | Capacidad, copias, prueba de restauración / Availability | `backup_plan`, `rds_copias_7_dias`, `s3_versionado` + — (acta de restauración) | ⬜ | | | |
| C1.1–C1.2 | Confidencialidad: identificar, proteger y eliminar / Confidentiality | `s3_cifrado_por_defecto`, `rds_cifrado`, `ec2_ebs_cifrado_por_defecto` + — (política de retención) | ⬜ | | | |

**Resumen para la firma / Summary for the firm:** criterios ❌ ___ · 🟡 ___ · ✅ ___ · horas estimadas de remediación ___ (ver estimador en la página).
