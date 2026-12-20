<!-- Generated from catalog/*.json; do not edit this page directly. -->

# 域名与部署

[HelmAI](../../../README.zh.md) / [工具目录](../catalog.md) / [产品构建与交付](../catalog.md#delivery)

**简体中文** · [English](../../en/tools/deploy.md)

| 工具 | 适合做什么 | 使用边界 |
| --- | --- | --- |
| <img src="../../../assets/products/cloudflare.png" width="20" height="20" alt=""> [Cloudflare Registrar](https://developers.cloudflare.com/registrar/) | 注册、转入和续费域名 | 把 DNS 放在 Cloudflare 不等于已转入注册；先核对原注册商、到期日和转移锁 |
| <img src="../../../assets/products/cloudflare.png" width="20" height="20" alt=""> [Cloudflare Pages](https://developers.cloudflare.com/pages/) | 部署静态首页、工具页或 Markdown 目录站 | 部署后确认生产环境对应最新提交，不要只看 GitHub 分支 |
| <img src="../../../assets/products/vercel.png" width="20" height="20" alt=""> [Vercel](https://vercel.com/docs/deployments) | 为 Next.js 等前端项目生成预览和生产部署 | 商业项目先核对套餐条款；预览环境别混用生产密钥 |
| <img src="../../../assets/products/uptime-kuma.png" width="20" height="20" alt=""> [Uptime Kuma](https://github.com/louislam/uptime-kuma) · 开源 | 从自己的实例检查首页、API 和健康检查地址 | 监控端应与被监控服务分开，否则两者同时故障时可能没有告警 |
| <img src="../../../assets/products/github-pages.png" width="20" height="20" alt=""> [GitHub Pages](https://pages.github.com/) | 发布文档、开源清单或纯静态目录 | 不运行服务端 API；变成商业 SaaS 或以交易为主的站点前，核对官方使用限制 |
| <img src="../../../assets/products/railway.png" width="20" height="20" alt=""> [Railway](https://docs.railway.com/) | 给 API、任务执行器或需要持续运行的容器安排单独服务 | 不假设长期免费；确认资源用量、数据卷、数据库备份和运行环境 |

## 同层分类

- [建站与模型](build.md)
- [AI 评测、成本与通知](ai-ops.md)
- [浏览器扩展](extensions.md)
