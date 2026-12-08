"""مولّد تلقائياً — مكتبة toolbox_sdk لـ APL.

مكتبة toolbox_sdk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية toolbox_sdk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TOOLBOX_SDK_FUNCS = {
    "تولبوكس_سدك_أنواع_تاسك_نتيجة": "toolbox_sdk.types.TaskResult",
    "تولبوكس_سدك_أنواع_تاسك_نتيجة_إلى_قاموس": "toolbox_sdk.types.TaskResult.to_dict",
    "تولبوكس_سدك_أنواع_تاسك_نتيجة_جلب_سيرياليزابل_ملف_باثس": "toolbox_sdk.types.TaskResult.get_serializable_file_paths",
    "تولبوكس_سدك_أنواع_تاسك_نتيجة_جلب_كل_ملف_باثس": "toolbox_sdk.types.TaskResult.get_all_file_paths",
    "تولبوكس_سدك_أنواع_تاسك_نتيجة_جلب_ملف_مسار": "toolbox_sdk.types.TaskResult.get_file_path",
    "تولبوكس_سدك_أنواع_تاسك_نتيجة_جلب_ملف_مسار_اس_نص": "toolbox_sdk.types.TaskResult.get_file_path_as_string",
    "تولبوكس_سدك_أنواع_تاسك_نتيجة_ريجيستير_دونلوديد_ملف": "toolbox_sdk.types.TaskResult.register_downloaded_file",
    "تولبوكس_سدك_أنواع_تاسك_نتيجة_هل_ملف_اوتبوت": "toolbox_sdk.types.TaskResult.is_file_output",
    "تولبوكس_سدك_أنواع_دونلود_إعداد": "toolbox_sdk.types.DownloadConfig",
    "تولبوكس_سدك_كلينت_إعادة_محاولة_مزخرف": "toolbox_sdk.client.retry_decorator",
    "تولبوكس_سدك_كلينت_تاسك": "toolbox_sdk.client.Task",
    "تولبوكس_سدك_كلينت_تاسك_انتظار_فور_كومبليتيون": "toolbox_sdk.client.Task.wait_for_completion",
    "تولبوكس_سدك_كلينت_تاسك_تشيك_ستاتوس": "toolbox_sdk.client.Task.check_status",
    "تولبوكس_سدك_كلينت_تول": "toolbox_sdk.client.Tool",
    "تولبوكس_سدك_كلينت_تول_سوبميت": "toolbox_sdk.client.Tool.submit",
    "تولبوكس_سدك_كلينت_تولبوكس_كلينت": "toolbox_sdk.client.ToolboxClient",
    "تولبوكس_سدك_كلينت_تولبوكس_كلينت_تول": "toolbox_sdk.client.ToolboxClient.tool",
    "تولبوكس_سدك_كلينت_تولبوكس_كلينت_دونلود_ريسولتس": "toolbox_sdk.client.ToolboxClient.download_results",
    "تولبوكس_سدك_كلينت_تولبوكس_كلينت_دونلود_ملف": "toolbox_sdk.client.ToolboxClient.download_file",
    "تولبوكس_سدك_كلينت_تولبوكس_كلينت_كونفيجور_لوجير": "toolbox_sdk.client.ToolboxClient.configure_logger",
    "تولبوكس_سدك_كلينت_تولبوكس_كلينت_وبلود_ملف": "toolbox_sdk.client.ToolboxClient.upload_file",
    "تولبوكس_سدك_كلينت_ملف_وبلود_مونيتور": "toolbox_sdk.client.FileUploadMonitor",
    "تولبوكس_سدك_كلينت_ملف_وبلود_مونيتور_وبلود_رد_نداء": "toolbox_sdk.client.FileUploadMonitor.upload_callback",
    "تولبوكس_سدك_ميم_أنواع_جلب_يكستينسيون_فروم_ميم": "toolbox_sdk.mime_types.get_extension_from_mime",
    "تولبوكس_سدك_يكسيبتيونس_تولبوكس_API_خطأ": "toolbox_sdk.exceptions.ToolboxAPIError",
    "تولبوكس_سدك_يكسيبتيونس_تولبوكس_خطأ": "toolbox_sdk.exceptions.ToolboxError",
    "تولبوكس_سدك_يكسيبتيونس_تولبوكس_مهلة_خطأ": "toolbox_sdk.exceptions.ToolboxTimeoutError",
}

TOOLBOX_SDK_CONSTS = {
}

IMPORT_MODULES = ['toolbox_sdk', 'toolbox_sdk.client', 'toolbox_sdk.exceptions', 'toolbox_sdk.mime_types', 'toolbox_sdk.types']
IMPORT_CHECK = r"(?<![\w.])(?:toolbox_sdk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TOOLBOX_SDK_HELP = [
    "# toolbox_sdk - مكتبة toolbox_sdk للغة APL",
]

_TOOLBOX_SDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _toolbox_sdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TOOLBOX_SDK_CONSTS:
        return TOOLBOX_SDK_CONSTS[word]
    if word in TOOLBOX_SDK_FUNCS:
        return TOOLBOX_SDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TOOLBOX_SDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TOOLBOX_SDK_TOKEN.sub(_toolbox_sdk_replace, text)
