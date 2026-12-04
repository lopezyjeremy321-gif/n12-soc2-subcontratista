---
title: "SOC 2 readiness on AWS for CPA firms | Jeiperd"
description: "For small CPA firms and vCISO consultancies: an AWS engineer does your clients' SOC 2 readiness under your brand, billed by the hour. Book a 15-min call."
url: "https://n12-soc2-subcontratista.vercel.app/soc2-readiness/"
lang: "en"
updated: "2026-12-04"
---

## What I do and what I don't

- AWS gap assessment mapped to the Trust Services Criteria (CC6, CC7, CC8, A1, C1)
- Hardening with OpenTofu/Terraform: CloudTrail, GuardDuty, Config, Security Hub, S3 Block Public Access, encryption, backups
- Weekly evidence with GitHub Actions and OIDC (no long-lived keys), CSV for Vanta/Drata evidence upload
- Policy templates (EN/ES) adapted with the client, each linked to its controls
- Observation-period support for Type II

- The audit, the SOC 2 report or any opinion: only a CPA firm issues it
- Selling to your clients or contacting them without you
- Legal advice or promises about the audit result
- Anything with root credentials or long-lived keys

## Phases and acceptance criteria

- **Kickoff.** Client deploys the read-only role; first collection proves every call was read-only.
- **Gap assessment.** Dated evidence folder, per-criterion template with status and effort, prioritized list.
- **IaC remediation.** Every change by PR with the plan attached; 0 unintended public resources at the end.
- **Automated evidence.** Three consecutive weekly runs without errors.
- **Policies.** Five templates adapted and signed by the client's leadership.
- **Observation (Type II).** No technical control failing more than 2 weeks without an approved change.

## Estimate an engagement

For your firm's planning. Hours are my opening estimates; the rate is whatever we agree within US$25–40/h. Nothing is sent: the button opens an email.

Gap assessment—

IaC remediation—

Automated evidence—

Policies—

Observation-period support—

Total hours—

Rate—

Cost to your firm—

Timeline—

## Rate

- Hourly, agreed with your firm per engagement, within US$25–40/h.
- A not-to-exceed estimate per phase; I warn before passing 80% of it.
- Invoiced to your firm, never to your client, every two weeks or monthly.

## Access and safety

- Read-only role (AWS-managed SecurityAudit + ViewOnlyAccess) with ExternalId and MFA, created by the client: CloudFormation template in the P13 repo.
- No customer data leaves the client's account; evidence lives where your firm says.
- Destructive steps (deleting keys, retiring databases) are listed one by one and approved in writing.
- At the end: the client deletes the role and I confirm in writing that local copies were deleted.

## Documents for your firm

- [Subcontractor agreement (template, EN/ES)](https://n12-soc2-subcontratista.vercel.app/docs/ACUERDO-SUBCONTRATACION.md)
- [Gap assessment template by Trust Services Criteria](https://n12-soc2-subcontratista.vercel.app/docs/DIAGNOSTICO-BRECHAS.md)
- [Phased project plan with acceptance criteria](https://n12-soc2-subcontratista.vercel.app/docs/PLAN-PROYECTO.md)
- [Notes on Vanta, Drata and Secureframe partner programs (Spanish)](https://n12-soc2-subcontratista.vercel.app/docs/PROGRAMAS-PARTNERS.md)

## Questions

### We are the client's auditor. Can you still help?

That depends on your independence rules, and you decide. If remediation by your firm's subcontractor is a problem, I can work for the readiness consultancy instead, or you can refer the client.

### Do you work with Vanta or Drata?

Yes, as a complement: I fix AWS so the platform's checks pass, and I export a CSV to upload as evidence. It is not a native integration.

### Why should we trust someone abroad with client access?

You don't have to trust me with much: the role is read-only, changes go through pull requests your client approves, and everything is in writing. Start with one small gap assessment.

### What hours do you work?

Dominican Republic, UTC-4: the same as US Eastern daylight time, one hour ahead in winter.

### How much does it cost a small CPA firm to subcontract the AWS side of a SOC 2 readiness engagement?

It is billed hourly at a rate agreed with your firm per engagement, within US$25-40 an hour, with a not-to-exceed estimate per phase and a warning before passing 80% of it. It is invoiced to your firm, never to your client.

### Can a white-label SOC 2 readiness subcontractor issue the SOC 2 report for my client?

No. Only a CPA firm performs the audit and issues the SOC 2 report or any opinion; this is technical readiness work only, with no legal advice or promises about the audit result.

### What access does a SOC 2 subcontractor need to my client's AWS account?

A read-only role (AWS-managed SecurityAudit and ViewOnlyAccess) with ExternalId and MFA, created by the client. Changes happen only by reviewed pull request with written approval, never with root credentials or long-lived keys.

### What does an AWS SOC 2 gap assessment deliver to the CPA firm?

A dated evidence folder with a SHA-256 manifest, a template per Trust Services Criterion (CC6, CC7, CC8, A1, C1) with status and effort, and a prioritized list.

### Which AWS controls are hardened as code during SOC 2 remediation?

CloudTrail, GuardDuty, Config, Security Hub, S3 Block Public Access, encryption and backups, using OpenTofu or Terraform. Every change goes by pull request with the plan attached, and the phase ends with 0 unintended public resources.

### Do you support the observation period of a SOC 2 Type II engagement?

Yes. Observation-period support is included as a phase, with weekly evidence from GitHub Actions and OIDC; its acceptance criterion is no technical control failing more than 2 weeks without an approved change.

### What is the difference between SOC 2 Type I and Type II when my client runs on AWS?

Type I looks at whether controls are designed properly at one point in time; Type II looks at whether they operated over an observation period. The estimator lets your firm pick either, and for Type II it adds 3 to 12 months of observation support.

### Will my client know that a subcontractor is doing the AWS work for my firm?

Only if you want them to. Every report and document carries your firm's brand, and my name appears only where you choose, for example as prepared by. I talk to your client only through your firm or with its knowledge.

### Can a white-label subcontractor sell to my firm's client directly after the engagement?

No. The subcontractor agreement says the client belongs to your firm: I don't sell to them directly and I don't solicit them during the agreement or for 12 months after it ends.

### Who invoices the end client and when does the subcontractor get paid?

Your firm invoices its own client however it wants. I invoice your firm every two weeks or monthly, with payment due within 30 days.

### What happens if a SOC 2 remediation phase takes longer than the estimate?

Each phase has a not-to-exceed estimate, and I warn your firm before passing 80% of it. Your firm then decides whether to extend the phase, narrow the scope or stop there.

### Does it matter if my client's AWS account isn't managed with infrastructure as code yet?

Yes, it changes the hours. The estimator asks this because remediation takes longer when nothing is in code yet; in both cases changes end up in an OpenTofu or Terraform module with a reviewed plan.

### Does the SOC 2 gap assessment cover laptops, HR processes and vendors, or only AWS?

The technical work covers AWS. Controls outside AWS, such as devices, HR and vendors, appear in the gap template only as document or process evidence for the client to provide; they are out of scope otherwise.

### Which Trust Services Criteria does the gap assessment template list?

CC1 to CC9 plus A1 (availability) and C1 (confidentiality). Each row has the technical evidence behind it when it comes from AWS, a status, an effort size, an owner and a note.

### How can SOC 2 evidence be collected every week without long-lived AWS access keys?

With a weekly GitHub Actions workflow that signs in to AWS through OIDC, so it gets short-lived credentials on each run. It lives in the client's private repository.

### Where are the SOC 2 evidence files stored, and does customer data leave the AWS account?

Evidence lives where your firm says: its portal or the client's private repository. No customer data is copied out of the client's account.

### What is a SHA-256 manifest in a SOC 2 evidence folder and why is it useful?

It is a list of every evidence file with its SHA-256 hash. Anyone can recompute the hashes later and see whether a file was changed after the date it was collected.

### How can my firm check that the subcontractor only made read-only calls during kickoff?

Kickoff only passes when the collector runs with the client's role and its report says N calls, all read-only. The client can also review those calls in its own CloudTrail logs.

### Why does a cross-account audit role in AWS need an ExternalId?

The ExternalId is a value the role's trust policy checks before allowing access. It protects against the confused deputy problem, where a third party could trick a vendor into using its access on the wrong account.

### Who creates the read-only AWS role for the SOC 2 engagement, and how?

The client creates it, by deploying a CloudFormation template published in the public P13 repository. Nobody needs to send me credentials.

### What happens to the AWS access when the SOC 2 readiness engagement ends?

The client deletes the auditor role stack, which removes my access, and I confirm in writing that my encrypted local working copies were deleted, within 30 days of the end of the statement of work.

### How are risky changes like deleting access keys or retiring a database handled?

They are listed one by one and applied only after written approval. Every other change also goes by pull request with the plan attached and needs written approval from the client and your firm.

### What did the P13 case study measure, and is it a real client?

P13 is a simulated AWS account, not a client. On it, the collector checked 25 controls, detected 18 of 18 seeded failures, moved passing controls from 4% to 96% and unintended public resources from 3 to 0.

### Can my firm look at the infrastructure as code and evidence scripts before hiring?

Yes. The reusable base of IaC and scripts is the public P13 repository. For each engagement, the client's copy goes into a private repository created for that engagement.

### How long does SOC 2 readiness on AWS usually take with a subcontractor?

It depends on accounts, regions and failing controls. As an example from the estimator, 2 accounts, 2 regions and 18 failing controls with IaC came to 74 hours, about 4 weeks of project, plus 6 months of Type II observation.

### My client has several AWS accounts and regions; how does that change the hours?

The gap assessment and evidence setup grow with each extra account and region, and remediation grows with the number of failing controls and accounts. The estimator on the page shows the hours per phase for your case.

### Does the SOC 2 estimator on the page send or store my client's information?

No. It calculates in your browser, and the button only opens an email with the scope so you decide what to send.

### Which security policies are drafted for the client during SOC 2 readiness?

Five templates: access, logging, change management, backups, and encryption and network. They are adapted with the client, linked to their controls and approved by the client's leadership.

### What are the acceptance criteria for the automated evidence phase?

Three consecutive weekly runs without errors, with your firm receiving or downloading the evidence folder.

### Can you enable MFA on the root user of my client's AWS account?

No, I never use root credentials. If root MFA is missing, it stays on the list of remaining failures with an owner and a date, and the client fixes it.

### How is physical access (CC6.4) handled when everything runs on AWS?

It is usually inherited from AWS. The gap template points to AWS's own SOC 2 report, which the client can download from AWS Artifact.

### Does the subcontractor carry professional liability insurance?

The agreement requires me to tell your firm in writing whether I carry professional liability insurance and with what limit. Your firm then decides whether that is enough, so ask before signing.

### How is liability limited in the subcontractor agreement?

The template limits it to the fees paid under the affected statement of work in the previous 3 months, with no indirect damages. It is a template, not legal advice; have your lawyer review it.

### Can my firm use its own subcontractor agreement instead of yours?

Yes. Many firms have their own; the template in the documents is for firms that don't, in English and Spanish, and should be reviewed by a lawyer.

### How does my firm end the subcontracting arrangement if it stops making sense?

Either party can end it with 15 days' notice. Open work is handed over with all the IaC, scripts and evidence.

### Do you work with vCISO consultancies as well as CPA firms?

Yes. The service is for small CPA firms and vCISO consultancies that run the SOC 2 engagement and need the AWS technical work done under their brand.

### I'm a startup that needs SOC 2; can I hire you directly?

No. I only work as a subcontractor to CPA firms and vCISO consultancies, never selling directly to startups. Ask your readiness consultant or firm whether they subcontract the AWS side.

### Does this SOC 2 readiness service cover Azure or Google Cloud?

No. The service, its controls and its evidence scripts are scoped to AWS accounts.

### What do the AWS SecurityAudit and ViewOnlyAccess policies allow?

Both are AWS-managed read-only policies. SecurityAudit reads security configuration, and ViewOnlyAccess lists resources and their basic settings; neither allows changing anything.

### Could SOC 2 hardening break my client's production environment?

Any change can have side effects, so nothing is applied blind: each change is a pull request with the plan attached, reviewed and approved in writing, and destructive steps are approved one by one.

### What does zero unintended public resources mean after remediation?

A new collection after the IaC phase finds no S3 bucket, database or security group exposed to the internet that nobody intended to expose. It is an acceptance criterion of that phase.

### How is configuration drift handled during a SOC 2 Type II observation period?

With a weekly evidence review, a quarterly access review and fixes for whatever drifted. A technical control can't stay failing more than 2 weeks without an approved change explaining it.

### What is a quarterly access review and who schedules it?

It is a periodic check of who has access to what, backed by an access review export. It is scheduled during the policies phase and supports criterion CC6.2 on provisioning and deprovisioning users.

### Why do CloudTrail and AWS Config matter for SOC 2 on AWS?

CloudTrail records API activity and AWS Config records configuration changes. In the gap template they back monitoring (CC7.2) and change management (CC8.1).

### Is GuardDuty enough to cover malicious software controls in SOC 2?

Not on its own. GuardDuty supports CC6.8 in the cloud account, but protection of employee devices is separate evidence the client provides.

### Which encryption settings are checked during the AWS gap assessment?

S3 default encryption, EBS default encryption, RDS encryption, KMS key rotation and S3 TLS-only access, among others, mapped to CC6.1, CC6.7 and C1.

### What backup and availability checks support the A1 criteria on AWS?

A backup plan, RDS backups kept 7 days and S3 versioning, plus a record of a restore test that the client documents.

### How does my firm start with one client without a big commitment?

With one read-only gap assessment for one of your clients, at the hourly rate we agree. You can book a 15-minute call or write to jeremy@jeiperdservices.com.

### What does my firm receive at the close of the engagement?

All the IaC, scripts and evidence, handed to your firm and the client, so nothing depends on me continuing.

### In which languages can you work with my firm and its client?

English and Spanish. The page, the subcontractor agreement and the policy templates are available in both.

## Let's start small

One read-only gap assessment for one of your clients, at the rate we agree.

[Book 15 minutes](https://cal.com/viralclip-studio/15min) · [jeremy@jeiperdservices.com](mailto:jeremy@jeiperdservices.com)
