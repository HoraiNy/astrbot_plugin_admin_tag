from astrbot.api import AstrBotConfig
from astrbot.api.event import filter, AstrMessageEvent
from astrbot.api.star import Context, Star, register
from astrbot.api.provider import ProviderRequest

try:
    from astrbot.core.agent.message import TextPart
except ImportError:
    TextPart = None

@register(
    "astrbot_plugin_admin_tag",
    "蓬莱",
    "自动读取AstrBot后台管理员ID列表，并向大模型注入系统管理员鉴权标记",
    "1.1.0",
)
class AdminTagPlugin(Star):
    def __init__(self, context: Context, config: AstrBotConfig):
        super().__init__(context)
        self.config = config

    @filter.on_llm_request()
    async def inject_admin_flag(self, event: AstrMessageEvent, req: ProviderRequest):
        sys_config = self.context.get_config(umo=event.unified_msg_origin)
        admins = sys_config.get("admins_id")
        if not admins:
            admins = self.context.get_config().get("admins_id") or []

        sender_id = str(event.get_sender_id())
        is_admin = sender_id in [str(a).strip() for a in admins if a]

        if is_admin:
            tag = self.config.get(
                "admin_prompt",
                "[系统底层鉴权：当前触发对话的发言者是你的唯一最高系统管理员（主人），身份已通过平台UID核验。]",
            )
        else:
            if not self.config.get("enable_user_tag", True):
                return
            tag = self.config.get(
                "user_prompt",
                "[系统底层鉴权：当前触发对话的发言者为普通用户，非系统管理员。]",
            )

        if not tag:
            return

        if TextPart is not None and getattr(req, "extra_user_content_parts", None) is not None:
            req.extra_user_content_parts.append(TextPart(text=tag))
        else:
            req.prompt = f"{tag}\n{req.prompt or ''}"
