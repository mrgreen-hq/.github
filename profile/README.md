<p align="center">
  <a href="https://mrgreen.sh/es"><img width="100%" src="https://raw.githubusercontent.com/mrgreen-hq/.github/main/profile/assets/mrgreen.png" alt="MrGreen · Código, agentes y seguridad defensiva"></a>
</p>

<p align="center">
  <a href="https://mrgreen.sh/es"><img src="https://raw.githubusercontent.com/mrgreen-hq/.github/main/profile/assets/mrgreen-avatar.png" width="28" height="28" align="absmiddle" alt="MrGreen"></a> &nbsp;
  <a href="https://github.com/mrgreen-hq/bloodcode#descargas"><strong>BloodCode</strong></a> &nbsp;·
  <a href="https://chat.mrgreen.sh/">Chat</a> &nbsp;·
  <a href="https://docs.mrgreen.sh/">API</a> &nbsp;·
  <a href="https://github.com/mrgreen-hq/.github/blob/main/profile/README.en.md">English</a>
</p>

**En MrGreen creamos herramientas de ciberseguridad para desarrolladores y equipos de seguridad.** Puedes revisar código en tu equipo, clasificar alertas sin conexión o consultar un modelo desde tu aplicación.

## [BloodCode](https://github.com/mrgreen-hq/bloodcode)

Editor de escritorio escrito en **Blood** para Windows x64, Linux x64 y macOS 15 o posterior en Apple Silicon. Selecciona una función y pide al agente pruebas para los casos límite. Antes de enviar la consulta, revisa el fragmento, el modelo y los permisos.

[![BloodCode en Linux con una función seleccionada y una solicitud de pruebas en el panel de agentes.](https://raw.githubusercontent.com/mrgreen-hq/bloodcode/main/docs/assets/desktop.png)](https://github.com/mrgreen-hq/bloodcode)

[**Descargar 0.7.0 preliminar**](https://github.com/mrgreen-hq/bloodcode/releases/tag/v0.7.0) · [Instalación y firmas](https://github.com/mrgreen-hq/bloodcode/blob/main/docs/releases/0.7.0.md#instalar-o-actualizar) · [Sumas SHA-256](https://github.com/mrgreen-hq/bloodcode/releases/download/v0.7.0/SHA256SUMS)

### Prueba MrGreen Cyber en un minuto

Abre [dos alertas de ejemplo de Wazuh](https://github.com/mrgreen-hq/bloodcode/blob/main/docs/security-harness.md#prueba-de-un-minuto) en BloodCode. Selecciona el JSON y elige **Agentes → MrGreen Cyber → Wazuh → Triaje**. Activa el resumen de la selección y pulsa **Vista previa**.

Verás **una alerta crítica y una media**. El recuento se calcula en tu equipo, sin red ni clave. También puedes trabajar con exportaciones de Elastic Security y Microsoft Sentinel. Enviar el borrador a un agente requiere una confirmación aparte.

[Conectar un cliente MCP](https://github.com/mrgreen-hq/bloodcode/blob/main/docs/security-harness.md#conectar-un-cliente-de-agentes-por-mcp) · [Skills de triaje, cronología y remediación](https://github.com/mrgreen-hq/bloodcode/blob/main/docs/security-harness.md#habilidades-para-los-agentes)

## Chat y API

| Para empezar | Qué puedes hacer |
| --- | --- |
| [Abrir el chat](https://chat.mrgreen.sh/) | Prueba Lite sin registro ni clave. Pregunta «¿Qué información falta para priorizar una alerta?» y usa datos ficticios. |
| [Hacer tu primera solicitud](https://docs.mrgreen.sh/#primera-solicitud) | Consulta los [modelos disponibles](https://docs.mrgreen.sh/#models) y revisa el [coste](https://docs.mrgreen.sh/#pricing) antes de enviar datos. |
| [Explorar la demo](https://mrgreen.sh/es) | Revisa un informe de ejemplo y comprueba cómo se documentan los hallazgos y las correcciones. |

En BloodCode 0.7.0, Lite aún está pendiente de activación. Los demás modelos de MrGreen requieren clave y pueden generar cargos.

## Ayuda y colaboración

- **Fallo del editor** · [Informa del error](https://github.com/mrgreen-hq/bloodcode/issues/new?template=bug.yml) con versión, sistema, pasos mínimos y resultado esperado. Usa un proyecto ficticio.
- **Posible vulnerabilidad** · Sigue la [guía de comunicación privada](https://github.com/mrgreen-hq/bloodcode/blob/main/SECURITY.md). Omite claves, registros completos y datos de clientes.
- **Mejoras** · [Propón una función](https://github.com/mrgreen-hq/bloodcode/issues/new?template=feature.yml) o consulta [cómo compilar, probar y contribuir](https://github.com/mrgreen-hq/bloodcode/blob/main/CONTRIBUTING.md).

El [uso personal no comercial de BloodCode](https://github.com/mrgreen-hq/bloodcode/blob/main/LICENSE) es gratuito. Las empresas, organizaciones y profesionales necesitan una [licencia comercial](mailto:hello@mrgreen.sh?subject=Licencia%20de%20BloodCode).

[Estado de la API](https://api.mrgreen.sh/healthz) · [Contacto](mailto:hello@mrgreen.sh) · [Identidad de MrGreen](https://github.com/mrgreen-hq/.github#identidad-visual)
