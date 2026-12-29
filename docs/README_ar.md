<img src="../web/assets/logo.png" width="100" alt="AbdOps Core">

# AbdOps Core

**رادار تقني للذكاء الاصطناعي يركز على الأدلة**

[English](../README.md) · [العربية](README_ar.md) · [Deutsch](README_de.md) · [Français](README_fr.md) · [हिन्दी](README_hi.md) · [Español](README_es.md) · [Português](README_pt-BR.md) · [简体中文](README_zh-CN.md) · [日本語](README_ja.md) · [한국어](README_ko.md)

يحلل بيانات المصادر العامة باستخدام كلمات مفتاحية، ويحذف الروابط المكررة ويقارن آخر 7 أيام بالأيام الأربعة عشر السابقة. تتضمن الواجهة البحث والتصفية واستيراد JSON محلياً وتصدير الملخص. بيانات العرض خيالية؛ وجود مؤشرات التقييم لا يعني التحقق من الادعاءات. الإصدار ألفا ولا يتضمن إرسال تنبيهات أو بيانات خاصة.

[Web app](https://abdelbarakh.github.io/AbdOps-Core/) · [Architecture](ARCHITECTURE.md) · [Zellij Studio](https://abdelbarakh.github.io/)

```bash
python -m abdops --input web/demo.json --as-of 2026-12-29 --format digest
```

MIT · Python 3.10+ · v0.1.0-alpha.1
