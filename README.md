Last updated: 2026-12-08

# مكتبة toolbox_sdk للغة APL

مكتبة toolbox_sdk للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `toolbox_sdk`.

## التثبيت

```
عمار مكتبة تحميل toolbox_sdk
```

أو من داخل مشروعك:

```apl
استورد toolbox_sdk
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `toolbox_sdk`، فلازم تكون متسطبة:

```
pip install toolbox-sdk
```

## الكلمات اللي بتضيفها

**27 عنصراً عربياً** (الدوال: 27، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تولبوكس_سدك_أنواع_تاسك_نتيجة` | `toolbox_sdk.types.TaskResult` | دالة |
| `تولبوكس_سدك_أنواع_تاسك_نتيجة_إلى_قاموس` | `toolbox_sdk.types.TaskResult.to_dict` | دالة |
| `تولبوكس_سدك_أنواع_تاسك_نتيجة_جلب_سيرياليزابل_ملف_باثس` | `toolbox_sdk.types.TaskResult.get_serializable_file_paths` | دالة |
| `تولبوكس_سدك_أنواع_تاسك_نتيجة_جلب_كل_ملف_باثس` | `toolbox_sdk.types.TaskResult.get_all_file_paths` | دالة |
| `تولبوكس_سدك_أنواع_تاسك_نتيجة_جلب_ملف_مسار` | `toolbox_sdk.types.TaskResult.get_file_path` | دالة |
| `تولبوكس_سدك_أنواع_تاسك_نتيجة_جلب_ملف_مسار_اس_نص` | `toolbox_sdk.types.TaskResult.get_file_path_as_string` | دالة |
| `تولبوكس_سدك_أنواع_تاسك_نتيجة_ريجيستير_دونلوديد_ملف` | `toolbox_sdk.types.TaskResult.register_downloaded_file` | دالة |
| `تولبوكس_سدك_أنواع_تاسك_نتيجة_هل_ملف_اوتبوت` | `toolbox_sdk.types.TaskResult.is_file_output` | دالة |
| `تولبوكس_سدك_أنواع_دونلود_إعداد` | `toolbox_sdk.types.DownloadConfig` | دالة |
| `تولبوكس_سدك_كلينت_إعادة_محاولة_مزخرف` | `toolbox_sdk.client.retry_decorator` | دالة |
| `تولبوكس_سدك_كلينت_تاسك` | `toolbox_sdk.client.Task` | دالة |
| `تولبوكس_سدك_كلينت_تاسك_انتظار_فور_كومبليتيون` | `toolbox_sdk.client.Task.wait_for_completion` | دالة |
| `تولبوكس_سدك_كلينت_تاسك_تشيك_ستاتوس` | `toolbox_sdk.client.Task.check_status` | دالة |
| `تولبوكس_سدك_كلينت_تول` | `toolbox_sdk.client.Tool` | دالة |
| `تولبوكس_سدك_كلينت_تول_سوبميت` | `toolbox_sdk.client.Tool.submit` | دالة |
| `تولبوكس_سدك_كلينت_تولبوكس_كلينت` | `toolbox_sdk.client.ToolboxClient` | دالة |
| `تولبوكس_سدك_كلينت_تولبوكس_كلينت_تول` | `toolbox_sdk.client.ToolboxClient.tool` | دالة |
| `تولبوكس_سدك_كلينت_تولبوكس_كلينت_دونلود_ريسولتس` | `toolbox_sdk.client.ToolboxClient.download_results` | دالة |
| `تولبوكس_سدك_كلينت_تولبوكس_كلينت_دونلود_ملف` | `toolbox_sdk.client.ToolboxClient.download_file` | دالة |
| `تولبوكس_سدك_كلينت_تولبوكس_كلينت_كونفيجور_لوجير` | `toolbox_sdk.client.ToolboxClient.configure_logger` | دالة |
| `تولبوكس_سدك_كلينت_تولبوكس_كلينت_وبلود_ملف` | `toolbox_sdk.client.ToolboxClient.upload_file` | دالة |
| `تولبوكس_سدك_كلينت_ملف_وبلود_مونيتور` | `toolbox_sdk.client.FileUploadMonitor` | دالة |
| `تولبوكس_سدك_كلينت_ملف_وبلود_مونيتور_وبلود_رد_نداء` | `toolbox_sdk.client.FileUploadMonitor.upload_callback` | دالة |
| `تولبوكس_سدك_ميم_أنواع_جلب_يكستينسيون_فروم_ميم` | `toolbox_sdk.mime_types.get_extension_from_mime` | دالة |
| `تولبوكس_سدك_يكسيبتيونس_تولبوكس_API_خطأ` | `toolbox_sdk.exceptions.ToolboxAPIError` | دالة |
| `تولبوكس_سدك_يكسيبتيونس_تولبوكس_خطأ` | `toolbox_sdk.exceptions.ToolboxError` | دالة |
| `تولبوكس_سدك_يكسيبتيونس_تولبوكس_مهلة_خطأ` | `toolbox_sdk.exceptions.ToolboxTimeoutError` | دالة |
