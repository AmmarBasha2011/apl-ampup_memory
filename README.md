# مكتبة ampup_memory للغة APL

مكتبة ampup_memory للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ampup_memory`.

## التثبيت

```
عمار مكتبة تحميل ampup_memory
```

أو من داخل مشروعك:

```apl
استورد ampup_memory
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ampup_memory`، فلازم تكون متسطبة:

```
pip install ampup-memory
```

## الكلمات اللي بتضيفها

**85 عنصراً عربياً** (الدوال: 67، الثوابت: 18).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `امبوب_ميموري_كريدينتيالس_إعداد_دير` | `ampup_memory.credentials.config_dir` | دالة |
| `امبوب_ميموري_كريدينتيالس_بروفيل` | `ampup_memory.credentials.Profile` | دالة |
| `امبوب_ميموري_كريدينتيالس_بيرسونال` | `ampup_memory.credentials.personal` | دالة |
| `امبوب_ميموري_كريدينتيالس_بيرير` | `ampup_memory.credentials.bearer` | دالة |
| `امبوب_ميموري_كريدينتيالس_حالة_دير` | `ampup_memory.credentials.state_dir` | دالة |
| `امبوب_ميموري_كريدينتيالس_حمّل_بروفيل` | `ampup_memory.credentials.load_profile` | دالة |
| `امبوب_ميموري_كريدينتيالس_لوباك` | `ampup_memory.credentials.loopback` | دالة |
| `امبوب_ميموري_كريدينتيالس_لوكال_ورل` | `ampup_memory.credentials.local_url` | دالة |
| `امبوب_ميموري_كريدينتيالس_يندبوينت` | `ampup_memory.credentials.Endpoint` | دالة |
| `امبوب_ميموري_كريدينتيالس_يندبوينت_2` | `ampup_memory.credentials.endpoint` | دالة |
| `امبوب_ميموري_كلينت_ادفيك` | `ampup_memory.client.Advice` | دالة |
| `امبوب_ميموري_كلينت_امب_وب_ميموري` | `ampup_memory.client.AmpUpMemory` | دالة |
| `امبوب_ميموري_كلينت_امب_وب_ميموري_أغلق` | `ampup_memory.client.AmpUpMemory.close` | دالة |
| `امبوب_ميموري_كلينت_امب_وب_ميموري_ادفيك` | `ampup_memory.client.AmpUpMemory.advice` | دالة |
| `امبوب_ميموري_كلينت_امب_وب_ميموري_استدعاء_تول` | `ampup_memory.client.AmpUpMemory.call_tool` | دالة |
| `امبوب_ميموري_كلينت_امب_وب_ميموري_خطأ` | `ampup_memory.client.AmpUpMemoryError` | دالة |
| `امبوب_ميموري_كلينت_امب_وب_ميموري_ريميمبير` | `ampup_memory.client.AmpUpMemory.remember` | دالة |
| `امبوب_ميموري_كلينت_امب_وب_ميموري_ريوارد` | `ampup_memory.client.AmpUpMemory.reward` | دالة |
| `امبوب_ميموري_كلينت_امب_وب_ميموري_سيرتش` | `ampup_memory.client.AmpUpMemory.search` | دالة |
| `امبوب_ميموري_كلينت_امب_وب_ميموري_سيسيون` | `ampup_memory.client.AmpUpMemory.session` | دالة |
| `امبوب_ميموري_كلينت_امب_وب_ميموري_فروم_بروفيل` | `ampup_memory.client.AmpUpMemory.from_profile` | دالة |
| `امبوب_ميموري_كلينت_امب_وب_ميموري_فور_تينانت` | `ampup_memory.client.AmpUpMemory.for_tenant` | دالة |
| `امبوب_ميموري_كلينت_امب_وب_ميموري_فور_وسير` | `ampup_memory.client.AmpUpMemory.for_user` | دالة |
| `امبوب_ميموري_كلينت_امب_وب_ميموري_فورجيت` | `ampup_memory.client.AmpUpMemory.forget` | دالة |
| `امبوب_ميموري_كلينت_امب_وب_ميموري_كونيكت` | `ampup_memory.client.AmpUpMemory.connect` | دالة |
| `امبوب_ميموري_كلينت_امب_وب_ميموري_كويري` | `ampup_memory.client.AmpUpMemory.query` | دالة |
| `امبوب_ميموري_كلينت_امب_وب_ميموري_مي` | `ampup_memory.client.AmpUpMemory.me` | دالة |
| `امبوب_ميموري_كلينت_امب_وب_ميموري_يبيسود` | `ampup_memory.client.AmpUpMemory.episode` | دالة |
| `امبوب_ميموري_كلينت_امب_وب_ميموري_ينجيست` | `ampup_memory.client.AmpUpMemory.ingest` | دالة |
| `امبوب_ميموري_كلينت_تينانتس` | `ampup_memory.client.Tenants` | دالة |
| `امبوب_ميموري_كلينت_تينانتس_احذف` | `ampup_memory.client.Tenants.delete` | دالة |
| `امبوب_ميموري_كلينت_تينانتس_جلب` | `ampup_memory.client.Tenants.get` | دالة |
| `امبوب_ميموري_كلينت_تينانتس_فورجيت_وسير` | `ampup_memory.client.Tenants.forget_user` | دالة |
| `امبوب_ميموري_كلينت_تينانتس_قائمة` | `ampup_memory.client.Tenants.list` | دالة |
| `امبوب_ميموري_كلينت_تينانتس_ينسور` | `ampup_memory.client.Tenants.ensure` | دالة |
| `امبوب_ميموري_كلينت_سيسيون` | `ampup_memory.client.Session` | دالة |
| `امبوب_ميموري_كلينت_سيسيون_ادفيك` | `ampup_memory.client.Session.advice` | دالة |
| `امبوب_ميموري_كلينت_سيسيون_نهاية` | `ampup_memory.client.Session.end` | دالة |
| `امبوب_ميموري_كلينت_ميكروس` | `ampup_memory.client.micros` | دالة |
| `امبوب_ميموري_كلينت_هيت` | `ampup_memory.client.Hit` | دالة |
| `امبوب_ميموري_كلينت_يبيسود` | `ampup_memory.client.Episode` | دالة |
| `امبوب_ميموري_ينتيجراتيونس_اجينت_فراميورك_اجينت_فراميورك_ميموري` | `ampup_memory.integrations.agent_framework.AgentFrameworkMemory` | دالة |
| `امبوب_ميموري_ينتيجراتيونس_اجينت_فراميورك_اجينت_فراميورك_ميموري_بعد_شغّل` | `ampup_memory.integrations.agent_framework.AgentFrameworkMemory.after_run` | دالة |
| `امبوب_ميموري_ينتيجراتيونس_اجينت_فراميورك_اجينت_فراميورك_ميموري_تولس` | `ampup_memory.integrations.agent_framework.AgentFrameworkMemory.tools` | دالة |
| `امبوب_ميموري_ينتيجراتيونس_اجينت_فراميورك_اجينت_فراميورك_ميموري_قبل_شغّل` | `ampup_memory.integrations.agent_framework.AgentFrameworkMemory.before_run` | دالة |
| `امبوب_ميموري_ينتيجراتيونس_اجينت_فراميورك_اجينت_فراميورك_ميموري_كونفيرساتيون` | `ampup_memory.integrations.agent_framework.AgentFrameworkMemory.conversation` | دالة |
| `امبوب_ميموري_ينتيجراتيونس_اجينت_فراميورك_اجينت_فراميورك_ميموري_نهاية` | `ampup_memory.integrations.agent_framework.AgentFrameworkMemory.end` | دالة |
| `امبوب_ميموري_ينتيجراتيونس_اجينت_فراميورك_اجينت_فراميورك_ميموري_نهاية_كل` | `ampup_memory.integrations.agent_framework.AgentFrameworkMemory.end_all` | دالة |
| `امبوب_ميموري_ينتيجراتيونس_فابي_تولس` | `ampup_memory.integrations.vapi.tools` | دالة |
| `امبوب_ميموري_ينتيجراتيونس_فابي_فابي_ميموري` | `ampup_memory.integrations.vapi.VapiMemory` | دالة |
| `امبوب_ميموري_ينتيجراتيونس_فابي_فابي_ميموري_اوثوريزيد` | `ampup_memory.integrations.vapi.VapiMemory.authorized` | دالة |
| `امبوب_ميموري_ينتيجراتيونس_فابي_فابي_ميموري_كلينت` | `ampup_memory.integrations.vapi.VapiMemory.client` | دالة |
| `امبوب_ميموري_ينتيجراتيونس_فابي_فابي_ميموري_هاندل` | `ampup_memory.integrations.vapi.VapiMemory.handle` | دالة |
| `امبوب_ميموري_ينتيجراتيونس_كلاود_اجينت_سدك_كلاود_اجينت_ميموري` | `ampup_memory.integrations.claude_agent_sdk.ClaudeAgentMemory` | دالة |
| `امبوب_ميموري_ينتيجراتيونس_كلاود_اجينت_سدك_كلاود_اجينت_ميموري_خيارات` | `ampup_memory.integrations.claude_agent_sdk.ClaudeAgentMemory.options` | دالة |
| `امبوب_ميموري_ينتيجراتيونس_كلاود_اجينت_سدك_كلاود_اجينت_ميموري_مكب_سيرفير` | `ampup_memory.integrations.claude_agent_sdk.ClaudeAgentMemory.mcp_server` | دالة |
| `امبوب_ميموري_ينتيجراتيونس_كلاود_اجينت_سدك_كلاود_اجينت_ميموري_نهاية` | `ampup_memory.integrations.claude_agent_sdk.ClaudeAgentMemory.end` | دالة |
| `امبوب_ميموري_ينتيجراتيونس_لانجراف_لانج_جراف_ميموري` | `ampup_memory.integrations.langgraph.LangGraphMemory` | دالة |
| `امبوب_ميموري_ينتيجراتيونس_لانجراف_لانج_جراف_ميموري_افتير_اجينت` | `ampup_memory.integrations.langgraph.LangGraphMemory.aafter_agent` | دالة |
| `امبوب_ميموري_ينتيجراتيونس_لانجراف_لانج_جراف_ميموري_اوراب_موديل_استدعاء` | `ampup_memory.integrations.langgraph.LangGraphMemory.awrap_model_call` | دالة |
| `امبوب_ميموري_ينتيجراتيونس_لانجراف_لانج_جراف_ميموري_ايند` | `ampup_memory.integrations.langgraph.LangGraphMemory.aend` | دالة |
| `امبوب_ميموري_ينتيجراتيونس_لانجراف_لانج_جراف_ميموري_بعد_اجينت` | `ampup_memory.integrations.langgraph.LangGraphMemory.after_agent` | دالة |
| `امبوب_ميموري_ينتيجراتيونس_لانجراف_لانج_جراف_ميموري_نهاية` | `ampup_memory.integrations.langgraph.LangGraphMemory.end` | دالة |
| `امبوب_ميموري_ينتيجراتيونس_لانجراف_لانج_جراف_ميموري_وراب_موديل_استدعاء` | `ampup_memory.integrations.langgraph.LangGraphMemory.wrap_model_call` | دالة |
| `امبوب_ميموري_ينتيجراتيونس_وبيني_اجينتس_افتح_AI_اجينتس_ميموري` | `ampup_memory.integrations.openai_agents.OpenAIAgentsMemory` | دالة |
| `امبوب_ميموري_ينتيجراتيونس_وبيني_اجينتس_افتح_AI_اجينتس_ميموري_شغّل_إعداد` | `ampup_memory.integrations.openai_agents.OpenAIAgentsMemory.run_config` | دالة |
| `امبوب_ميموري_ينتيجراتيونس_وبيني_اجينتس_افتح_AI_اجينتس_ميموري_نهاية` | `ampup_memory.integrations.openai_agents.OpenAIAgentsMemory.end` | دالة |
| `امبوب_ميموري_كريدينتيالس_SIGN_IN` | `ampup_memory.credentials.SIGN_IN` | ثابت |
| `امبوب_ميموري_كلينت_ينجيست_BATCH` | `ampup_memory.client.INGEST_BATCH` | ثابت |
| `امبوب_ميموري_ينتيجراتيونس_GUIDE` | `ampup_memory.integrations.GUIDE` | ثابت |
| `امبوب_ميموري_ينتيجراتيونس_اجينت_فراميورك_ريميمبير_ديسكريبتيون` | `ampup_memory.integrations.agent_framework.REMEMBER_DESCRIPTION` | ثابت |
| `امبوب_ميموري_ينتيجراتيونس_اجينت_فراميورك_سيرتش_ديسكريبتيون` | `ampup_memory.integrations.agent_framework.SEARCH_DESCRIPTION` | ثابت |
| `امبوب_ميموري_ينتيجراتيونس_فابي_MAX_BODY` | `ampup_memory.integrations.vapi.MAX_BODY` | ثابت |
| `امبوب_ميموري_ينتيجراتيونس_فابي_ريميمبير_ديسكريبتيون` | `ampup_memory.integrations.vapi.REMEMBER_DESCRIPTION` | ثابت |
| `امبوب_ميموري_ينتيجراتيونس_فابي_سيرتش_ديسكريبتيون` | `ampup_memory.integrations.vapi.SEARCH_DESCRIPTION` | ثابت |
| `امبوب_ميموري_ينتيجراتيونس_كلاود_اجينت_سدك_GUIDE` | `ampup_memory.integrations.claude_agent_sdk.GUIDE` | ثابت |
| `امبوب_ميموري_ينتيجراتيونس_كلاود_اجينت_سدك_ريميمبير_ديسكريبتيون` | `ampup_memory.integrations.claude_agent_sdk.REMEMBER_DESCRIPTION` | ثابت |
| `امبوب_ميموري_ينتيجراتيونس_كلاود_اجينت_سدك_سيرتش_ديسكريبتيون` | `ampup_memory.integrations.claude_agent_sdk.SEARCH_DESCRIPTION` | ثابت |
| `امبوب_ميموري_ينتيجراتيونس_كلاود_اجينت_سدك_سيرفير` | `ampup_memory.integrations.claude_agent_sdk.SERVER` | ثابت |
| `امبوب_ميموري_ينتيجراتيونس_لانجراف_GUIDE` | `ampup_memory.integrations.langgraph.GUIDE` | ثابت |
| `امبوب_ميموري_ينتيجراتيونس_لانجراف_ريميمبير_ديسكريبتيون` | `ampup_memory.integrations.langgraph.REMEMBER_DESCRIPTION` | ثابت |
| `امبوب_ميموري_ينتيجراتيونس_لانجراف_سيرتش_ديسكريبتيون` | `ampup_memory.integrations.langgraph.SEARCH_DESCRIPTION` | ثابت |
| `امبوب_ميموري_ينتيجراتيونس_وبيني_اجينتس_GUIDE` | `ampup_memory.integrations.openai_agents.GUIDE` | ثابت |
| `امبوب_ميموري_ينتيجراتيونس_وبيني_اجينتس_ريميمبير_ديسكريبتيون` | `ampup_memory.integrations.openai_agents.REMEMBER_DESCRIPTION` | ثابت |
| `امبوب_ميموري_ينتيجراتيونس_وبيني_اجينتس_سيرتش_ديسكريبتيون` | `ampup_memory.integrations.openai_agents.SEARCH_DESCRIPTION` | ثابت |
