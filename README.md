# astrbot_plugin_admin_tag

自动读取 AstrBot 后台配置的管理员 ID 列表（`admins_id`），在每次请求大模型前核验当前发言者的平台 UID，并向模型注入系统管理员鉴权标记。

## 功能特点
- **跨平台通用**：自动读取全局及多配置文件中的 `admins_id`，支持 QQ、Discord 等多平台无缝切换，无需在人格设定（Persona）中硬编码账号。
- **防伪与防串台**：底层直接核对平台 UID，防止高仿昵称冒充管理员，并帮助模型区分“QQ群管理员”与“AstrBot 系统最高管理员”。
- **缓存友好**：通过 `TextPart` 注入临时上下文（`extra_user_content_parts`），不破坏固定 `system_prompt` 的 Prompt Cache 命中率。

## 使用方法
1. 在 AstrBot 网页后台的 **配置文件 -> 访问控制 -> 管理员 -> 管理员ID** 中填入你的各平台 UID（可通过发送 `/sid` 获取）。
2. 在人格设定（Persona）中添加对应的鉴权识别引导词即可生效。
