# Prospección a firmas CPA pequeñas y consultoras vCISO (BORRADORES: nada se envía sin el OK de Jeremy)

## A quién
- **Firmas CPA pequeñas de EE. UU. que hacen SOC 2** (2–30 personas). Su cuello de botella suele ser técnico: sus clientes no saben endurecer AWS y la firma no tiene ingenieros. Si la firma es la AUDITORA de ese cliente, puede que sus reglas de independencia no le permitan ofrecer la remediación: entonces la referencia va a otra consultora. Preguntarlo siempre.
- **Consultoras vCISO / fractional CISO** que acompañan startups hacia Vanta o Drata y necesitan manos en AWS por horas.
- **No**: startups directamente (regla de la lista auditada), ni empresas que piden que alguien les «dé» el SOC 2.

## Cómo encontrarlas (solo fuentes públicas, sin herramientas de scraping agresivas)
- Directorios públicos de service partners de Drata y Vanta y de firmas de auditoría que listan las plataformas (ver `PROGRAMAS-PARTNERS.md`).
- Firmas que publican artículos o webinars de SOC 2 para startups en LinkedIn.
- Registrar en `CRM.csv`: nombre, web, tipo (CPA / vCISO), tamaño, plataforma que usan, fuente, fecha. Nada de datos personales que no sean de contacto profesional publicado.

## Mensaje 1 (correo o LinkedIn, EN)
**Subject:** AWS hands for your SOC 2 clients (subcontract, your brand)

Hi [first name],

I'm Jeremy, an AWS engineer in the Dominican Republic (US Eastern hours). I work as a technical subcontractor for firms that run SOC 2 engagements: the firm keeps the client and the audit, I do the AWS hardening and the evidence collection under the firm's brand.

I published a full case on a simulated AWS account, with the evidence files a firm would receive: 25 controls mapped to the Trust Services Criteria, 18 of 18 seeded failures detected, and 4% → 96% of controls passing after hardening as code. https://pp13-evidencias-soc2-aws.vercel.app

If you ever have a client on AWS who is stuck on the technical part, I'd be glad to take one small piece first (a read-only gap assessment) at a rate we agree.

Jeremy López · Jeiperd Solutions · jeremy@jeiperdservices.com
[Physical postal address — required by CAN-SPAM, pending from Jeremy]
If you'd rather not hear from me again, reply "no" and I won't write again.

## Seguimiento (una sola vez, 7–10 días después)
Hi [first name], following up once. If it helps, here is the subcontracting page with the rate range and how access works: https://n12-soc2-subcontratista.vercel.app/soc2-readiness/ — Jeremy

## Reglas
- CAN-SPAM: asunto honesto, identificación, dirección postal física, forma de darse de baja que se respete en 10 días hábiles.
- Máximo 2 mensajes por firma. Nunca escribir a los clientes de una firma.
- Ritmo: 10 firmas por semana como máximo, personalizadas.
