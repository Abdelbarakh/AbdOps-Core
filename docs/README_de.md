<img src="../web/assets/logo.png" width="100" alt="AbdOps Core">

# AbdOps Core

**Telegram-basierter KI-Forschungsagent**

[English](../README.md) · [العربية](README_ar.md) · **Deutsch** · [Français](README_fr.md) · [हिन्दी](README_hi.md) · [Español](README_es.md) · [Português (Brasil)](README_pt-BR.md) · [简体中文](README_zh-CN.md) · [日本語](README_ja.md) · [한국어](README_ko.md) · [Türkçe](README_tr.md)

Sammelt Forschungsarbeiten über arXiv MCP und öffentliche Software-Releases, analysiert Metadaten mit der Codex API und versendet tägliche Telegram-Digests sowie begrenzte Warnungen. Enthält Quellenlinks, Bewertungshinweise, Experimente und Vergleiche zweier Siebentagesfenster. Private Verlaufsdaten werden getrennt gespeichert. GitHub Actions werden erst nach Einrichtung eigener Schlüssel aktiviert. Die Website dient der Dokumentation.

Codex ist optional; die Standardpipeline benötigt keinen Modell-API-Schlüssel. Bot-Nachrichten sind auf Englisch.

[Setup](../README.md#setup) · [Architecture](ARCHITECTURE.md) · [Project website](https://abdelbarakh.github.io/AbdOps-Core/)

```bash
python -m src.agent
```

MIT · Python · Telegram · Codex · arXiv MCP · v0.2.1-alpha.1
