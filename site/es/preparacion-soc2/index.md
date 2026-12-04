---
title: "Preparación SOC 2 en AWS para firmas CPA | Jeiperd"
description: "Para firmas CPA y consultoras vCISO: un ingeniero de AWS hace la preparación técnica SOC 2 de sus clientes con su marca, por hora. Agende 15 minutos."
url: "https://n12-soc2-subcontratista.vercel.app/es/preparacion-soc2/"
lang: "es"
updated: "2026-12-04"
---

## Qué hago y qué no

- Diagnóstico de brechas de AWS mapeado a los Trust Services Criteria (CC6, CC7, CC8, A1, C1)
- Endurecimiento con OpenTofu/Terraform: CloudTrail, GuardDuty, Config, Security Hub, bloqueo de acceso público de S3, cifrado, copias
- Evidencias semanales con GitHub Actions y OIDC (sin claves de larga duración), CSV para subir como evidencia a Vanta/Drata
- Plantillas de políticas (ES/EN) adaptadas con el cliente, cada una enlazada a sus controles
- Acompañamiento del periodo de observación del Type II

- La auditoría, el informe SOC 2 o cualquier opinión: solo una firma CPA lo emite
- Venderle a sus clientes o contactarlos sin ustedes
- Asesoría legal o promesas sobre el resultado de la auditoría
- Nada con credenciales root ni claves de larga duración

## Fases y criterios de aceptación

- **Arranque.** El cliente despliega el rol de solo lectura; la primera recolección demuestra que todas las llamadas fueron de lectura.
- **Diagnóstico de brechas.** Carpeta de evidencias fechada, plantilla por criterio con estado y esfuerzo, lista priorizada.
- **Remediación con IaC.** Cada cambio por PR con el plan adjunto; 0 recursos públicos no intencionados al final.
- **Evidencias automáticas.** Tres ejecuciones semanales seguidas sin errores.
- **Políticas.** Cinco plantillas adaptadas y firmadas por la dirección del cliente.
- **Observación (Type II).** Ningún control técnico fallando más de 2 semanas sin un cambio aprobado.

## Estime un encargo

Para la planificación de su firma. Las horas son mis estimaciones de apertura; la tarifa es la que acordemos dentro de US$25–40/h. No se envía nada: el botón abre un correo.

Diagnóstico de brechas—

Remediación con IaC—

Evidencias automáticas—

Políticas—

Acompañamiento del periodo de observación—

Horas totales—

Tarifa—

Costo para su firma—

Plazo—

## Tarifa

- Por hora, acordada con su firma en cada encargo, dentro de US$25–40/h.
- Una estimación máxima por fase; aviso antes de pasar el 80 %.
- Se factura a su firma, nunca a su cliente, cada dos semanas o cada mes.

## Acceso y seguridad

- Rol de solo lectura (SecurityAudit + ViewOnlyAccess administradas por AWS) con ExternalId y MFA, creado por el cliente: plantilla de CloudFormation en el repo de P13.
- Ningún dato de clientes sale de la cuenta del cliente; las evidencias se guardan donde diga su firma.
- Los pasos destructivos (borrar claves, retirar bases de datos) se listan uno a uno y se aprueban por escrito.
- Al terminar: el cliente borra el rol y yo confirmo por escrito que borré las copias locales.

## Documentos para su firma

- [Acuerdo de subcontratación (plantilla, EN/ES)](https://n12-soc2-subcontratista.vercel.app/docs/ACUERDO-SUBCONTRATACION.md)
- [Plantilla de diagnóstico de brechas por Trust Services Criteria](https://n12-soc2-subcontratista.vercel.app/docs/DIAGNOSTICO-BRECHAS.md)
- [Plan de proyecto por fases con criterios de aceptación](https://n12-soc2-subcontratista.vercel.app/docs/PLAN-PROYECTO.md)
- [Notas sobre los programas de partners de Vanta, Drata y Secureframe](https://n12-soc2-subcontratista.vercel.app/docs/PROGRAMAS-PARTNERS.md)

## Preguntas

### Somos los auditores del cliente. ¿Puede ayudar igual?

Depende de sus reglas de independencia, y lo deciden ustedes. Si la remediación por un subcontratista de su firma es un problema, puedo trabajar para la consultora de preparación, o ustedes refieren al cliente.

### ¿Trabaja con Vanta o Drata?

Sí, como complemento: arreglo AWS para que pasen los controles de la plataforma y exporto un CSV para subir como evidencia. No es una integración nativa.

### ¿Por qué confiar acceso de un cliente a alguien en el extranjero?

No hace falta confiar mucho: el rol es de solo lectura, los cambios van por pull requests que aprueba su cliente y todo queda por escrito. Empiecen con un diagnóstico pequeño.

### ¿En qué horario trabaja?

República Dominicana, UTC-4: igual que la hora del Este de EE. UU. en verano, una hora más en invierno.

### ¿Cuánto le cuesta a una firma CPA pequeña subcontratar la parte de AWS de un encargo de preparación SOC 2?

Se cobra por hora, a una tarifa acordada con su firma en cada encargo dentro de US$25-40 la hora, con una estimación máxima por fase y aviso antes de pasar el 80 %. Se factura a su firma, nunca a su cliente.

### ¿Un subcontratista de preparación SOC 2 en marca blanca puede emitir el informe SOC 2 de mi cliente?

No. Solo una firma CPA realiza la auditoría y emite el informe SOC 2 o cualquier opinión; esto es solo preparación técnica, sin asesoría legal ni promesas sobre el resultado de la auditoría.

### ¿Qué acceso necesita un subcontratista SOC 2 a la cuenta de AWS de mi cliente?

Un rol de solo lectura (SecurityAudit y ViewOnlyAccess administradas por AWS) con ExternalId y MFA, creado por el cliente. Los cambios solo van por pull request revisado y con aprobación escrita, nunca con credenciales root ni claves de larga duración.

### ¿Qué entrega a la firma CPA un diagnóstico de brechas SOC 2 en AWS?

Una carpeta de evidencias fechada con manifiesto SHA-256, una plantilla por Trust Services Criteria (CC6, CC7, CC8, A1, C1) con estado y esfuerzo, y una lista priorizada.

### ¿Qué controles de AWS se endurecen como código en la remediación para SOC 2?

CloudTrail, GuardDuty, Config, Security Hub, bloqueo de acceso público de S3, cifrado y copias, con OpenTofu o Terraform. Cada cambio va por pull request con el plan adjunto, y la fase termina con 0 recursos públicos no intencionados.

### ¿Acompañan el periodo de observación de un encargo SOC 2 Type II?

Sí. El acompañamiento del periodo de observación es una fase propia, con evidencias semanales con GitHub Actions y OIDC; su criterio de aceptación es que ningún control técnico falle más de 2 semanas sin un cambio aprobado.

### ¿Qué diferencia hay entre SOC 2 Type I y Type II cuando mi cliente está en AWS?

Type I revisa si los controles están bien diseñados en un momento dado; Type II revisa si funcionaron durante un periodo de observación. El estimador permite elegir cualquiera y, para Type II, suma de 3 a 12 meses de acompañamiento.

### ¿Mi cliente sabrá que un subcontratista hace el trabajo de AWS para mi firma?

Solo si usted quiere. Cada informe y documento lleva la marca de su firma, y mi nombre aparece solo donde usted decida, por ejemplo como preparado por. Hablo con su cliente solo a través de su firma o con su conocimiento.

### ¿Un subcontratista en marca blanca puede venderle directamente a mi cliente después del encargo?

No. El acuerdo de subcontratación dice que el cliente es de su firma: no le vendo directamente ni le ofrezco servicios durante el acuerdo ni en los 12 meses siguientes.

### ¿Quién le factura al cliente final y cuándo cobra el subcontratista?

Su firma le factura a su cliente como quiera. Yo le facturo a su firma cada dos semanas o cada mes, con pago a 30 días.

### ¿Qué pasa si una fase de remediación SOC 2 tarda más de lo estimado?

Cada fase tiene una estimación máxima y aviso a su firma antes de pasar el 80 %. Su firma decide entonces si amplía la fase, reduce el alcance o se detiene ahí.

### ¿Importa que la cuenta de AWS de mi cliente aún no use infraestructura como código?

Sí, cambia las horas. El estimador lo pregunta porque la remediación tarda más si nada está en código; en ambos casos los cambios terminan en un módulo de OpenTofu o Terraform con un plan revisado.

### ¿El diagnóstico de brechas SOC 2 cubre equipos, recursos humanos y proveedores, o solo AWS?

El trabajo técnico cubre AWS. Los controles fuera de AWS, como equipos, RR. HH. y proveedores, aparecen en la plantilla solo como evidencia documental o de proceso que aporta el cliente; por lo demás quedan fuera del alcance.

### ¿Qué Trust Services Criteria incluye la plantilla de diagnóstico de brechas?

De CC1 a CC9, más A1 (disponibilidad) y C1 (confidencialidad). Cada fila tiene la evidencia técnica que la respalda cuando sale de AWS, un estado, un tamaño de esfuerzo, un responsable y una nota.

### ¿Cómo se recogen evidencias SOC 2 cada semana sin claves de acceso de AWS de larga duración?

Con un flujo semanal de GitHub Actions que entra en AWS mediante OIDC, así obtiene credenciales temporales en cada ejecución. Vive en el repositorio privado del cliente.

### ¿Dónde se guardan las evidencias SOC 2 y salen datos de clientes de la cuenta de AWS?

Las evidencias se guardan donde diga su firma: su portal o el repositorio privado del cliente. No se copian datos de clientes fuera de la cuenta.

### ¿Qué es un manifiesto SHA-256 en una carpeta de evidencias SOC 2 y para qué sirve?

Es una lista de cada archivo de evidencia con su hash SHA-256. Cualquiera puede recalcular los hashes después y ver si un archivo cambió tras la fecha en que se recogió.

### ¿Cómo comprueba mi firma que el subcontratista solo hizo llamadas de lectura en el arranque?

El arranque solo se da por bueno cuando el recolector corre con el rol del cliente y su informe dice N llamadas, todas de lectura. El cliente también puede revisar esas llamadas en su propio CloudTrail.

### ¿Por qué un rol de auditoría entre cuentas de AWS necesita un ExternalId?

El ExternalId es un valor que la política de confianza del rol comprueba antes de dar acceso. Protege contra el problema del adjunto confundido, en el que un tercero podría hacer que un proveedor use su acceso en la cuenta equivocada.

### ¿Quién crea el rol de solo lectura de AWS para el encargo SOC 2 y cómo?

Lo crea el cliente, desplegando una plantilla de CloudFormation publicada en el repositorio público P13. Nadie tiene que enviarme credenciales.

### ¿Qué pasa con el acceso a AWS cuando termina el encargo de preparación SOC 2?

El cliente elimina la pila del rol de auditor, con lo que se retira mi acceso, y confirmo por escrito que borré mis copias locales cifradas, dentro de los 30 días siguientes al fin de la orden de trabajo.

### ¿Cómo se manejan cambios arriesgados como borrar claves de acceso o retirar una base de datos?

Se listan uno a uno y solo se aplican con aprobación escrita. Todos los demás cambios también van por pull request con el plan adjunto y necesitan aprobación escrita del cliente y de su firma.

### ¿Qué midió el caso de estudio P13 y es un cliente real?

P13 es una cuenta de AWS simulada, no un cliente. En ella el recolector revisó 25 controles, detectó 18 de 18 fallos sembrados, subió los controles que pasan del 4 % al 96 % y bajó los recursos públicos no intencionados de 3 a 0.

### ¿Puede mi firma ver la infraestructura como código y los scripts de evidencias antes de contratar?

Sí. La base reutilizable de IaC y scripts es el repositorio público P13. En cada encargo, la copia del cliente va en un repositorio privado creado para ese encargo.

### ¿Cuánto suele tardar la preparación SOC 2 en AWS con un subcontratista?

Depende de cuentas, regiones y controles fallando. Como ejemplo del estimador, 2 cuentas, 2 regiones y 18 controles fallando con IaC dieron 74 horas, unas 4 semanas de proyecto, más 6 meses de observación Type II.

### Mi cliente tiene varias cuentas y regiones de AWS; ¿cómo cambia eso las horas?

El diagnóstico y la puesta en marcha de evidencias crecen con cada cuenta y región extra, y la remediación crece con los controles fallando y las cuentas. El estimador de la página muestra las horas por fase para su caso.

### ¿El estimador SOC 2 de la página envía o guarda los datos de mi cliente?

No. Calcula en su navegador y el botón solo abre un correo con el alcance, para que usted decida qué enviar.

### ¿Qué políticas de seguridad se redactan para el cliente en la preparación SOC 2?

Cinco plantillas: acceso, registro, gestión de cambios, copias de seguridad, y cifrado y red. Se adaptan con el cliente, se enlazan a sus controles y las aprueba la dirección del cliente.

### ¿Cuáles son los criterios de aceptación de la fase de evidencias automáticas?

Tres ejecuciones semanales seguidas sin errores, y que su firma reciba o descargue la carpeta de evidencias.

### ¿Puede activar la MFA del usuario root de la cuenta de AWS de mi cliente?

No, nunca uso credenciales root. Si falta la MFA del root, queda en la lista de fallos pendientes con responsable y fecha, y la corrige el cliente.

### ¿Cómo se trata el acceso físico (CC6.4) cuando todo corre en AWS?

Normalmente se hereda de AWS. La plantilla de diagnóstico remite al informe SOC 2 de la propia AWS, que el cliente puede descargar desde AWS Artifact.

### ¿El subcontratista tiene seguro de responsabilidad profesional?

El acuerdo me obliga a informar por escrito a su firma si tengo seguro de responsabilidad profesional y con qué límite. Su firma decide si basta, así que pregúntelo antes de firmar.

### ¿Cómo se limita la responsabilidad en el acuerdo de subcontratación?

La plantilla la limita a lo pagado por la orden de trabajo afectada en los 3 meses anteriores, sin daños indirectos. Es una plantilla, no asesoría legal; que la revise su abogado.

### ¿Puede mi firma usar su propio contrato de subcontratación en vez del suyo?

Sí. Muchas firmas tienen el suyo; la plantilla de los documentos es para las que no, en inglés y español, y conviene que la revise un abogado.

### ¿Cómo termina mi firma la subcontratación si deja de tener sentido?

Cualquiera de las partes puede terminarla con 15 días de aviso. El trabajo abierto se entrega con toda la IaC, los scripts y las evidencias.

### ¿Trabaja también con consultoras vCISO además de firmas CPA?

Sí. El servicio es para firmas CPA pequeñas y consultoras vCISO que llevan el encargo SOC 2 y necesitan el trabajo técnico de AWS hecho con su marca.

### Soy una startup que necesita SOC 2; ¿puedo contratarle directamente?

No. Solo trabajo como subcontratista de firmas CPA y consultoras vCISO, nunca en venta directa a startups. Pregunte a su consultora o firma si subcontrata la parte de AWS.

### ¿Este servicio de preparación SOC 2 cubre Azure o Google Cloud?

No. El servicio, sus controles y sus scripts de evidencias están pensados para cuentas de AWS.

### ¿Qué permiten las políticas SecurityAudit y ViewOnlyAccess de AWS?

Ambas son políticas de solo lectura administradas por AWS. SecurityAudit lee la configuración de seguridad y ViewOnlyAccess lista recursos y su configuración básica; ninguna permite cambiar nada.

### ¿El endurecimiento para SOC 2 puede romper el entorno de producción de mi cliente?

Cualquier cambio puede tener efectos, por eso nada se aplica a ciegas: cada cambio es un pull request con el plan adjunto, revisado y aprobado por escrito, y los pasos destructivos se aprueban uno a uno.

### ¿Qué significa cero recursos públicos no intencionados tras la remediación?

Que una nueva recolección después de la fase de IaC no encuentra ningún bucket S3, base de datos o grupo de seguridad expuesto a internet sin que nadie lo quisiera. Es un criterio de aceptación de esa fase.

### ¿Cómo se manejan los desvíos de configuración durante el periodo de observación de SOC 2 Type II?

Con revisión semanal de evidencias, revisión trimestral de accesos y corrección de lo que se haya desviado. Ningún control técnico puede seguir fallando más de 2 semanas sin un cambio aprobado que lo explique.

### ¿Qué es una revisión trimestral de accesos y quién la programa?

Es una comprobación periódica de quién tiene acceso a qué, respaldada por una exportación de revisión de accesos. Se programa en la fase de políticas y sostiene el criterio CC6.2 sobre altas y bajas de usuarios.

### ¿Por qué importan CloudTrail y AWS Config para SOC 2 en AWS?

CloudTrail registra la actividad de la API y AWS Config registra los cambios de configuración. En la plantilla de diagnóstico respaldan el monitoreo (CC7.2) y la gestión de cambios (CC8.1).

### ¿GuardDuty basta para cubrir los controles de software malicioso de SOC 2?

Por sí solo, no. GuardDuty respalda CC6.8 en la cuenta de la nube, pero la protección de los equipos de los empleados es una evidencia aparte que aporta el cliente.

### ¿Qué ajustes de cifrado se revisan en el diagnóstico de brechas de AWS?

Cifrado por defecto de S3 y de EBS, cifrado de RDS, rotación de claves KMS y acceso solo por TLS a S3, entre otros, enlazados a CC6.1, CC6.7 y C1.

### ¿Qué revisiones de copias y disponibilidad respaldan los criterios A1 en AWS?

Un plan de copias, copias de RDS guardadas 7 días y versionado de S3, más el acta de una prueba de restauración que documenta el cliente.

### ¿Cómo empieza mi firma con un solo cliente sin un gran compromiso?

Con un diagnóstico de brechas de solo lectura para uno de sus clientes, a la tarifa por hora que acordemos. Puede reservar una llamada de 15 minutos o escribir a jeremy@jeiperdservices.com.

### ¿Qué recibe mi firma al cierre del encargo?

Toda la IaC, los scripts y las evidencias, entregados a su firma y al cliente, para que nada dependa de que yo siga.

### ¿En qué idiomas puede trabajar con mi firma y su cliente?

Inglés y español. La página, el acuerdo de subcontratación y las plantillas de políticas están en ambos idiomas.

## Empecemos por algo pequeño

Un diagnóstico de solo lectura para uno de sus clientes, a la tarifa que acordemos.

[Agendar 15 minutos](https://cal.com/viralclip-studio/15min) · [jeremy@jeiperdservices.com](mailto:jeremy@jeiperdservices.com)
