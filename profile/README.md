<p align="center">
  <a href="https://mrgreen.sh/es"><img width="100%" src="https://raw.githubusercontent.com/mrgreen-hq/.github/main/profile/assets/mrgreen.png?v=2" alt="MrGreen · IA para ciberseguridad de extremo a extremo · Scout, Sentinel, Builder y Auditor"></a>
</p>

<p align="center">
  <a href="https://mrgreen.sh/es"><img src="https://raw.githubusercontent.com/mrgreen-hq/.github/main/profile/assets/mrgreen-avatar.png" width="28" height="28" align="absmiddle" alt="MrGreen"></a> &nbsp;
  <a href="https://mrgreen.sh/es/hiring"><strong>Empresas</strong></a> ·
  <a href="https://chat.mrgreen.sh/">Chat</a> ·
  <a href="https://docs.mrgreen.sh/">API</a> ·
  <a href="https://github.com/mrgreen-hq/bloodcode">BloodCode</a> ·
  <a href="https://github.com/mrgreen-hq/.github/blob/main/profile/README.en.md" title="English">EN</a>
</p>

**MrGreen es una empresa de ciberseguridad con una plataforma de IA de extremo a extremo.** Combinamos modelos de lenguaje especializados, agentes que coordinan tareas y herramientas que los equipos de seguridad ya utilizan. Ayudamos a los equipos de desarrollo, TI y operaciones a entender qué está expuesto, decidir qué corregir primero y comprobar si la corrección funcionó.

[La plataforma](https://mrgreen.sh/es/#what-is-mrgreen) · [Informe de muestra](https://mrgreen.sh/es/sample-report?plan=signal) · [Proponer una misión](https://mrgreen.sh/es/hiring#brief)

## Agentes y analistas en el mismo caso

[**MrGreen Team**](https://mrgreen.sh/es/hiring#enterprise) coordina [cuatro agentes especializados](https://mrgreen.sh/es/#crew). Tu equipo puede asignarles tareas por Slack, Microsoft Teams o correo según las integraciones acordadas.

- **Scout** identifica activos y responsables.
- **Auditor** relaciona la evidencia con el riesgo.
- **Builder** prepara correcciones y automatizaciones.
- **Sentinel** clasifica alertas y da seguimiento a los cambios.

[**MrGreen WorkBench**](https://mrgreen.sh/es/hiring#workbench) combina un modelo especializado en ciberseguridad con un entorno que coordina los complementos autorizados. El analista elige la evidencia y decide qué cambios aplicar.

> **Caso de demostración MG-024** · Una cuenta de Finanzas que solo podía leer archivos ahora puede editarlos. Sentinel señala el cambio. El analista comprueba si existe una aprobación. Builder propone restaurar la lectura y Auditor prepara el informe. El caso sigue abierto hasta que TI autorice y aplique la corrección y el equipo verifique el resultado.

Las [misiones a medida](https://mrgreen.sh/es/hiring) pueden cubrir identidad y accesos, nube, sistemas ERP y SaaS, respuesta a incidentes o automatización de tareas del centro de operaciones de seguridad (SOC). El cliente define el alcance, las herramientas autorizadas y qué decisiones requieren aprobación humana.

## Evaluaciones de seguridad web

Cada informe explica qué se observó, qué impacto puede tener y cómo validar la corrección. Explora las tres modalidades con datos ficticios.

| Muestra | Qué permite revisar |
| --- | --- |
| [Surface](https://mrgreen.sh/es/sample-report?plan=surface) | Exposición pública del sitio, certificados, TLS, cabeceras HTTP y cookies. |
| [Signal](https://mrgreen.sh/es/sample-report?plan=signal) | Aplicación web, APIs públicas y dependencias visibles, con prioridades para ingeniería. |
| [Deep](https://mrgreen.sh/es/sample-report?plan=deep) | Relación entre hallazgos, validación no destructiva, resumen ejecutivo y plan técnico. |

Las [evaluaciones externas](https://mrgreen.sh/es/how-it-works#report-path) se limitan a un host autorizado y verificado por DNS. La web permite explorar demostraciones y solicitar propuestas. Una solicitud no inicia tareas ni genera cobros.

## IA para desarrolladores y equipos de seguridad

- **[MrGreen Chat](https://chat.mrgreen.sh/)** · Prueba Lite sin registro. Pide una explicación de unas cabeceras HTTP de ejemplo o consulta cómo [conectar una fuente de datos por MCP](https://docs.mrgreen.sh/#chat-connectors).
- **[API de modelos](https://docs.mrgreen.sh/#models)** · Elige entre ocho alias para Chat Completions. Usa Code para preparar pruebas, Reason para comparar alternativas y [Judge](https://docs.mrgreen.sh/#evaluate) para evaluar dos respuestas con la misma rúbrica. Code y Reason también admiten Responses y Messages.
- **[MCP para evaluaciones](https://docs.mrgreen.sh/#mcp-commercial)** · El protocolo MCP (Model Context Protocol) permite a un agente consultar hallazgos y su evidencia. Por defecto, el servicio reutiliza evidencia guardada. La actividad sobre un activo requiere autorización explícita y vigente.

[Primera solicitud](https://docs.mrgreen.sh/#primera-solicitud) · [OpenAPI](https://docs.mrgreen.sh/#openapi) · [Acceso](https://docs.mrgreen.sh/#plans) · [Costes](https://docs.mrgreen.sh/#pricing) · [Estado de la API](https://api.mrgreen.sh/healthz)

## [BloodCode](https://github.com/mrgreen-hq/bloodcode) · El editor de MrGreen

Escribe código, pide pruebas a un agente o clasifica alertas directamente en el editor. **MrGreen Cyber** resume exportaciones de Wazuh, Elastic Security y Microsoft Sentinel en tu equipo, sin conexión ni clave. Tú decides si envías el borrador a un modelo.

[**Descargar 0.7.0 preliminar**](https://github.com/mrgreen-hq/bloodcode/releases/tag/v0.7.0) · [Windows, Linux y macOS](https://github.com/mrgreen-hq/bloodcode#descargas) · [Probar Cyber en un minuto](https://github.com/mrgreen-hq/bloodcode/blob/main/docs/security-harness.md#prueba-de-un-minuto)

<details>
<summary>Ver el editor, los requisitos de instalación y las integraciones</summary>

[![BloodCode con una función seleccionada y una solicitud de pruebas en el panel de agentes.](https://raw.githubusercontent.com/mrgreen-hq/bloodcode/main/docs/assets/desktop.png)](https://github.com/mrgreen-hq/bloodcode)

BloodCode está escrito en Blood para Windows x64, Linux x64 y macOS 15 o posterior en Apple Silicon. Revisa la [instalación y las firmas](https://github.com/mrgreen-hq/bloodcode/blob/main/docs/releases/0.7.0.md#instalar-o-actualizar) y las [sumas SHA-256](https://github.com/mrgreen-hq/bloodcode/releases/download/v0.7.0/SHA256SUMS).

El paquete incluye un [servidor MCP local](https://github.com/mrgreen-hq/bloodcode/blob/main/docs/security-harness.md#conectar-un-cliente-de-agentes-por-mcp) y [skills de triaje, cronología y remediación](https://github.com/mrgreen-hq/bloodcode/blob/main/docs/security-harness.md#habilidades-para-los-agentes). En el editor 0.7.0, Lite sigue pendiente de activación. Los otros modelos de MrGreen requieren clave y pueden generar cargos.

</details>

El [uso personal no comercial de BloodCode](https://github.com/mrgreen-hq/bloodcode/blob/main/LICENSE) es gratuito. Las empresas, organizaciones y profesionales necesitan una [licencia comercial](mailto:hello@mrgreen.sh?subject=Licencia%20de%20BloodCode).

## Contacto y comunidad

- **Empresas** · [Cuéntanos qué necesitas](https://mrgreen.sh/es/hiring#brief) o escribe a [hello@mrgreen.sh](mailto:hello@mrgreen.sh).
- **Comunidad de BloodCode** · [Contribuir](https://github.com/mrgreen-hq/bloodcode/blob/main/CONTRIBUTING.md) · [Informar de un error](https://github.com/mrgreen-hq/bloodcode/issues/new?template=bug.yml) · [Proponer una función](https://github.com/mrgreen-hq/bloodcode/issues/new?template=feature.yml).
- **Seguridad** · [Comunica posibles vulnerabilidades del editor en privado](https://github.com/mrgreen-hq/bloodcode/blob/main/SECURITY.md). Utiliza ejemplos ficticios y omite claves, registros completos y datos de clientes.
