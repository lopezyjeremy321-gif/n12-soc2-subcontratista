# Textos para Upwork y Contra (BORRADORES: no publicar sin la aprobación de Jeremy)

> Dirigidos a firmas, no a startups. Nunca usar el título «vCISO» para Jeremy: él es el contratista técnico de AWS de la firma. Sin las palabras prohibidas del proyecto (ver tests) ni promesas de aprobar una auditoría.

## Upwork · servicio / project catalog (EN)
**Title:** AWS technical subcontractor for SOC 2 readiness (CPA firms and vCISO consultancies)

**Description:**
You run the SOC 2 engagement; I do the hands-on AWS work under your brand.

- Read-only evidence collection mapped to the Trust Services Criteria (CC6, CC7, CC8, A1, C1), with a dated folder, raw API data and a SHA-256 manifest.
- Hardening as code (OpenTofu/Terraform): CloudTrail, GuardDuty, Config, Security Hub, S3 Block Public Access, encryption, backups. Every change through a reviewed pull request.
- Quarterly access review files the client's owner signs, and a CSV to upload as evidence to Vanta or Drata.
- Weekly evidence runs with GitHub Actions and OIDC: no long-lived keys.

Public case study with real numbers from a simulated account: 25 controls, 18 of 18 seeded failures detected, 4% → 96% of controls passing. https://pp13-evidencias-soc2-aws.vercel.app

What I don't do: the audit, the SOC 2 report, or selling to your clients. Hourly at a rate agreed with your firm, with a not-to-exceed estimate per phase.

English and Spanish. Dominican Republic, UTC-4 (US Eastern hours).

## Contra · servicio (EN)
**AWS SOC 2 readiness, as your subcontractor** · Hourly, US$25–40 agreed per firm · Read-only access, changes by PR, white-label reports. Case study: pp13-evidencias-soc2-aws.vercel.app

## Propuesta corta para una oferta de Upwork que pide «SOC 2 help» (solo si el cliente es una firma o consultora)
> Hi [name], I work as the AWS technical subcontractor for firms that run SOC 2 engagements: you keep the client and the audit, I do the hardening and the evidence. Here is a full case on a simulated account, with the evidence files: [link]. If your client is on AWS, I can start with a read-only gap assessment of about [6–10] hours. — Jeremy

Si quien publica es una startup (no una firma): no proponer. La lista auditada prohíbe la venta directa.
