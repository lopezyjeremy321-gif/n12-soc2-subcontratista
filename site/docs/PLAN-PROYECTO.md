# Plan de proyecto por fases · Phased project plan

> Cada fase tiene criterios de aceptación que la firma comprueba antes de aprobar la siguiente. Horas: las del estimador de la página, acordadas en la OT. · Each phase has acceptance criteria the firm checks before approving the next one.

| Fase | Qué se hace | Criterios de aceptación (la firma los comprueba) |
|---|---|---|
| 0. Arranque | Acuerdo firmado; el cliente despliega el rol de auditor (CloudFormation, solo lectura); prueba de acceso | El recolector corre con el rol y su informe dice «N llamadas, todas de lectura» |
| 1. Diagnóstico de brechas | Recolección «antes»; plantilla de diagnóstico por criterio (CC1–CC9, A1, C1) con estado y esfuerzo; reunión con la firma | Carpeta de evidencias fechada con manifiesto SHA-256; plantilla rellena; lista priorizada de remediación |
| 2. Remediación con IaC | Módulo OpenTofu/Terraform adaptado; cada cambio por pull request con `plan` adjunto; operaciones de borrado aprobadas una a una | Ningún cambio sin aprobación escrita; nueva recolección con 0 recursos públicos no intencionados; los controles que quedan fallando tienen dueño y fecha (p. ej. la MFA del root) |
| 3. Evidencias automáticas | Flujo semanal con OIDC (sin claves) en el repositorio privado del cliente; exportación CSV para Vanta/Drata si la usan | Tres ejecuciones semanales seguidas sin error; la firma recibe o descarga la carpeta |
| 4. Políticas | Las 5 plantillas (acceso, registro, cambios, copias, cifrado y red) adaptadas con el cliente y aprobadas por su dirección | Políticas firmadas y enlazadas a sus controles; revisión trimestral de accesos programada |
| 5. Periodo de observación (Type II) | Revisión semanal de evidencias, revisión trimestral de accesos, corrección de desvíos | Ningún control técnico en falla más de 2 semanas sin un cambio aprobado que lo explique |
| Cierre | Entrega de toda la IaC, scripts y evidencias a la firma y al cliente; se retira el acceso | El cliente elimina la pila del rol de auditor; confirmación escrita de borrado de copias locales |

**Fuera del alcance:** la auditoría, el informe SOC 2, controles fuera de AWS (equipos, RR. HH., proveedores) salvo como plantilla, y cualquier promesa de resultado de auditoría.

---

| Phase | Work | Acceptance criteria |
|---|---|---|
| 0. Kickoff | Signed agreement; client deploys the read-only auditor role; access test | Collector runs with the role and reports "N calls, all read-only" |
| 1. Gap assessment | "Before" collection; per-criterion template with status and effort | Dated evidence folder with SHA-256 manifest; filled template; prioritized remediation list |
| 2. IaC remediation | OpenTofu/Terraform module; every change via PR with plan attached; destructive steps approved one by one | No change without written approval; 0 unintended public resources; remaining failures have an owner and date |
| 3. Automated evidence | Weekly OIDC workflow in the client's private repo; CSV export for Vanta/Drata | Three consecutive weekly runs without error |
| 4. Policies | The 5 templates adapted and approved by the client's leadership | Signed policies linked to their controls; quarterly access review scheduled |
| 5. Observation (Type II) | Weekly evidence review, quarterly access review, drift fixes | No technical control failing for over 2 weeks without an approved change explaining it |
| Close | Hand over all IaC, scripts and evidence; access removed | Client deletes the auditor role stack; written confirmation that local copies were deleted |
