# Subcontractor Agreement (SOC 2 readiness, AWS) · Acuerdo de subcontratación (preparación SOC 2, AWS)

> **Template / Plantilla.** Many firms use their own subcontractor agreement; this one is for those that don't. Review with a lawyer. Not legal advice. Jeremy signs; never an agent. · Muchas firmas usan su propio contrato; este es para las que no. Revisar con un abogado. No es asesoría legal. Firma Jeremy; nunca un agente.

## English
**Parties.** [Firm legal name] ("Firm"), a CPA firm or security consultancy, and Jeremy López, doing business as Jeiperd Solutions ("Subcontractor"), an independent contractor in the Dominican Republic.

1. **Services.** Technical SOC 2 readiness work on the Firm's clients' AWS accounts, as defined in each statement of work (SOW): gap assessment, hardening with infrastructure as code, automated evidence collection, policy templates and observation-period support.
2. **What the Subcontractor does not do.** It does not perform the audit, issue or sign any SOC 2 report or opinion, or give legal advice. If the Firm is the client's auditor, the Firm decides how this work fits its independence rules; the Subcontractor follows the Firm's instructions on that.
3. **Client relationship.** The client belongs to the Firm. The Subcontractor talks to the client only through, or with the knowledge of, the Firm; does not sell to the client directly; and does not solicit the client during this agreement and for 12 months after.
4. **White label.** Reports and documents carry the Firm's brand. The Subcontractor's name appears only where the Firm chooses (for example "prepared by").
5. **Access.** Read-only access through a role the client creates (AWS-managed SecurityAudit and ViewOnlyAccess, ExternalId, MFA). No root credentials and no long-lived keys. Any change to the client's account is a pull request with the plan attached, applied only after written approval from the client and the Firm. Steps that delete or retire resources are listed one by one and approved in writing.
6. **Data.** No customer data is copied out of the client's account. Evidence files live where the Firm says (its portal or the client's private repository). Local working copies are encrypted and deleted within 30 days of the SOW's end.
7. **Rate and payment.** Hourly, at the rate agreed with the Firm for each SOW (range US$25–40/h), with a not-to-exceed estimate per phase. The Subcontractor warns before passing 80% of a phase's estimate. Invoiced to the Firm every two weeks or monthly; due within 30 days.
8. **Confidentiality.** Everything learned about the Firm and its clients is confidential, during and after this agreement.
9. **Liability.** Limited to the fees paid under the affected SOW in the previous 3 months; no indirect damages. The Subcontractor does not promise any audit result or legal compliance.
10. **Insurance.** The Subcontractor tells the Firm in writing whether it carries professional liability insurance and with what limit; the Firm decides whether that is enough. [Pending: Jeremy has no such policy yet.]
11. **Term.** Indefinite; either party may end it with 15 days' notice. Open work is handed over with all IaC, scripts and evidence.

Signatures: ______________________ (Firm) · ______________________ (Subcontractor) · Date: __________

## Español
**Partes.** [Razón social de la firma] («Firma»), firma CPA o consultora de seguridad, y Jeremy López, que opera como Jeiperd Solutions («Subcontratista»), profesional independiente en República Dominicana.

1. **Servicios.** Trabajo técnico de preparación SOC 2 en las cuentas AWS de los clientes de la Firma, según cada orden de trabajo (OT): diagnóstico de brechas, endurecimiento con infraestructura como código, recolección automática de evidencias, plantillas de políticas y acompañamiento del periodo de observación.
2. **Lo que el Subcontratista no hace.** No realiza la auditoría, no emite ni firma ningún informe u opinión SOC 2 y no da asesoría legal. Si la Firma es la auditora del cliente, la Firma decide cómo encaja este trabajo en sus reglas de independencia; el Subcontratista sigue sus instrucciones.
3. **Relación con el cliente.** El cliente es de la Firma. El Subcontratista solo habla con el cliente a través de la Firma o con su conocimiento; no le vende directamente y no le ofrece servicios durante el acuerdo ni 12 meses después.
4. **Marca blanca.** Informes y documentos llevan la marca de la Firma. El nombre del Subcontratista aparece solo donde la Firma decida (por ejemplo, «preparado por»).
5. **Acceso.** Acceso de solo lectura mediante un rol que crea el cliente (SecurityAudit y ViewOnlyAccess administradas por AWS, ExternalId, MFA). Nada de credenciales root ni claves de larga duración. Cualquier cambio en la cuenta del cliente es un pull request con el plan adjunto y se aplica solo con aprobación escrita del cliente y de la Firma. Los pasos que borran o retiran recursos se listan uno a uno y se aprueban por escrito.
6. **Datos.** No se copian datos de clientes fuera de la cuenta del cliente. Las evidencias se guardan donde diga la Firma (su portal o el repositorio privado del cliente). Las copias locales de trabajo van cifradas y se borran en 30 días tras el fin de la OT.
7. **Tarifa y pago.** Por hora, a la tarifa acordada con la Firma en cada OT (rango US$25–40/h), con una estimación máxima por fase. El Subcontratista avisa antes de pasar el 80 % de la estimación de una fase. Se factura a la Firma cada dos semanas o cada mes; pago a 30 días.
8. **Confidencialidad.** Todo lo que se conozca de la Firma y sus clientes es confidencial, durante el acuerdo y después.
9. **Responsabilidad.** Limitada a lo pagado por la OT afectada en los 3 meses anteriores; sin daños indirectos. El Subcontratista no promete ningún resultado de auditoría ni cumplimiento legal.
10. **Seguro.** El Subcontratista informa por escrito a la Firma si tiene seguro de responsabilidad profesional y con qué límite; la Firma decide si basta. [Pendiente: Jeremy aún no tiene esa póliza.]
11. **Duración.** Indefinida; cualquiera puede terminarlo con 15 días de aviso. El trabajo abierto se entrega con toda la IaC, los scripts y las evidencias.

Firmas: ______________________ (Firma) · ______________________ (Subcontratista) · Fecha: __________
