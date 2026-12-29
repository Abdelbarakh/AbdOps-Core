<img src="../web/assets/logo.png" width="100" alt="AbdOps Core">

# AbdOps Core

**Agente de pesquisa tecnológica para Telegram**

[English](../README.md) · [العربية](README_ar.md) · [Deutsch](README_de.md) · [Français](README_fr.md) · [हिन्दी](README_hi.md) · [Español](README_es.md) · **Português (Brasil)** · [简体中文](README_zh-CN.md) · [日本語](README_ja.md) · [한국어](README_ko.md) · [Türkçe](README_tr.md)

Coleta artigos via arXiv MCP e versões públicas, analisa trechos com a API Codex e envia resumos diários e alertas limitados no Telegram. Inclui links originais, indícios de avaliação, experimentos e duas janelas de sete dias. O histórico é privado. Ative GitHub Actions somente após configurar seus segredos. O site é documentação.

Codex é opcional; o fluxo padrão não requer chave de API de modelo. As mensagens do bot são em inglês.

[Setup](../README.md#setup) · [Architecture](ARCHITECTURE.md) · [Project website](https://abdelbarakh.github.io/AbdOps-Core/)

```bash
python -m src.agent
```

MIT · Python · Telegram · Codex · arXiv MCP · v0.2.1-alpha.1
