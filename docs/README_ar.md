<img src="../web/assets/logo.png" width="100" alt="AbdOps Core">

# AbdOps Core

**وكيل أبحاث تقنية يرسل تقارير إلى Telegram**

[English](../README.md) · **العربية** · [Deutsch](README_de.md) · [Français](README_fr.md) · [हिन्दी](README_hi.md) · [Español](README_es.md) · [Português (Brasil)](README_pt-BR.md) · [简体中文](README_zh-CN.md) · [日本語](README_ja.md) · [한국어](README_ko.md) · [Türkçe](README_tr.md)

يجمع الوكيل الأوراق عبر arXiv MCP والإصدارات التقنية العامة، ويستخدم Codex API لتحليل المقتطفات. يرسل ملخصاً يومياً وتنبيهات محدودة عبر Telegram مع روابط أصلية وإشارات تقييم وتجارب مقترحة. تتم مقارنة نافذتين من سبعة أيام مع حفظ سجل المشاهدات والإرسال في مكان خاص. التشغيل المجدول عبر GitHub Actions اختياري بعد إعداد المفاتيح الخاصة. الموقع للتوثيق فقط.

تحليل Codex اختياري؛ لا يحتاج التشغيل الافتراضي إلى مفتاح API لنموذج لغوي. رسائل الروبوت باللغة الإنجليزية.

[Setup](../README.md#setup) · [Architecture](ARCHITECTURE.md) · [Project website](https://abdelbarakh.github.io/AbdOps-Core/)

```bash
python -m src.agent
```

MIT · Python · Telegram · Codex · arXiv MCP · v0.2.1-alpha.1
