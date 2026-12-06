"""مولّد تلقائياً — مكتبة mongorun لـ APL.

مكتبة mrun للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mrun، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MONGORUN_FUNCS = {
    "مرون_مرون_M_شغّل_تول": "mrun.mrun.MRunTool",
    "مرون_مرون_M_شغّل_تول_إيقاف": "mrun.mrun.MRunTool.stop",
    "مرون_مرون_M_شغّل_تول_انتظار_فور": "mrun.mrun.MRunTool.wait_for",
    "مرون_مرون_M_شغّل_تول_اوث_كلينت": "mrun.mrun.MRunTool.auth_client",
    "مرون_مرون_M_شغّل_تول_بدء": "mrun.mrun.MRunTool.start",
    "مرون_مرون_M_شغّل_تول_جلب_تاجس_من_بورت": "mrun.mrun.MRunTool.get_tags_of_port",
    "مرون_مرون_M_شغّل_تول_جلب_تاجيد": "mrun.mrun.MRunTool.get_tagged",
    "مرون_مرون_M_شغّل_تول_جلب_مونجو_D_فيرسيون": "mrun.mrun.MRunTool.getMongoDVersion",
    "مرون_مرون_M_شغّل_تول_ديسكوفير": "mrun.mrun.MRunTool.discover",
    "مرون_مرون_M_شغّل_تول_ريستارت": "mrun.mrun.MRunTool.restart",
    "مرون_مرون_M_شغّل_تول_شغّل": "mrun.mrun.MRunTool.run",
    "مرون_مرون_M_شغّل_تول_قائمة": "mrun.mrun.MRunTool.list",
    "مرون_مرون_M_شغّل_تول_كلينت": "mrun.mrun.MRunTool.client",
    "مرون_مرون_M_شغّل_تول_كيل": "mrun.mrun.MRunTool.kill",
    "مرون_مرون_M_شغّل_تول_هل_رونينج": "mrun.mrun.MRunTool.is_running",
    "مرون_مرون_M_شغّل_تول_ينيت": "mrun.mrun.MRunTool.init",
    "مرون_مرون_انتظار_فور_هوست": "mrun.mrun.wait_for_host",
    "مرون_مرون_شوتدون_هوست": "mrun.mrun.shutdown_host",
    "مرون_مرون_مونجو_كونيكتيون": "mrun.mrun.MongoConnection",
    "مرون_مرون_مين": "mrun.mrun.main",
    "مرون_وتيل_برينت_تابل_برينت_تابل": "mrun.util.print_table.print_table",
    "مرون_وتيل_كمدلينيتول_أساس_كمد_سطر_تول": "mrun.util.cmdlinetool.BaseCmdLineTool",
    "مرون_وتيل_كمدلينيتول_أساس_كمد_سطر_تول_حدّث_بروجريس": "mrun.util.cmdlinetool.BaseCmdLineTool.update_progress",
    "مرون_وتيل_كمدلينيتول_أساس_كمد_سطر_تول_شغّل": "mrun.util.cmdlinetool.BaseCmdLineTool.run",
}

MONGORUN_CONSTS = {
}

IMPORT_MODULES = ['mrun', 'mrun.mrun', 'mrun.util.cmdlinetool', 'mrun.util.print_table']
IMPORT_CHECK = r"(?<![\w.])(?:mrun)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MONGORUN_HELP = [
    "# mongorun - مكتبة mrun للغة APL",
]

_MONGORUN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mongorun_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MONGORUN_CONSTS:
        return MONGORUN_CONSTS[word]
    if word in MONGORUN_FUNCS:
        return MONGORUN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MONGORUN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MONGORUN_TOKEN.sub(_mongorun_replace, text)
