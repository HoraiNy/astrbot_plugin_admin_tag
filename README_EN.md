# astrbot_plugin_admin_tag

[简体中文](README.md) | English

Automatically reads AstrBot's built-in admin ID list, verifies the sender's platform UID before every LLM request, and injects system administrator authentication tags into the context.

## Why This Plugin?

AstrBot's native admin list only intercepts system-level commands. During normal chats or Agent tool calls, the LLM actually has no idea who the real administrator is. Hardcoding user IDs into your Persona makes cross-platform switching (Discord / Telegram) a hassle. Leaving it unchecked means group members can easily spoof your nickname to trick the bot into breaking character, trigger unauthorized tool calls (like memory writes or scheduled tasks), or confuse regular group admins with the system owner.

This plugin automates cross-platform identity authentication **without modifying your existing Persona or breaking Prompt Cache**.

### Do I Need This Plugin?

- **Recommended if**: You have a custom Persona that treats the owner/admin differently, use the same bot across multiple platforms, or enable long-term memory and Agent tool calls in group chats.
- **Not needed if**: You only use the bot in private chats, don't care about RP boundaries, or treat it strictly as a command-based bot.

## Features

- **Ultra-Lightweight & Zero Dependencies**: Single-file core logic with only a few dozen lines of native Python. No heavy third-party libraries, no database reads/writes, and no background daemons. It has virtually zero memory footprint or latency overhead.
- **Cross-Platform & High Compatibility**: Matches underlying UIDs via AstrBot's standard event interface, seamlessly supporting Telegram, Discord, and more. Compatible with both newer multimodal context parts and legacy prompt formats, with a manual XML isolation fallback for custom API relays.
- **Out-of-the-Box & Persona-Safe**: Built-in behavioral guidance and anti-repetition rules work immediately without touching your Persona. Defaults to addressing you as `"管理员(Admin)"`, and lets you customize your preferred title via a simple variable instead of editing the whole prompt template.
- **UID-Level Verification**: Verifies actual platform UIDs to prevent nickname spoofing and helps the LLM clearly distinguish regular chat moderators from the top-level system administrator.
- **Token-Saving & Smart Triggering**: By default, tags are injected only when an admin speaks, resulting in zero extra token cost for regular group chatter. Optional non-admin tagging is available for anti-spoofing and defaults to **group chats only** (since nobody can impersonate you in a DM).
- **Prompt Cache Friendly & Isolated**: Appends tags via temporary context parts to preserve system prompt cache hit rates. Supports forced XML tag isolation with angle-bracket escaping to prevent prompt injection attacks.

## Usage

1. Add your platform UIDs (obtainable via `/sid` command in chat) in the AstrBot WebUI under **Config -> Access Control -> Administrators -> Administrator IDs**.
2. Install and enable the plugin. The default prompt tags are written in Chinese (which modern LLMs understand natively alongside English personas without any issues), and the default admin title is `"管理员(Admin)"`. You can easily change it to `"Master"`, `"Boss"`, or customize the entire prompt in the plugin settings.
3. *(Optional)* Enable **普通用户身份标记(User Identity Tagging)** in settings for stricter anti-spoofing in active group chats (enabled for group chats only by default to save tokens).
4. *(Optional)* If certain third-party API relays fail to recognize the admin tag, enable **强制使用 XML 标签隔离模式(Force XML Tag Isolation Mode)** in settings.
5. **Dynamic Prompt Variables**: You can customize `管理员鉴权提示词(admin_prompt)` and `普通用户鉴权提示词(user_prompt)` in settings using two built-in variables:
   - `{admin_name}`: Replaced with your configured **Admin Title** (defaults to `"管理员(Admin)"`).
   - `{sender_name}`: Replaced with the **sender's platform nickname** (sanitized against prompt injection and truncated to 24 characters; used only in the default admin prompt to help distinguish multiple co-admins).

## License

This project is licensed under the [MIT License](LICENSE).