"""Genera site/: EN en / y /soc2-readiness/, ES en /es/ y /es/preparacion-soc2/. Página dirigida a firmas CPA pequeñas y
consultoras vCISO (nunca a startups directamente). Cifras del caso P13 leídas de su resultados real (copiado en
datos/pp13-laboratorio.json). Uso: python scripts/build_site.py"""
from __future__ import annotations

import html
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from soc2 import estimador as K  # noqa: E402

SITE = ROOT / "site"
URL = "https://n12-soc2-subcontratista.vercel.app"
REPO = "https://github.com/lopezyjeremy321-gif/n12-soc2-subcontratista"
P13 = "https://pp13-evidencias-soc2-aws.vercel.app"
MAIL = "jeremy@jeiperdservices.com"
CAL = "https://cal.com/viralclip-studio/15min"
E = html.escape
LAB = json.loads((ROOT / "datos" / "pp13-laboratorio.json").read_text(encoding="utf-8"))
A, D = LAB["antes"], LAB["despues"]
DOCS = [("ACUERDO-SUBCONTRATACION.md", "Subcontractor agreement (template, EN/ES)", "Acuerdo de subcontratación (plantilla, EN/ES)"),
        ("DIAGNOSTICO-BRECHAS.md", "Gap assessment template by Trust Services Criteria", "Plantilla de diagnóstico de brechas por Trust Services Criteria"),
        ("PLAN-PROYECTO.md", "Phased project plan with acceptance criteria", "Plan de proyecto por fases con criterios de aceptación"),
        ("PROGRAMAS-PARTNERS.md", "Notes on Vanta, Drata and Secureframe partner programs (Spanish)", "Notas sobre los programas de partners de Vanta, Drata y Secureframe")]

T = {
    "en": {"path": "/soc2-readiness/", "other": "/es/preparacion-soc2/", "ol": "Español", "title": "AWS subcontractor for SOC 2 readiness · for CPA firms and vCISO consultancies",
           "desc": "For small CPA firms and vCISO consultancies: an AWS engineer who does your clients' SOC 2 technical readiness under your brand. Read-only access, hardening by reviewed pull request, weekly evidence. Hourly rate agreed with the firm.",
           "skip": "Skip to content", "tag": "N12 · SOC 2 readiness, subcontracted", "kick": "For small CPA firms and vCISO consultancies",
           "h1": "You run the SOC 2 engagement. I do the AWS work, under your brand.",
           "hero": "A technical subcontractor for your clients on AWS: gap assessment, hardening as code, automated evidence and policy drafts. I never sell to your clients and I never issue reports.",
           "col_f": "Your firm", "col_j": "Jeremy (subcontractor)",
           "f": ["Owns the client relationship and the contract", "Decides scope, independence and what evidence it accepts", "Performs the audit and issues the SOC 2 report", "Puts its brand on every deliverable"],
           "j": ["Works through a read-only role the client creates", "Changes AWS only by reviewed pull request, with written approval", "Delivers dated evidence folders with a SHA-256 manifest", "Bills your firm by the hour, at the rate you agreed"],
           "prueba": "Proof, measured on a simulated AWS account (P13)", "m": ["controls checked", "seeded failures detected", "controls passing, before → after", "unintended public resources, before → after"],
           "case_l": "See the P13 case study and evidence files",
           "do_h": "What I do and what I don't", "do": ["AWS gap assessment mapped to the Trust Services Criteria (CC6, CC7, CC8, A1, C1)", "Hardening with OpenTofu/Terraform: CloudTrail, GuardDuty, Config, Security Hub, S3 Block Public Access, encryption, backups", "Weekly evidence with GitHub Actions and OIDC (no long-lived keys), CSV for Vanta/Drata evidence upload", "Policy templates (EN/ES) adapted with the client, each linked to its controls", "Observation-period support for Type II"],
           "dont": ["The audit, the SOC 2 report or any opinion: only a CPA firm issues it", "Selling to your clients or contacting them without you", "Legal advice or promises about the audit result", "Anything with root credentials or long-lived keys"],
           "fases_h": "Phases and acceptance criteria", "fases": [("Kickoff", "Client deploys the read-only role; first collection proves every call was read-only."), ("Gap assessment", "Dated evidence folder, per-criterion template with status and effort, prioritized list."),
                                                                ("IaC remediation", "Every change by PR with the plan attached; 0 unintended public resources at the end."), ("Automated evidence", "Three consecutive weekly runs without errors."),
                                                                ("Policies", "Five templates adapted and signed by the client's leadership."), ("Observation (Type II)", "No technical control failing more than 2 weeks without an approved change.")],
           "est_h": "Estimate an engagement", "est_p": "For your firm's planning. Hours are my opening estimates; the rate is whatever we agree within US$25–40/h. Nothing is sent: the button opens an email.",
           "fl": {"cuentas": "AWS accounts", "regiones": "Regions in use", "controles": "Failing controls (from the gap assessment, 0–25)", "iac": "Does the client already use infrastructure as code?", "tipo": "Report type", "meses": "Type II observation months", "tarifa": "Agreed rate (US$/h)"},
           "si": "Yes", "no": "No", "t1": "Type I", "t2": "Type II", "out_total": "Total hours", "out_costo": "Cost to your firm", "out_tarifa": "Rate", "out_plazo": "Timeline",
           "txt": {"semanas": "{s} weeks of project", "obs": " + {m} months of observation"}, "est_btn": "Email me this estimate",
           "tarifa_h": "Rate", "tarifa": ["Hourly, agreed with your firm per engagement, within US$25–40/h.", "A not-to-exceed estimate per phase; I warn before passing 80% of it.", "Invoiced to your firm, never to your client, every two weeks or monthly."],
           "acc_h": "Access and safety", "acc": ["Read-only role (AWS-managed SecurityAudit + ViewOnlyAccess) with ExternalId and MFA, created by the client: CloudFormation template in the P13 repo.", "No customer data leaves the client's account; evidence lives where your firm says.", "Destructive steps (deleting keys, retiring databases) are listed one by one and approved in writing.", "At the end: the client deletes the role and I confirm in writing that local copies were deleted."],
           "docs_h": "Documents for your firm", "faq_h": "Questions",
           "faq": [("We are the client's auditor. Can you still help?", "That depends on your independence rules, and you decide. If remediation by your firm's subcontractor is a problem, I can work for the readiness consultancy instead, or you can refer the client."),
                   ("Do you work with Vanta or Drata?", "Yes, as a complement: I fix AWS so the platform's checks pass, and I export a CSV to upload as evidence. It is not a native integration."),
                   ("Why should we trust someone abroad with client access?", "You don't have to trust me with much: the role is read-only, changes go through pull requests your client approves, and everything is in writing. Start with one small gap assessment."),
                   ("What hours do you work?", "Dominican Republic, UTC-4: the same as US Eastern daylight time, one hour ahead in winter.")],
           "cta_h": "Let's start small", "cta_p": "One read-only gap assessment for one of your clients, at the rate we agree.", "cta": "Book 15 minutes",
           "foot": "Jeremy López · Jeiperd Solutions · Dominican Republic (UTC-4) · Technical readiness only: does not issue SOC 2 reports"},
    "es": {"path": "/es/preparacion-soc2/", "other": "/soc2-readiness/", "ol": "English", "title": "Subcontratista de AWS para la preparación SOC 2 · para firmas CPA y consultoras vCISO",
           "desc": "Para firmas CPA pequeñas y consultoras vCISO: un ingeniero de AWS que hace la preparación técnica SOC 2 de sus clientes con la marca de su firma. Acceso de solo lectura, endurecimiento por pull request revisado, evidencias semanales. Tarifa por hora acordada con la firma.",
           "skip": "Saltar al contenido", "tag": "N12 · Preparación SOC 2, subcontratada", "kick": "Para firmas CPA pequeñas y consultoras vCISO",
           "h1": "Su firma lleva el encargo SOC 2. Yo hago el trabajo en AWS, con su marca.",
           "hero": "Un subcontratista técnico para sus clientes en AWS: diagnóstico de brechas, endurecimiento como código, evidencias automáticas y borradores de políticas. Nunca le vendo a sus clientes y nunca emito informes.",
           "col_f": "Su firma", "col_j": "Jeremy (subcontratista)",
           "f": ["Es dueña de la relación con el cliente y del contrato", "Decide el alcance, la independencia y qué evidencia acepta", "Realiza la auditoría y emite el informe SOC 2", "Pone su marca en cada entregable"],
           "j": ["Trabaja con un rol de solo lectura que crea el cliente", "Cambia AWS solo por pull request revisado y con aprobación escrita", "Entrega carpetas de evidencias fechadas con manifiesto SHA-256", "Factura a su firma por hora, a la tarifa acordada"],
           "prueba": "Prueba, medida en una cuenta AWS simulada (P13)", "m": ["controles comprobados", "fallos sembrados detectados", "controles aprobados, antes → después", "recursos públicos no intencionados, antes → después"],
           "case_l": "Ver el caso P13 y sus archivos de evidencia",
           "do_h": "Qué hago y qué no", "do": ["Diagnóstico de brechas de AWS mapeado a los Trust Services Criteria (CC6, CC7, CC8, A1, C1)", "Endurecimiento con OpenTofu/Terraform: CloudTrail, GuardDuty, Config, Security Hub, bloqueo de acceso público de S3, cifrado, copias", "Evidencias semanales con GitHub Actions y OIDC (sin claves de larga duración), CSV para subir como evidencia a Vanta/Drata", "Plantillas de políticas (ES/EN) adaptadas con el cliente, cada una enlazada a sus controles", "Acompañamiento del periodo de observación del Type II"],
           "dont": ["La auditoría, el informe SOC 2 o cualquier opinión: solo una firma CPA lo emite", "Venderle a sus clientes o contactarlos sin ustedes", "Asesoría legal o promesas sobre el resultado de la auditoría", "Nada con credenciales root ni claves de larga duración"],
           "fases_h": "Fases y criterios de aceptación", "fases": [("Arranque", "El cliente despliega el rol de solo lectura; la primera recolección demuestra que todas las llamadas fueron de lectura."), ("Diagnóstico de brechas", "Carpeta de evidencias fechada, plantilla por criterio con estado y esfuerzo, lista priorizada."),
                                                                   ("Remediación con IaC", "Cada cambio por PR con el plan adjunto; 0 recursos públicos no intencionados al final."), ("Evidencias automáticas", "Tres ejecuciones semanales seguidas sin errores."),
                                                                   ("Políticas", "Cinco plantillas adaptadas y firmadas por la dirección del cliente."), ("Observación (Type II)", "Ningún control técnico fallando más de 2 semanas sin un cambio aprobado.")],
           "est_h": "Estime un encargo", "est_p": "Para la planificación de su firma. Las horas son mis estimaciones de apertura; la tarifa es la que acordemos dentro de US$25–40/h. No se envía nada: el botón abre un correo.",
           "fl": {"cuentas": "Cuentas AWS", "regiones": "Regiones en uso", "controles": "Controles fallando (del diagnóstico, 0–25)", "iac": "¿El cliente ya usa infraestructura como código?", "tipo": "Tipo de informe", "meses": "Meses de observación del Type II", "tarifa": "Tarifa acordada (US$/h)"},
           "si": "Sí", "no": "No", "t1": "Type I", "t2": "Type II", "out_total": "Horas totales", "out_costo": "Costo para su firma", "out_tarifa": "Tarifa", "out_plazo": "Plazo",
           "txt": {"semanas": "{s} semanas de proyecto", "obs": " + {m} meses de observación"}, "est_btn": "Enviarme esta estimación",
           "tarifa_h": "Tarifa", "tarifa": ["Por hora, acordada con su firma en cada encargo, dentro de US$25–40/h.", "Una estimación máxima por fase; aviso antes de pasar el 80 %.", "Se factura a su firma, nunca a su cliente, cada dos semanas o cada mes."],
           "acc_h": "Acceso y seguridad", "acc": ["Rol de solo lectura (SecurityAudit + ViewOnlyAccess administradas por AWS) con ExternalId y MFA, creado por el cliente: plantilla de CloudFormation en el repo de P13.", "Ningún dato de clientes sale de la cuenta del cliente; las evidencias se guardan donde diga su firma.", "Los pasos destructivos (borrar claves, retirar bases de datos) se listan uno a uno y se aprueban por escrito.", "Al terminar: el cliente borra el rol y yo confirmo por escrito que borré las copias locales."],
           "docs_h": "Documentos para su firma", "faq_h": "Preguntas",
           "faq": [("Somos los auditores del cliente. ¿Puede ayudar igual?", "Depende de sus reglas de independencia, y lo deciden ustedes. Si la remediación por un subcontratista de su firma es un problema, puedo trabajar para la consultora de preparación, o ustedes refieren al cliente."),
                   ("¿Trabaja con Vanta o Drata?", "Sí, como complemento: arreglo AWS para que pasen los controles de la plataforma y exporto un CSV para subir como evidencia. No es una integración nativa."),
                   ("¿Por qué confiar acceso de un cliente a alguien en el extranjero?", "No hace falta confiar mucho: el rol es de solo lectura, los cambios van por pull requests que aprueba su cliente y todo queda por escrito. Empiecen con un diagnóstico pequeño."),
                   ("¿En qué horario trabaja?", "República Dominicana, UTC-4: igual que la hora del Este de EE. UU. en verano, una hora más en invierno.")],
           "cta_h": "Empecemos por algo pequeño", "cta_p": "Un diagnóstico de solo lectura para uno de sus clientes, a la tarifa que acordemos.", "cta": "Agendar 15 minutos",
           "foot": "Jeremy López · Jeiperd Solutions · República Dominicana (UTC-4) · Solo preparación técnica: no emite informes SOC 2"},
}


def head(lang, t):
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(t["title"])}</title><meta name="description" content="{E(t["desc"])}"><link rel="canonical" href="{URL}{t["path"]}">
<link rel="alternate" hreflang="en" href="{URL}/soc2-readiness/"><link rel="alternate" hreflang="es" href="{URL}/es/preparacion-soc2/">
<meta property="og:title" content="{E(t["title"])}"><meta property="og:description" content="{E(t["desc"])}"><meta property="og:image" content="{URL}/og.png">
<meta name="theme-color" content="#2b1d2f"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/site.css">"""


def page(lang):
    t, es = T[lang], lang == "es"
    p = "%" if not es else " %"
    m = [(str(LAB["controles_comprobados"]), t["m"][0]), (f'{LAB["sembrados_detectados"]}/{LAB["sembrados_total"]}', t["m"][1]),
         (f'{A["pct_controles"]}{p} → {D["pct_controles"]}{p}', t["m"][2]), (f'{A["recursos_publicos_no_intencionados"]} → {D["recursos_publicos_no_intencionados"]}', t["m"][3])]
    metricas = "".join(f'<div class="met"><dt>{E(b)}</dt><dd>{E(a)}</dd></div>' for a, b in m)
    sino = lambda n: f'<select id="f-{n}" name="{n}" data-etiqueta="{E(t["fl"][n])}"><option value="no">{t["no"]}</option><option value="si">{t["si"]}</option></select>'  # noqa: E731
    num = lambda n, lo, hi, v: f'<input id="f-{n}" name="{n}" type="number" min="{lo}" max="{hi}" value="{v}" inputmode="numeric" data-etiqueta="{E(t["fl"][n])}">'  # noqa: E731
    form = (f'<label for="f-cuentas">{t["fl"]["cuentas"]}</label>{num("cuentas", 1, 10, 1)}<label for="f-regiones">{t["fl"]["regiones"]}</label>{num("regiones", 1, 4, 2)}'
            f'<label for="f-controles">{t["fl"]["controles"]}</label>{num("controles", 0, 25, 15)}<label for="f-iac">{t["fl"]["iac"]}</label>{sino("iac")}'
            f'<label for="f-tipo">{t["fl"]["tipo"]}</label><select id="f-tipo" name="tipo" data-etiqueta="{E(t["fl"]["tipo"])}"><option value="I">{t["t1"]}</option><option value="II">{t["t2"]}</option></select>'
            f'<label for="f-meses">{t["fl"]["meses"]}</label>{num("meses", 3, 12, 6)}<label for="f-tarifa">{t["fl"]["tarifa"]}</label>{num("tarifa", K.TARIFA_MIN, K.TARIFA_MAX, K.TARIFA_DEFECTO)}')
    filas = "".join(f'<div><dt>{E(K.FASES[k][lang])}</dt><dd id="h-{k}">—</dd></div>' for k in K.FASES)
    salida = (f'<dl class="est-fases">{filas}</dl><dl class="est-tot"><div><dt>{t["out_total"]}</dt><dd id="e-total">—</dd></div><div><dt>{t["out_tarifa"]}</dt><dd id="e-tarifa">—</dd></div>'
              f'<div><dt>{t["out_costo"]}</dt><dd id="e-costo">—</dd></div><div><dt>{t["out_plazo"]}</dt><dd id="e-semanas">—</dd></div></dl>')
    consts = {k: getattr(K, k) for k in ("TARIFA_MIN", "TARIFA_MAX", "TARIFA_DEFECTO", "HORAS_SEMANA", "DIAG_BASE", "DIAG_CUENTA", "DIAG_REGION", "REMED_POR_CONTROL_MEDIAS", "EVID_BASE", "EVID_CUENTA", "POLITICAS", "OBS_POR_MES")}
    datos = {**consts, "fases": K.FASES, "textos": t["txt"]}
    docs = "".join(f'<li><a href="/docs/{f}">{E(es_n if es else en_n)}</a></li>' for f, en_n, es_n in DOCS)
    faq = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in t["faq"])
    fases = "".join(f"<li><strong>{E(a)}.</strong> {E(b)}</li>" for a, b in t["fases"])
    ld = {"@context": "https://schema.org", "@type": "Service", "name": t["title"], "description": t["desc"], "audience": {"@type": "BusinessAudience", "name": t["kick"]},
          "provider": {"@type": "Person", "name": "Jeremy López", "email": MAIL}}
    case = f'{P13}{"/es/evidencias-soc2/" if es else "/soc2-evidence/"}'
    return head(lang, t) + f"""<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head>
<body><a class="skip" href="#main">{t["skip"]}</a>
<header class="hallmark"><div class="bar"><span class="tag">{t["tag"]}</span><a href="{t["other"]}" hreflang="{"es" if lang == "en" else "en"}" lang="{"es" if lang == "en" else "en"}">{t["ol"]}</a></div>
<div class="hero"><p class="kick">{t["kick"]}</p><h1>{E(t["h1"])}</h1><p class="lead-h">{E(t["hero"])}</p>
<div class="pacto"><div class="col firma"><h2>{t["col_f"]}</h2><ul>{"".join(f"<li>{E(x)}</li>" for x in t["f"])}</ul></div>
<div class="costura" aria-hidden="true"></div><div class="col jeremy"><h2>{t["col_j"]}</h2><ul>{"".join(f"<li>{E(x)}</li>" for x in t["j"])}</ul></div></div>
<p class="prueba-h">{t["prueba"]}</p><dl class="metricas">{metricas}</dl><p><a class="cta" href="{case}">{t["case_l"]}</a></p></div></header>
<main id="main" class="wrap">
<section aria-labelledby="h-do"><h2 id="h-do">{t["do_h"]}</h2><div class="dos"><ul class="si">{"".join(f"<li>{E(x)}</li>" for x in t["do"])}</ul><ul class="no">{"".join(f"<li>{E(x)}</li>" for x in t["dont"])}</ul></div></section>
<section aria-labelledby="h-fases"><h2 id="h-fases">{t["fases_h"]}</h2><ol class="fases">{fases}</ol></section>
<section id="estimar" aria-labelledby="h-est"><h2 id="h-est">{t["est_h"]}</h2><p class="lead">{E(t["est_p"])}</p>
<div class="est"><form id="estimador" class="form-est">{form}<button class="cta" type="submit">{t["est_btn"]}</button></form><div class="est-out" aria-live="polite">{salida}</div></div>
<script type="application/json" id="datos-estimador">{json.dumps(datos, ensure_ascii=False).replace("</", "<\\/")}</script></section>
<section aria-labelledby="h-tar"><h2 id="h-tar">{t["tarifa_h"]}</h2><ul class="note">{"".join(f"<li>{E(x)}</li>" for x in t["tarifa"])}</ul></section>
<section aria-labelledby="h-acc"><h2 id="h-acc">{t["acc_h"]}</h2><ul class="note">{"".join(f"<li>{E(x)}</li>" for x in t["acc"])}</ul></section>
<section aria-labelledby="h-docs"><h2 id="h-docs">{t["docs_h"]}</h2><ul>{docs}</ul></section>
<section aria-labelledby="h-faq"><h2 id="h-faq">{t["faq_h"]}</h2>{faq}</section>
<section id="contacto" aria-labelledby="h-c" class="cierre"><h2 id="h-c">{t["cta_h"]}</h2><p class="lead">{E(t["cta_p"])}</p><p class="acciones"><a class="cta" href="{CAL}">{t["cta"]}</a><a class="cta sec" href="mailto:{MAIL}">{MAIL}</a></p></section>
</main><footer class="wrap"><p>{E(t["foot"])} · <a href="{REPO}">GitHub</a></p></footer><script src="/estimador.js"></script></body></html>"""


def main():
    if SITE.exists():
        shutil.rmtree(SITE)
    for d in ("soc2-readiness", "es/preparacion-soc2", "docs"):
        (SITE / d).mkdir(parents=True, exist_ok=True)
    shutil.copytree(ROOT / "web" / "fonts", SITE / "fonts")
    for f in ("site.css", "estimador.js", "favicon.svg", "vercel.json"):
        shutil.copy(ROOT / "web" / f, SITE / f)
    if (ROOT / "web" / "og.png").exists():
        shutil.copy(ROOT / "web" / "og.png", SITE / "og.png")
    for f, *_ in DOCS:
        shutil.copy(ROOT / "negocio" / f, SITE / "docs" / f)
    for lang, rutas in (("en", ("", "soc2-readiness")), ("es", ("es", "es/preparacion-soc2"))):
        for r in rutas:
            (SITE / r).mkdir(parents=True, exist_ok=True)
            (SITE / r / "index.html").write_text(page(lang), encoding="utf-8")
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {URL}/sitemap.xml\n", encoding="utf-8")
    (SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                      + "".join(f"<url><loc>{URL}{p}</loc></url>" for p in ("/soc2-readiness/", "/es/preparacion-soc2/")) + "</urlset>\n", encoding="utf-8")
    print("site/ listo:", sum(1 for _ in SITE.rglob("*") if _.is_file()), "archivos")


if __name__ == "__main__":
    main()
    import seo  # SEO: og/twitter/JSON-LD que falten (scripts/seo.py)
    print("SEO completado en", seo.completar(ROOT), "páginas")
