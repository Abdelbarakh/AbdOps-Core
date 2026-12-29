<img src="../web/assets/logo.png" width="100" alt="AbdOps Core">

# AbdOps Core

**エビデンス重視のAI技術レーダー**

[English](../README.md) · [العربية](README_ar.md) · [Deutsch](README_de.md) · [Français](README_fr.md) · [हिन्दी](README_hi.md) · [Español](README_es.md) · [Português](README_pt-BR.md) · [简体中文](README_zh-CN.md) · [日本語](README_ja.md) · [한국어](README_ko.md)

公開ソースのメタデータをキーワードで分類し、重複リンクを除去して直近7日間とその前の14日間を比較します。検索、フィルター、ローカルJSON読込、ダイジェスト出力に対応します。デモデータは架空で、評価の手掛かりは主張の検証ではありません。アルファ版に通知送信や個人データは含まれません。

[Web app](https://abdelbarakh.github.io/AbdOps-Core/) · [Architecture](ARCHITECTURE.md) · [Zellij Studio](https://abdelbarakh.github.io/)

```bash
python -m abdops --input web/demo.json --as-of 2026-12-29 --format digest
```

MIT · Python 3.10+ · v0.1.0-alpha.1
