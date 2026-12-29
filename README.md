Last updated: 2026-12-06

# مكتبة pgtask للغة APL

مكتبة pgtask للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pgtask`.

## التثبيت

```
عمار مكتبة تحميل pgtask
```

أو من داخل مشروعك:

```apl
استورد pgtask
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pgtask`، فلازم تكون متسطبة:

```
pip install pgtask
```

## الكلمات اللي بتضيفها

**51 عنصراً عربياً** (الدوال: 51، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بجتاسك_كلينت_باتش_ترانساكتيون_كورسور` | `pgtask.client.BatchTransactionCursor` | دالة |
| `بجتاسك_كلينت_باتش_ترانساكتيون_كورسور_فيتشال` | `pgtask.client.BatchTransactionCursor.fetchall` | دالة |
| `بجتاسك_كلينت_باتش_ترانساكتيون_كونيكتيون` | `pgtask.client.BatchTransactionConnection` | دالة |
| `بجتاسك_كلينت_باتش_ترانساكتيون_كونيكتيون_يكسيكوت` | `pgtask.client.BatchTransactionConnection.execute` | دالة |
| `بجتاسك_كلينت_تاسك` | `pgtask.client.Task` | دالة |
| `بجتاسك_كلينت_تاسك_انتظار_فور_سيجنال` | `pgtask.client.Task.wait_for_signal` | دالة |
| `بجتاسك_كلينت_تاسك_انتظار_فور_نتيجة` | `pgtask.client.Task.wait_for_result` | دالة |
| `بجتاسك_كلينت_تاسك_حدّث` | `pgtask.client.TaskUpdate` | دالة |
| `بجتاسك_كلينت_تاسك_حدّث_فروم_ناتيف` | `pgtask.client.TaskUpdate.from_native` | دالة |
| `بجتاسك_كلينت_تاسك_ديفينيتيون` | `pgtask.client.TaskDefinition` | دالة |
| `بجتاسك_كلينت_تاسك_ديفينيتيون_ريكويست` | `pgtask.client.TaskDefinition.request` | دالة |
| `بجتاسك_كلينت_تاسك_ريجيستري` | `pgtask.client.TaskRegistry` | دالة |
| `بجتاسك_كلينت_تاسك_ريجيستري_تاسك` | `pgtask.client.TaskRegistry.task` | دالة |
| `بجتاسك_كلينت_تاسك_سباون` | `pgtask.client.Task.spawn` | دالة |
| `بجتاسك_كلينت_تاسك_ستيب` | `pgtask.client.Task.step` | دالة |
| `بجتاسك_كلينت_تاسك_فروم_ناتيف` | `pgtask.client.Task.from_native` | دالة |
| `بجتاسك_كلينت_تاسك_نتيجة` | `pgtask.client.TaskResult` | دالة |
| `بجتاسك_كلينت_تاسك_نتيجة_فروم_ناتيف` | `pgtask.client.TaskResult.from_native` | دالة |
| `بجتاسك_كلينت_تاسك_نوم_فور` | `pgtask.client.Task.sleep_for` | دالة |
| `بجتاسك_كلينت_تاسك_نوم_ونتيل` | `pgtask.client.Task.sleep_until` | دالة |
| `بجتاسك_كلينت_تاسك_هاندل` | `pgtask.client.TaskHandle` | دالة |
| `بجتاسك_كلينت_تاسك_هاندل_سيجنال` | `pgtask.client.TaskHandle.signal` | دالة |
| `بجتاسك_كلينت_تاسك_هاندل_كانسيل` | `pgtask.client.TaskHandle.cancel` | دالة |
| `بجتاسك_كلينت_تاسك_هاندل_نتيجة` | `pgtask.client.TaskHandle.result` | دالة |
| `بجتاسك_كلينت_تاسك_هاندل_واتش` | `pgtask.client.TaskHandle.watch` | دالة |
| `بجتاسك_كلينت_تاسك_هاندل_ينسبيكت` | `pgtask.client.TaskHandle.inspect` | دالة |
| `بجتاسك_كلينت_ترانساكتيون_كورسور` | `pgtask.client.TransactionCursor` | دالة |
| `بجتاسك_كلينت_ترانساكتيون_كورسور_فيتشون` | `pgtask.client.TransactionCursor.fetchone` | دالة |
| `بجتاسك_كلينت_ترانساكتيون_كونيكتيون` | `pgtask.client.TransactionConnection` | دالة |
| `بجتاسك_كلينت_ترانساكتيون_كونيكتيون_يكسيكوت` | `pgtask.client.TransactionConnection.execute` | دالة |
| `بجتاسك_كلينت_تشيكبوينت` | `pgtask.client.Checkpoint` | دالة |
| `بجتاسك_كلينت_جلب_كورينت_تاسك` | `pgtask.client.get_current_task` | دالة |
| `بجتاسك_كلينت_كلينت` | `pgtask.client.Client` | دالة |
| `بجتاسك_كلينت_كلينت_احذف_كونكورينسي_حد` | `pgtask.client.Client.delete_concurrency_limit` | دالة |
| `بجتاسك_كلينت_كلينت_انتظار_نتيجة` | `pgtask.client.Client.wait_result` | دالة |
| `بجتاسك_كلينت_كلينت_تاسك` | `pgtask.client.Client.task` | دالة |
| `بجتاسك_كلينت_كلينت_تاسك_نتيجة` | `pgtask.client.Client.task_result` | دالة |
| `بجتاسك_كلينت_كلينت_ضبط_كونكورينسي_حد` | `pgtask.client.Client.set_concurrency_limit` | دالة |
| `بجتاسك_كلينت_كلينت_كانسيل` | `pgtask.client.Client.cancel` | دالة |
| `بجتاسك_كلينت_كلينت_كونيكت` | `pgtask.client.Client.connect` | دالة |
| `بجتاسك_كلينت_كلينت_ميجرات` | `pgtask.client.Client.migrate` | دالة |
| `بجتاسك_كلينت_كلينت_واتش_تاسك` | `pgtask.client.Client.watch_task` | دالة |
| `بجتاسك_كلينت_كلينت_يميت_سيجنال` | `pgtask.client.Client.emit_signal` | دالة |
| `بجتاسك_كلينت_كلينت_ينكويوي` | `pgtask.client.Client.enqueue` | دالة |
| `بجتاسك_كلينت_كلينت_ينكويوي_عند` | `pgtask.client.Client.enqueue_on` | دالة |
| `بجتاسك_كلينت_كلينت_ينكويوي_كثير` | `pgtask.client.Client.enqueue_many` | دالة |
| `بجتاسك_كلينت_كلينت_ينكويوي_كثير_عند` | `pgtask.client.Client.enqueue_many_on` | دالة |
| `بجتاسك_كلينت_وركير` | `pgtask.client.Worker` | دالة |
| `بجتاسك_كلينت_وركير_شغّل` | `pgtask.client.Worker.run` | دالة |
| `بجتاسك_كلينت_وركير_شوتدون` | `pgtask.client.Worker.shutdown` | دالة |
| `بجتاسك_كلينت_ينكويوي_ريكويست` | `pgtask.client.EnqueueRequest` | دالة |
