"""مولّد تلقائياً — مكتبة ampup_memory لـ APL.

مكتبة ampup_memory للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ampup_memory، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AMPUP_MEMORY_FUNCS = {
    "امبوب_ميموري_كريدينتيالس_إعداد_دير": "ampup_memory.credentials.config_dir",
    "امبوب_ميموري_كريدينتيالس_بروفيل": "ampup_memory.credentials.Profile",
    "امبوب_ميموري_كريدينتيالس_بيرسونال": "ampup_memory.credentials.personal",
    "امبوب_ميموري_كريدينتيالس_بيرير": "ampup_memory.credentials.bearer",
    "امبوب_ميموري_كريدينتيالس_حالة_دير": "ampup_memory.credentials.state_dir",
    "امبوب_ميموري_كريدينتيالس_حمّل_بروفيل": "ampup_memory.credentials.load_profile",
    "امبوب_ميموري_كريدينتيالس_لوباك": "ampup_memory.credentials.loopback",
    "امبوب_ميموري_كريدينتيالس_لوكال_ورل": "ampup_memory.credentials.local_url",
    "امبوب_ميموري_كريدينتيالس_يندبوينت": "ampup_memory.credentials.Endpoint",
    "امبوب_ميموري_كريدينتيالس_يندبوينت_2": "ampup_memory.credentials.endpoint",
    "امبوب_ميموري_كلينت_ادفيك": "ampup_memory.client.Advice",
    "امبوب_ميموري_كلينت_امب_وب_ميموري": "ampup_memory.client.AmpUpMemory",
    "امبوب_ميموري_كلينت_امب_وب_ميموري_أغلق": "ampup_memory.client.AmpUpMemory.close",
    "امبوب_ميموري_كلينت_امب_وب_ميموري_ادفيك": "ampup_memory.client.AmpUpMemory.advice",
    "امبوب_ميموري_كلينت_امب_وب_ميموري_استدعاء_تول": "ampup_memory.client.AmpUpMemory.call_tool",
    "امبوب_ميموري_كلينت_امب_وب_ميموري_خطأ": "ampup_memory.client.AmpUpMemoryError",
    "امبوب_ميموري_كلينت_امب_وب_ميموري_ريميمبير": "ampup_memory.client.AmpUpMemory.remember",
    "امبوب_ميموري_كلينت_امب_وب_ميموري_ريوارد": "ampup_memory.client.AmpUpMemory.reward",
    "امبوب_ميموري_كلينت_امب_وب_ميموري_سيرتش": "ampup_memory.client.AmpUpMemory.search",
    "امبوب_ميموري_كلينت_امب_وب_ميموري_سيسيون": "ampup_memory.client.AmpUpMemory.session",
    "امبوب_ميموري_كلينت_امب_وب_ميموري_فروم_بروفيل": "ampup_memory.client.AmpUpMemory.from_profile",
    "امبوب_ميموري_كلينت_امب_وب_ميموري_فور_تينانت": "ampup_memory.client.AmpUpMemory.for_tenant",
    "امبوب_ميموري_كلينت_امب_وب_ميموري_فور_وسير": "ampup_memory.client.AmpUpMemory.for_user",
    "امبوب_ميموري_كلينت_امب_وب_ميموري_فورجيت": "ampup_memory.client.AmpUpMemory.forget",
    "امبوب_ميموري_كلينت_امب_وب_ميموري_كونيكت": "ampup_memory.client.AmpUpMemory.connect",
    "امبوب_ميموري_كلينت_امب_وب_ميموري_كويري": "ampup_memory.client.AmpUpMemory.query",
    "امبوب_ميموري_كلينت_امب_وب_ميموري_مي": "ampup_memory.client.AmpUpMemory.me",
    "امبوب_ميموري_كلينت_امب_وب_ميموري_يبيسود": "ampup_memory.client.AmpUpMemory.episode",
    "امبوب_ميموري_كلينت_امب_وب_ميموري_ينجيست": "ampup_memory.client.AmpUpMemory.ingest",
    "امبوب_ميموري_كلينت_تينانتس": "ampup_memory.client.Tenants",
    "امبوب_ميموري_كلينت_تينانتس_احذف": "ampup_memory.client.Tenants.delete",
    "امبوب_ميموري_كلينت_تينانتس_جلب": "ampup_memory.client.Tenants.get",
    "امبوب_ميموري_كلينت_تينانتس_فورجيت_وسير": "ampup_memory.client.Tenants.forget_user",
    "امبوب_ميموري_كلينت_تينانتس_قائمة": "ampup_memory.client.Tenants.list",
    "امبوب_ميموري_كلينت_تينانتس_ينسور": "ampup_memory.client.Tenants.ensure",
    "امبوب_ميموري_كلينت_سيسيون": "ampup_memory.client.Session",
    "امبوب_ميموري_كلينت_سيسيون_ادفيك": "ampup_memory.client.Session.advice",
    "امبوب_ميموري_كلينت_سيسيون_نهاية": "ampup_memory.client.Session.end",
    "امبوب_ميموري_كلينت_ميكروس": "ampup_memory.client.micros",
    "امبوب_ميموري_كلينت_هيت": "ampup_memory.client.Hit",
    "امبوب_ميموري_كلينت_يبيسود": "ampup_memory.client.Episode",
    "امبوب_ميموري_ينتيجراتيونس_اجينت_فراميورك_اجينت_فراميورك_ميموري": "ampup_memory.integrations.agent_framework.AgentFrameworkMemory",
    "امبوب_ميموري_ينتيجراتيونس_اجينت_فراميورك_اجينت_فراميورك_ميموري_بعد_شغّل": "ampup_memory.integrations.agent_framework.AgentFrameworkMemory.after_run",
    "امبوب_ميموري_ينتيجراتيونس_اجينت_فراميورك_اجينت_فراميورك_ميموري_تولس": "ampup_memory.integrations.agent_framework.AgentFrameworkMemory.tools",
    "امبوب_ميموري_ينتيجراتيونس_اجينت_فراميورك_اجينت_فراميورك_ميموري_قبل_شغّل": "ampup_memory.integrations.agent_framework.AgentFrameworkMemory.before_run",
    "امبوب_ميموري_ينتيجراتيونس_اجينت_فراميورك_اجينت_فراميورك_ميموري_كونفيرساتيون": "ampup_memory.integrations.agent_framework.AgentFrameworkMemory.conversation",
    "امبوب_ميموري_ينتيجراتيونس_اجينت_فراميورك_اجينت_فراميورك_ميموري_نهاية": "ampup_memory.integrations.agent_framework.AgentFrameworkMemory.end",
    "امبوب_ميموري_ينتيجراتيونس_اجينت_فراميورك_اجينت_فراميورك_ميموري_نهاية_كل": "ampup_memory.integrations.agent_framework.AgentFrameworkMemory.end_all",
    "امبوب_ميموري_ينتيجراتيونس_فابي_تولس": "ampup_memory.integrations.vapi.tools",
    "امبوب_ميموري_ينتيجراتيونس_فابي_فابي_ميموري": "ampup_memory.integrations.vapi.VapiMemory",
    "امبوب_ميموري_ينتيجراتيونس_فابي_فابي_ميموري_اوثوريزيد": "ampup_memory.integrations.vapi.VapiMemory.authorized",
    "امبوب_ميموري_ينتيجراتيونس_فابي_فابي_ميموري_كلينت": "ampup_memory.integrations.vapi.VapiMemory.client",
    "امبوب_ميموري_ينتيجراتيونس_فابي_فابي_ميموري_هاندل": "ampup_memory.integrations.vapi.VapiMemory.handle",
    "امبوب_ميموري_ينتيجراتيونس_كلاود_اجينت_سدك_كلاود_اجينت_ميموري": "ampup_memory.integrations.claude_agent_sdk.ClaudeAgentMemory",
    "امبوب_ميموري_ينتيجراتيونس_كلاود_اجينت_سدك_كلاود_اجينت_ميموري_خيارات": "ampup_memory.integrations.claude_agent_sdk.ClaudeAgentMemory.options",
    "امبوب_ميموري_ينتيجراتيونس_كلاود_اجينت_سدك_كلاود_اجينت_ميموري_مكب_سيرفير": "ampup_memory.integrations.claude_agent_sdk.ClaudeAgentMemory.mcp_server",
    "امبوب_ميموري_ينتيجراتيونس_كلاود_اجينت_سدك_كلاود_اجينت_ميموري_نهاية": "ampup_memory.integrations.claude_agent_sdk.ClaudeAgentMemory.end",
    "امبوب_ميموري_ينتيجراتيونس_لانجراف_لانج_جراف_ميموري": "ampup_memory.integrations.langgraph.LangGraphMemory",
    "امبوب_ميموري_ينتيجراتيونس_لانجراف_لانج_جراف_ميموري_افتير_اجينت": "ampup_memory.integrations.langgraph.LangGraphMemory.aafter_agent",
    "امبوب_ميموري_ينتيجراتيونس_لانجراف_لانج_جراف_ميموري_اوراب_موديل_استدعاء": "ampup_memory.integrations.langgraph.LangGraphMemory.awrap_model_call",
    "امبوب_ميموري_ينتيجراتيونس_لانجراف_لانج_جراف_ميموري_ايند": "ampup_memory.integrations.langgraph.LangGraphMemory.aend",
    "امبوب_ميموري_ينتيجراتيونس_لانجراف_لانج_جراف_ميموري_بعد_اجينت": "ampup_memory.integrations.langgraph.LangGraphMemory.after_agent",
    "امبوب_ميموري_ينتيجراتيونس_لانجراف_لانج_جراف_ميموري_نهاية": "ampup_memory.integrations.langgraph.LangGraphMemory.end",
    "امبوب_ميموري_ينتيجراتيونس_لانجراف_لانج_جراف_ميموري_وراب_موديل_استدعاء": "ampup_memory.integrations.langgraph.LangGraphMemory.wrap_model_call",
    "امبوب_ميموري_ينتيجراتيونس_وبيني_اجينتس_افتح_AI_اجينتس_ميموري": "ampup_memory.integrations.openai_agents.OpenAIAgentsMemory",
    "امبوب_ميموري_ينتيجراتيونس_وبيني_اجينتس_افتح_AI_اجينتس_ميموري_شغّل_إعداد": "ampup_memory.integrations.openai_agents.OpenAIAgentsMemory.run_config",
    "امبوب_ميموري_ينتيجراتيونس_وبيني_اجينتس_افتح_AI_اجينتس_ميموري_نهاية": "ampup_memory.integrations.openai_agents.OpenAIAgentsMemory.end",
}

AMPUP_MEMORY_CONSTS = {
    "امبوب_ميموري_كريدينتيالس_SIGN_IN": "ampup_memory.credentials.SIGN_IN",
    "امبوب_ميموري_كلينت_ينجيست_BATCH": "ampup_memory.client.INGEST_BATCH",
    "امبوب_ميموري_ينتيجراتيونس_GUIDE": "ampup_memory.integrations.GUIDE",
    "امبوب_ميموري_ينتيجراتيونس_اجينت_فراميورك_ريميمبير_ديسكريبتيون": "ampup_memory.integrations.agent_framework.REMEMBER_DESCRIPTION",
    "امبوب_ميموري_ينتيجراتيونس_اجينت_فراميورك_سيرتش_ديسكريبتيون": "ampup_memory.integrations.agent_framework.SEARCH_DESCRIPTION",
    "امبوب_ميموري_ينتيجراتيونس_فابي_MAX_BODY": "ampup_memory.integrations.vapi.MAX_BODY",
    "امبوب_ميموري_ينتيجراتيونس_فابي_ريميمبير_ديسكريبتيون": "ampup_memory.integrations.vapi.REMEMBER_DESCRIPTION",
    "امبوب_ميموري_ينتيجراتيونس_فابي_سيرتش_ديسكريبتيون": "ampup_memory.integrations.vapi.SEARCH_DESCRIPTION",
    "امبوب_ميموري_ينتيجراتيونس_كلاود_اجينت_سدك_GUIDE": "ampup_memory.integrations.claude_agent_sdk.GUIDE",
    "امبوب_ميموري_ينتيجراتيونس_كلاود_اجينت_سدك_ريميمبير_ديسكريبتيون": "ampup_memory.integrations.claude_agent_sdk.REMEMBER_DESCRIPTION",
    "امبوب_ميموري_ينتيجراتيونس_كلاود_اجينت_سدك_سيرتش_ديسكريبتيون": "ampup_memory.integrations.claude_agent_sdk.SEARCH_DESCRIPTION",
    "امبوب_ميموري_ينتيجراتيونس_كلاود_اجينت_سدك_سيرفير": "ampup_memory.integrations.claude_agent_sdk.SERVER",
    "امبوب_ميموري_ينتيجراتيونس_لانجراف_GUIDE": "ampup_memory.integrations.langgraph.GUIDE",
    "امبوب_ميموري_ينتيجراتيونس_لانجراف_ريميمبير_ديسكريبتيون": "ampup_memory.integrations.langgraph.REMEMBER_DESCRIPTION",
    "امبوب_ميموري_ينتيجراتيونس_لانجراف_سيرتش_ديسكريبتيون": "ampup_memory.integrations.langgraph.SEARCH_DESCRIPTION",
    "امبوب_ميموري_ينتيجراتيونس_وبيني_اجينتس_GUIDE": "ampup_memory.integrations.openai_agents.GUIDE",
    "امبوب_ميموري_ينتيجراتيونس_وبيني_اجينتس_ريميمبير_ديسكريبتيون": "ampup_memory.integrations.openai_agents.REMEMBER_DESCRIPTION",
    "امبوب_ميموري_ينتيجراتيونس_وبيني_اجينتس_سيرتش_ديسكريبتيون": "ampup_memory.integrations.openai_agents.SEARCH_DESCRIPTION",
}

IMPORT_MODULES = ['ampup_memory', 'ampup_memory.client', 'ampup_memory.credentials', 'ampup_memory.integrations', 'ampup_memory.integrations.agent_framework', 'ampup_memory.integrations.claude_agent_sdk', 'ampup_memory.integrations.langgraph', 'ampup_memory.integrations.openai_agents', 'ampup_memory.integrations.vapi']
IMPORT_CHECK = r"(?<![\w.])(?:ampup_memory)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AMPUP_MEMORY_HELP = [
    "# ampup_memory - مكتبة ampup_memory للغة APL",
]

_AMPUP_MEMORY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ampup_memory_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AMPUP_MEMORY_CONSTS:
        return AMPUP_MEMORY_CONSTS[word]
    if word in AMPUP_MEMORY_FUNCS:
        return AMPUP_MEMORY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AMPUP_MEMORY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AMPUP_MEMORY_TOKEN.sub(_ampup_memory_replace, text)
