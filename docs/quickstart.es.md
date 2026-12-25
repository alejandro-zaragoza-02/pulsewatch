# Guía rápida

Esta plantilla te permite empezar proyectos con Codex sin imponer Java, Python, TypeScript, Go u otro stack.

1. Crea un repositorio a partir de esta plantilla (o clónala en una carpeta nueva).
2. Abre esa carpeta en Codex. Revisa antes el archivo AGENTS.md, la configuración y los hooks.
3. Ejecuta `python3 scripts/validate_template.py` y `python3 -m unittest discover -s tests -v` (o `make check`).
4. Indica el objetivo y utiliza `$architect` para diseñar el proyecto y documentar las decisiones.
5. Elige el stack. Añade comandos reales de instalación, build, lint y tests a AGENTS.md y CI. Usa `$implement-feature` para implementar cada issue.
6. Antes de abrir una PR, activa `$code-review` y ejecuta los checks del proyecto.
7. Usa `$portfolio-review` para comprobar que el README, la demo y las decisiones técnicas sean comprensibles para otros desarrolladores.

Los checks incluidos validan la plantilla, no tu futura aplicación. No se conectan automáticamente servidores MCP ni despliegan aplicaciones. Consulta [las integraciones opcionales](integrations.md).

Los hooks son informativos, están pensados para Linux/macOS/WSL y requieren revisión y confianza. En Windows nativo, adapta sus comandos o desactívalos. No guardes tokens en el repositorio.
