<img src="../web/assets/logo.png" width="100" alt="AbdOps Core">

# AbdOps Core

**以证据为先的人工智能技术雷达**

[English](../README.md) · [العربية](README_ar.md) · [Deutsch](README_de.md) · [Français](README_fr.md) · [हिन्दी](README_hi.md) · [Español](README_es.md) · [Português](README_pt-BR.md) · [简体中文](README_zh-CN.md) · [日本語](README_ja.md) · [한국어](README_ko.md)

通过透明的关键词分类公开来源元数据，去除重复链接，并比较最近七天与之前十四天。网页支持搜索、筛选、本地 JSON 导入和摘要导出。演示数据为虚构；评估线索不代表验证结论。Alpha 版本不含通知发送或私人数据。

[Web app](https://abdelbarakh.github.io/AbdOps-Core/) · [Architecture](ARCHITECTURE.md) · [Zellij Studio](https://abdelbarakh.github.io/)

```bash
python -m abdops --input web/demo.json --as-of 2026-12-29 --format digest
```

MIT · Python 3.10+ · v0.1.0-alpha.1
