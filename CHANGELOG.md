# Changelog

## [v1.1.0] - 2026-11-29
### Added
- 新增后台可视化配置（`_conf_schema.json`），支持在 AstrBot 网页端直接自定义管理员与普通用户的鉴权提示词文案。
- 新增普通用户鉴权注入开关（`enable_user_tag`），可按需控制是否对非管理员注入身份标签。

## [v1.0.0] - 2026-11-29
### Initial Release
- 初始版本发布：自动读取 AstrBot 后台 `admins_id` 列表并向 LLM 注入系统管理员底层鉴权标签，支持跨平台识别与提示词缓存优化。