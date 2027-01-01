<p align="center">
  <a href="https://mrgreen.sh/"><img width="100%" src="assets/mrgreen.png" alt="MrGreen · Full-stack AI for cybersecurity · Scout, Sentinel, Builder and Auditor"></a>
</p>

<p align="center">
  <a href="https://mrgreen.sh/"><img src="assets/mrgreen-avatar.png" width="28" height="28" align="absmiddle" alt="MrGreen"></a> &nbsp;
  <a href="https://mrgreen.sh/hiring"><strong>Enterprise</strong></a> ·
  <a href="https://chat.mrgreen.sh/">Chat</a> ·
  <a href="https://docs.mrgreen.sh/en/">API</a> ·
  <a href="https://github.com/mrgreen-hq/bloodcode">BloodCode</a> ·
  <a href="https://github.com/mrgreen-hq" title="Español">ES</a>
</p>

**MrGreen is a full-stack AI cybersecurity company.** We connect specialized language models and teams of AI agents to the tools security teams already use. We help engineering, IT and security operations teams understand what's exposed, decide what to fix first and verify that a fix works.

[Our platform](https://mrgreen.sh/#what-is-mrgreen) · [Sample report](https://mrgreen.sh/sample-report?plan=signal) · [Plan a mission](https://mrgreen.sh/hiring#brief)

## Agents and analysts working on the same case

[**MrGreen Team**](https://mrgreen.sh/hiring#enterprise) coordinates [four specialist agents](https://mrgreen.sh/#crew). Depending on the integrations you approve, you can assign tasks through Slack, Microsoft Teams or email.

- **Scout** identifies assets and their owners.
- **Auditor** connects evidence to risk.
- **Builder** proposes fixes and automates tasks.
- **Sentinel** triages alerts and tracks changes.

[**MrGreen WorkBench**](https://mrgreen.sh/hiring#workbench) pairs a specialized cybersecurity model with a runtime that coordinates approved plugins. Analysts choose the evidence and decide which changes to apply.

> **Demo case MG-024** · A Finance account with read-only access can now edit files. Sentinel flags the change. An analyst checks for approval. Builder proposes restoring read-only access and Auditor drafts the report. The case stays open until IT approves and applies the fix and the team verifies the result.

[Custom missions](https://mrgreen.sh/hiring) can cover identity and access, cloud environments, ERP and SaaS applications, incident response or security operations center (SOC) automation. Your team sets the scope, approves tools and decides which actions need human review.

## Web security assessments

Each report explains the evidence, why it matters and how to verify a fix. Explore three examples using synthetic data.

| Sample | What you can review |
| --- | --- |
| [Surface](https://mrgreen.sh/sample-report?plan=surface) | Public exposure, certificates, TLS configuration, HTTP headers and cookies. |
| [Signal](https://mrgreen.sh/sample-report?plan=signal) | Web applications, public APIs and visible dependencies, with priorities for engineering. |
| [Deep](https://mrgreen.sh/sample-report?plan=deep) | Related findings, non-destructive validation, an executive summary and a technical action plan. |

[External assessments](https://mrgreen.sh/how-it-works#report-path) cover one authorized, DNS-verified host. The website lets you explore demos and request a proposal. Requesting a proposal does not start an assessment or incur charges.

## AI for developers and security teams

- **[MrGreen Chat](https://chat.mrgreen.sh/)** · Try Lite without an account. Ask it to explain sample HTTP headers or learn how to [connect a data source via MCP](https://docs.mrgreen.sh/en/#chat-connectors).
- **[Model API](https://docs.mrgreen.sh/en/#models)** · Choose from eight model aliases for Chat Completions. Use Code to draft tests, Reason to compare options and [Judge](https://docs.mrgreen.sh/en/#evaluate) to evaluate two answers against the same rubric. Code and Reason also support Responses and Messages.
- **[MCP for assessments](https://docs.mrgreen.sh/en/#mcp-commercial)** · The Model Context Protocol (MCP) lets agents review findings and supporting evidence. The service uses stored evidence by default. Live activity on an asset requires explicit, current authorization.

[First request](https://docs.mrgreen.sh/en/#primera-solicitud) · [OpenAPI](https://docs.mrgreen.sh/en/#openapi) · [Access](https://docs.mrgreen.sh/en/#plans) · [Pricing](https://docs.mrgreen.sh/en/#pricing) · [API status](https://api.mrgreen.sh/healthz?lang=en)

## [BloodCode](https://github.com/mrgreen-hq/bloodcode) · The MrGreen editor

Write code, ask an agent for tests or triage alerts in your editor. **MrGreen Cyber** summarizes exports from Wazuh, Elastic Security and Microsoft Sentinel locally, without a network connection or an API key. You decide whether to send the draft to a model.

[**Download 0.7.0 preview**](https://github.com/mrgreen-hq/bloodcode/releases/tag/v0.7.0) · [Windows, Linux and macOS](https://github.com/mrgreen-hq/bloodcode#descargas) · [Try Cyber in a minute](https://github.com/mrgreen-hq/bloodcode/blob/cd618fae9987bf9d782de5130755e6466b33d196/docs/README.en.md#try-mrgreen-cyber-offline)

<details>
<summary>See the editor, installation requirements and integrations</summary>

[![BloodCode with a selected function and a draft request for tests in the agent panel.](https://raw.githubusercontent.com/mrgreen-hq/bloodcode/main/docs/assets/desktop.png)](https://github.com/mrgreen-hq/bloodcode)

BloodCode is written in Blood for Windows x64, Linux x64 and macOS 15 or later on Apple Silicon. Review the [installation and signing notes](https://github.com/mrgreen-hq/bloodcode/blob/cd618fae9987bf9d782de5130755e6466b33d196/docs/README.en.md#download) and [SHA-256 checksums](https://github.com/mrgreen-hq/bloodcode/releases/download/v0.7.0/SHA256SUMS).

The package includes a [local MCP server](https://github.com/mrgreen-hq/bloodcode/blob/cd618fae9987bf9d782de5130755e6466b33d196/docs/README.en.md#connect-an-mcp-client) and [skills for triage, timelines and remediation](https://github.com/mrgreen-hq/bloodcode/blob/main/docs/security-harness.md#habilidades-para-los-agentes). Lite is still pending activation in BloodCode 0.7.0. Other MrGreen models require an API key and may incur charges.

</details>

BloodCode is free for [personal, noncommercial use](https://github.com/mrgreen-hq/bloodcode/blob/main/LICENSE). Businesses, organizations and professionals need a [commercial license](mailto:hello@mrgreen.sh?subject=BloodCode%20license).

## Contact and community

- **Enterprise** · [Tell us about your needs](https://mrgreen.sh/hiring#brief) or write to [hello@mrgreen.sh](mailto:hello@mrgreen.sh).
- **BloodCode community** · [Contribute](https://github.com/mrgreen-hq/bloodcode/blob/main/CONTRIBUTING.md) · [Report a bug](https://github.com/mrgreen-hq/bloodcode/issues/new?template=bug.yml) · [Suggest a feature](https://github.com/mrgreen-hq/bloodcode/issues/new?template=feature.yml).
- **Security** · [Report potential editor vulnerabilities privately](https://github.com/mrgreen-hq/bloodcode/blob/main/SECURITY.md). Use synthetic examples and omit credentials, full logs and customer data.
