# Contributing to HelmAI｜贡献指南

[简体中文](#zh) · [English](#en)

<a name="zh"></a>
## 简体中文

1. 在 [catalog/](catalog/) 找到对应分类。新增分类时，用小写连字符文件名（例如 `localization.json`），填一个其他分类没用过的 `order`，并在 [catalog/_layers.json](catalog/_layers.json) 把新分类加入一个层级。
2. 一项工具只新增一条记录：`url` 填官网或官方文档；`zh`、`en` 都要有 `name`（名称）、`use`（适用任务）与 `limits`（限制）；`note` 可选，用来写如「· 开源」。
3. 产品图标可选：在 `assets/products/` 放对应产品的 PNG 或静态 SVG（仅用于识别），在记录填 `icon` 为带扩展名的小写连字符文件名，并在 [图标来源](assets/products/SOURCES.md) 记录来源。找不到对应图标时保留纯文字。
4. 价格、地区和使用资格以官方资料为准。没实际试用不要标为实测。自家工具若进入工具表需披露关联。案例单独放，英文案例链接不进入中文版工具清单。
5. 使用 Python 3.9+ 运行以下命令，把分类 JSON、生成的目录索引和受影响的分类页一并提交。**不要直接改生成的目录页或 README 的分层表。**

```sh
python3 scripts/catalog.py
python3 scripts/catalog.py --check
python3 -m unittest discover -s tests
```

目录索引位于 `docs/{zh,en}/catalog.md`；每个分类生成 `docs/{zh,en}/tools/<slug>.md`。改名或删除分类时，也要显式移除两种语言的旧分类页，并更新指向旧页面的快速入口。生成器会提示孤立页面，不会自动删文件。

实战手册不从工具数据生成，分别维护在 [中文版](docs/zh/playbooks.md) 和 [English playbooks](docs/en/playbooks.md)。欢迎在 PR 中写出核对日期，以及读了官方文档、打开了入口还是亲自做了测试。

<a name="en"></a>
## English

- Add or edit one record in [catalog/](catalog/). A new category uses a kebab-case filename and a unique positive `order`; assign it to one layer in [catalog/_layers.json](catalog/_layers.json).
- Use a direct official HTTPS URL. Supply `name`, `use`, and `limits` in both `zh` and `en`; `note` is optional. In the PR, say what you verified, when, and whether you are connected to the product.
- Optional: add the product’s PNG or static SVG under `assets/products/`, set `icon` to its kebab-case filename including the extension, and record the source in [icon sources](assets/products/SOURCES.md). Omit it if a matching product icon is not available.
- Run the three commands above with Python 3.9+ and commit the JSON and all changed generated Markdown. Each category gets its own page under `docs/{zh,en}/tools/`. If you rename or remove a category, explicitly remove both former generated pages and update incoming links; the generator reports orphans rather than deleting files. Do not edit the generated pages directly.
- Update both playbooks if a workflow changes. Case studies remain separate from tool listings.

### GitHub Actions

[CI workflow example](examples/catalog-checks.yml) runs the same checks. It is not active in this location; a maintainer with GitHub workflow-write permission can install it as `.github/workflows/catalog.yml`. Local checks do not depend on that installation.
