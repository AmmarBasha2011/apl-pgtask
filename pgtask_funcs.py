"""مولّد تلقائياً — مكتبة pgtask لـ APL.

مكتبة pgtask للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pgtask، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PGTASK_FUNCS = {
    "بجتاسك_كلينت_باتش_ترانساكتيون_كورسور": "pgtask.client.BatchTransactionCursor",
    "بجتاسك_كلينت_باتش_ترانساكتيون_كورسور_فيتشال": "pgtask.client.BatchTransactionCursor.fetchall",
    "بجتاسك_كلينت_باتش_ترانساكتيون_كونيكتيون": "pgtask.client.BatchTransactionConnection",
    "بجتاسك_كلينت_باتش_ترانساكتيون_كونيكتيون_يكسيكوت": "pgtask.client.BatchTransactionConnection.execute",
    "بجتاسك_كلينت_تاسك": "pgtask.client.Task",
    "بجتاسك_كلينت_تاسك_انتظار_فور_سيجنال": "pgtask.client.Task.wait_for_signal",
    "بجتاسك_كلينت_تاسك_انتظار_فور_نتيجة": "pgtask.client.Task.wait_for_result",
    "بجتاسك_كلينت_تاسك_حدّث": "pgtask.client.TaskUpdate",
    "بجتاسك_كلينت_تاسك_حدّث_فروم_ناتيف": "pgtask.client.TaskUpdate.from_native",
    "بجتاسك_كلينت_تاسك_ديفينيتيون": "pgtask.client.TaskDefinition",
    "بجتاسك_كلينت_تاسك_ديفينيتيون_ريكويست": "pgtask.client.TaskDefinition.request",
    "بجتاسك_كلينت_تاسك_ريجيستري": "pgtask.client.TaskRegistry",
    "بجتاسك_كلينت_تاسك_ريجيستري_تاسك": "pgtask.client.TaskRegistry.task",
    "بجتاسك_كلينت_تاسك_سباون": "pgtask.client.Task.spawn",
    "بجتاسك_كلينت_تاسك_ستيب": "pgtask.client.Task.step",
    "بجتاسك_كلينت_تاسك_فروم_ناتيف": "pgtask.client.Task.from_native",
    "بجتاسك_كلينت_تاسك_نتيجة": "pgtask.client.TaskResult",
    "بجتاسك_كلينت_تاسك_نتيجة_فروم_ناتيف": "pgtask.client.TaskResult.from_native",
    "بجتاسك_كلينت_تاسك_نوم_فور": "pgtask.client.Task.sleep_for",
    "بجتاسك_كلينت_تاسك_نوم_ونتيل": "pgtask.client.Task.sleep_until",
    "بجتاسك_كلينت_تاسك_هاندل": "pgtask.client.TaskHandle",
    "بجتاسك_كلينت_تاسك_هاندل_سيجنال": "pgtask.client.TaskHandle.signal",
    "بجتاسك_كلينت_تاسك_هاندل_كانسيل": "pgtask.client.TaskHandle.cancel",
    "بجتاسك_كلينت_تاسك_هاندل_نتيجة": "pgtask.client.TaskHandle.result",
    "بجتاسك_كلينت_تاسك_هاندل_واتش": "pgtask.client.TaskHandle.watch",
    "بجتاسك_كلينت_تاسك_هاندل_ينسبيكت": "pgtask.client.TaskHandle.inspect",
    "بجتاسك_كلينت_ترانساكتيون_كورسور": "pgtask.client.TransactionCursor",
    "بجتاسك_كلينت_ترانساكتيون_كورسور_فيتشون": "pgtask.client.TransactionCursor.fetchone",
    "بجتاسك_كلينت_ترانساكتيون_كونيكتيون": "pgtask.client.TransactionConnection",
    "بجتاسك_كلينت_ترانساكتيون_كونيكتيون_يكسيكوت": "pgtask.client.TransactionConnection.execute",
    "بجتاسك_كلينت_تشيكبوينت": "pgtask.client.Checkpoint",
    "بجتاسك_كلينت_جلب_كورينت_تاسك": "pgtask.client.get_current_task",
    "بجتاسك_كلينت_كلينت": "pgtask.client.Client",
    "بجتاسك_كلينت_كلينت_احذف_كونكورينسي_حد": "pgtask.client.Client.delete_concurrency_limit",
    "بجتاسك_كلينت_كلينت_انتظار_نتيجة": "pgtask.client.Client.wait_result",
    "بجتاسك_كلينت_كلينت_تاسك": "pgtask.client.Client.task",
    "بجتاسك_كلينت_كلينت_تاسك_نتيجة": "pgtask.client.Client.task_result",
    "بجتاسك_كلينت_كلينت_ضبط_كونكورينسي_حد": "pgtask.client.Client.set_concurrency_limit",
    "بجتاسك_كلينت_كلينت_كانسيل": "pgtask.client.Client.cancel",
    "بجتاسك_كلينت_كلينت_كونيكت": "pgtask.client.Client.connect",
    "بجتاسك_كلينت_كلينت_ميجرات": "pgtask.client.Client.migrate",
    "بجتاسك_كلينت_كلينت_واتش_تاسك": "pgtask.client.Client.watch_task",
    "بجتاسك_كلينت_كلينت_يميت_سيجنال": "pgtask.client.Client.emit_signal",
    "بجتاسك_كلينت_كلينت_ينكويوي": "pgtask.client.Client.enqueue",
    "بجتاسك_كلينت_كلينت_ينكويوي_عند": "pgtask.client.Client.enqueue_on",
    "بجتاسك_كلينت_كلينت_ينكويوي_كثير": "pgtask.client.Client.enqueue_many",
    "بجتاسك_كلينت_كلينت_ينكويوي_كثير_عند": "pgtask.client.Client.enqueue_many_on",
    "بجتاسك_كلينت_وركير": "pgtask.client.Worker",
    "بجتاسك_كلينت_وركير_شغّل": "pgtask.client.Worker.run",
    "بجتاسك_كلينت_وركير_شوتدون": "pgtask.client.Worker.shutdown",
    "بجتاسك_كلينت_ينكويوي_ريكويست": "pgtask.client.EnqueueRequest",
}

PGTASK_CONSTS = {
}

IMPORT_MODULES = ['pgtask', 'pgtask.client']
IMPORT_CHECK = r"(?<![\w.])(?:pgtask)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PGTASK_HELP = [
    "# pgtask - مكتبة pgtask للغة APL",
]

_PGTASK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pgtask_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PGTASK_CONSTS:
        return PGTASK_CONSTS[word]
    if word in PGTASK_FUNCS:
        return PGTASK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PGTASK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PGTASK_TOKEN.sub(_pgtask_replace, text)
