<!-- Generated from catalog/*.json; do not edit this page directly. -->

# 支付与税务

[HelmAI](../../../README.zh.md) / [工具目录](../catalog.md) / [发布与商业化](../catalog.md#launch-layer)

**简体中文** · [English](../../en/tools/payments.md)

| 工具 | 适合做什么 | 使用边界 |
| --- | --- | --- |
| <img src="../../../assets/products/stripe.png" width="20" height="20" alt=""> [Stripe Checkout](https://docs.stripe.com/payments/checkout) | 接入一次性购买、页面包或订阅的托管付款页 | Checkout 本身不是名义卖家服务；测试和生产应分别配置密钥与 Webhook |
| <img src="../../../assets/products/stripe.png" width="20" height="20" alt=""> [Stripe Testing / Sandboxes](https://docs.stripe.com/testing) | 在不动真钱的情况下测试付款成功、失败、退款与重复事件 | 订单交付或发放积分，应以经验证且幂等处理的支付事件为准 |
| <img src="../../../assets/products/stripe.png" width="20" height="20" alt=""> [Stripe Managed Payments](https://docs.stripe.com/payments/managed-payments) | 评估由名义卖家（Merchant of Record）处理符合条件的交易 | 别把它和标准 Stripe Checkout 混为一谈；先核对注册地、产品资格、费用与税务覆盖 |
| <img src="../../../assets/products/paddle.png" width="20" height="20" alt=""> [Paddle](https://www.paddle.com/) | 对比另一种为软件产品提供的名义卖家方案 | 上线前确认审核、付款结算和现有订阅迁移条件；地区可用性不作保证 |

## 同层分类

- [收录与发布](launch.md)
- [Markdown 文档、目录站与演示素材](docs-assets.md)
