<img src="../web/assets/logo.png" width="100" alt="AbdOps Core">

# AbdOps Core

**Agent de veille scientifique et technique sur Telegram**

[English](../README.md) · [العربية](README_ar.md) · [Deutsch](README_de.md) · **Français** · [हिन्दी](README_hi.md) · [Español](README_es.md) · [Português (Brasil)](README_pt-BR.md) · [简体中文](README_zh-CN.md) · [日本語](README_ja.md) · [한국어](README_ko.md) · [Türkçe](README_tr.md)

Collecte des articles via arXiv MCP et des publications techniques publiques, analyse les extraits avec l’API Codex et envoie un résumé quotidien ainsi que des alertes limitées sur Telegram. Liens originaux, indices d’évaluation, expériences et comparaison de deux fenêtres de sept jours. Historique privé séparé. GitHub Actions est activé uniquement après configuration des secrets. Le site sert de documentation.

Codex est facultatif ; le pipeline par défaut ne nécessite aucune clé d’API de modèle. Les messages du bot sont en anglais.

[Setup](../README.md#setup) · [Architecture](ARCHITECTURE.md) · [Project website](https://abdelbarakh.github.io/AbdOps-Core/)

```bash
python -m src.agent
```

MIT · Python · Telegram · Codex · arXiv MCP · v0.2.1-alpha.1
