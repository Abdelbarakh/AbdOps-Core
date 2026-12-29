<img src="../web/assets/logo.png" width="100" alt="AbdOps Core">

# AbdOps Core

**Evidenzorientierter KI-Technologieradar**

[English](../README.md) · [العربية](README_ar.md) · [Deutsch](README_de.md) · [Français](README_fr.md) · [हिन्दी](README_hi.md) · [Español](README_es.md) · [Português](README_pt-BR.md) · [简体中文](README_zh-CN.md) · [日本語](README_ja.md) · [한국어](README_ko.md)

Analysiert öffentliche Quellenmetadaten mit transparenten Schlüsselwörtern, entfernt doppelte Links und vergleicht sieben Tage mit den vorherigen vierzehn Tagen. Die Weboberfläche bietet Suche, Filter, lokalen JSON-Import und Digest-Export. Demodaten sind fiktiv; Bewertungshinweise sind kein Nachweis. Alpha ohne Benachrichtigungsversand oder private Daten.

[Web app](https://abdelbarakh.github.io/AbdOps-Core/) · [Architecture](ARCHITECTURE.md) · [Zellij Studio](https://abdelbarakh.github.io/)

```bash
python -m abdops --input web/demo.json --as-of 2026-12-29 --format digest
```

MIT · Python 3.10+ · v0.1.0-alpha.1
