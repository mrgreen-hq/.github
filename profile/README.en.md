<p align="center">
  <a href="https://mrgreen.sh/"><img width="100%" src="assets/mrgreen.png" alt="MrGreen · Code, agents and defensive security"></a>
</p>

<p align="center">
  <a href="https://mrgreen.sh/"><img src="assets/mrgreen-avatar.png" width="28" height="28" align="absmiddle" alt="MrGreen"></a> &nbsp;
  <a href="https://github.com/mrgreen-hq/bloodcode#descargas"><strong>BloodCode</strong></a> &nbsp;·
  <a href="https://chat.mrgreen.sh/">Chat</a> &nbsp;·
  <a href="https://docs.mrgreen.sh/">API</a> &nbsp;·
  <a href="https://github.com/mrgreen-hq">Español</a>
</p>

**MrGreen builds cybersecurity tools for developers and security teams.** Review code on your computer, triage alerts offline or call a model from your application.

## [BloodCode](https://github.com/mrgreen-hq/bloodcode)

A desktop editor written in **Blood** for Windows x64, Linux x64 and macOS 15 or later on Apple Silicon. Select a function and ask an agent to suggest tests for edge cases. Review the snippet, model and permissions before sending your request.

[![BloodCode on Linux with a selected function and a draft request for tests in the agent panel.](https://raw.githubusercontent.com/mrgreen-hq/bloodcode/main/docs/assets/desktop.png)](https://github.com/mrgreen-hq/bloodcode)

[**Download 0.7.0 preview**](https://github.com/mrgreen-hq/bloodcode/releases/tag/v0.7.0) · [Installation and signing](https://github.com/mrgreen-hq/bloodcode/blob/cd618fae9987bf9d782de5130755e6466b33d196/docs/README.en.md#download) · [SHA-256 checksums](https://github.com/mrgreen-hq/bloodcode/releases/download/v0.7.0/SHA256SUMS)

### Try MrGreen Cyber in a minute

Open [two sample Wazuh alerts](https://github.com/mrgreen-hq/bloodcode/blob/cd618fae9987bf9d782de5130755e6466b33d196/docs/README.en.md#try-mrgreen-cyber-offline) in BloodCode. Select the JSON and choose **Agentes → MrGreen Cyber → Wazuh → Triaje**. Enable the selection summary and click **Vista previa**.

You should see **one critical alert and one medium alert**. BloodCode counts them locally without a network connection or an API key. You can also use exports from Elastic Security and Microsoft Sentinel. Sending a draft to an agent requires separate confirmation.

[Connect an MCP client](https://github.com/mrgreen-hq/bloodcode/blob/cd618fae9987bf9d782de5130755e6466b33d196/docs/README.en.md#connect-an-mcp-client) · [Skills for triage, timelines and remediation](https://github.com/mrgreen-hq/bloodcode/blob/main/docs/security-harness.md#habilidades-para-los-agentes)

## Chat and API

| Start here | What to try |
| --- | --- |
| [Open the chat](https://chat.mrgreen.sh/) | Try Lite without an account or API key. Ask “What context do I need to prioritize an alert?” and use synthetic data. |
| [Make your first request](https://docs.mrgreen.sh/#primera-solicitud) | Check the [available models](https://docs.mrgreen.sh/#models) and [pricing](https://docs.mrgreen.sh/#pricing) before sending data. |
| [Explore the demo](https://mrgreen.sh/) | Read a sample report to see how it documents findings and proposed fixes. |

Lite is still pending activation in BloodCode 0.7.0. The other MrGreen models require an API key and may incur charges.

## Support and contributions

- **Editor bug** · [Report a bug](https://github.com/mrgreen-hq/bloodcode/issues/new?template=bug.yml) with your version, operating system, minimal steps and expected result. Use a sample project.
- **Possible vulnerability** · Follow the [private reporting guide](https://github.com/mrgreen-hq/bloodcode/blob/main/SECURITY.md). Omit credentials, full logs and customer data.
- **Improvements** · [Request a feature](https://github.com/mrgreen-hq/bloodcode/issues/new?template=feature.yml) or learn [how to build, test and contribute](https://github.com/mrgreen-hq/bloodcode/blob/main/CONTRIBUTING.md).

BloodCode is free for [personal, noncommercial use](https://github.com/mrgreen-hq/bloodcode/blob/main/LICENSE). Businesses, organizations and professionals need a [commercial license](mailto:hello@mrgreen.sh?subject=BloodCode%20license).

[API status](https://api.mrgreen.sh/healthz) · [Contact](mailto:hello@mrgreen.sh) · [MrGreen brand assets](https://github.com/mrgreen-hq/.github#identidad-visual)
