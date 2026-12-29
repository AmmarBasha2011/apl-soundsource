"""مولّد تلقائياً — مكتبة soundsource لـ APL.

مكتبة soundsource للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية soundsource، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SOUNDSOURCE_FUNCS = {
    "مكتبة_إعداد_إعداد": "soundsource.config.Config",
    "مكتبة_إعداد_إعداد_جلب_هيديرس": "soundsource.config.Config.get_headers",
    "مكتبة_إعداد_إعداد_فروم_ينف": "soundsource.config.Config.from_env",
    "مكتبة_كلينت_اسينك_ساوند_ساورك": "soundsource.client.AsyncSoundSource",
    "مكتبة_كلينت_اسينك_ساوند_ساورك_أغلق": "soundsource.client.AsyncSoundSource.close",
    "مكتبة_كلينت_اسينك_ساوند_ساورك_إنشاء_باتش": "soundsource.client.AsyncSoundSource.create_batch",
    "مكتبة_كلينت_اسينك_ساوند_ساورك_إنشاء_جوب": "soundsource.client.AsyncSoundSource.create_job",
    "مكتبة_كلينت_اسينك_ساوند_ساورك_احذف_جوب": "soundsource.client.AsyncSoundSource.delete_job",
    "مكتبة_كلينت_اسينك_ساوند_ساورك_انتظار_فور_كومبليتيون": "soundsource.client.AsyncSoundSource.wait_for_completion",
    "مكتبة_كلينت_اسينك_ساوند_ساورك_ترانسكريب_ورل": "soundsource.client.AsyncSoundSource.transcribe_url",
    "مكتبة_كلينت_اسينك_ساوند_ساورك_جلب_جوب": "soundsource.client.AsyncSoundSource.get_job",
    "مكتبة_كلينت_اسينك_ساوند_ساورك_قائمة_جوبس": "soundsource.client.AsyncSoundSource.list_jobs",
    "مكتبة_كلينت_اسينك_ساوند_ساورك_هيلث_تشيك": "soundsource.client.AsyncSoundSource.health_check",
    "مكتبة_كلينت_اسينك_ساوند_ساورك_وبلود_ملف": "soundsource.client.AsyncSoundSource.upload_file",
    "مكتبة_كلينت_ساوند_ساورك": "soundsource.client.SoundSource",
    "مكتبة_كلينت_ساوند_ساورك_أغلق": "soundsource.client.SoundSource.close",
    "مكتبة_كلينت_ساوند_ساورك_إنشاء_باتش": "soundsource.client.SoundSource.create_batch",
    "مكتبة_كلينت_ساوند_ساورك_إنشاء_جوب": "soundsource.client.SoundSource.create_job",
    "مكتبة_كلينت_ساوند_ساورك_احذف_جوب": "soundsource.client.SoundSource.delete_job",
    "مكتبة_كلينت_ساوند_ساورك_انتظار_فور_كومبليتيون": "soundsource.client.SoundSource.wait_for_completion",
    "مكتبة_كلينت_ساوند_ساورك_ترانسكريب_ورل": "soundsource.client.SoundSource.transcribe_url",
    "مكتبة_كلينت_ساوند_ساورك_جلب_جوب": "soundsource.client.SoundSource.get_job",
    "مكتبة_كلينت_ساوند_ساورك_قائمة_جوبس": "soundsource.client.SoundSource.list_jobs",
    "مكتبة_كلينت_ساوند_ساورك_هيلث_تشيك": "soundsource.client.SoundSource.health_check",
    "مكتبة_كلينت_ساوند_ساورك_وبلود_ملف": "soundsource.client.SoundSource.upload_file",
    "مكتبة_موديلس_إنشاء_جوب_ريكويست": "soundsource.models.CreateJobRequest",
    "مكتبة_موديلس_اوديو_جوب": "soundsource.models.AudioJob",
    "مكتبة_موديلس_اوديو_فورمات": "soundsource.models.AudioFormat",
    "مكتبة_موديلس_باتش_نتيجة": "soundsource.models.BatchResult",
    "مكتبة_موديلس_ترانسكريبتيون_سيجمينت": "soundsource.models.TranscriptionSegment",
    "مكتبة_موديلس_ترانسكريبتيون_نتيجة": "soundsource.models.TranscriptionResult",
    "مكتبة_موديلس_جوب_ستاتوس": "soundsource.models.JobStatus",
    "مكتبة_موديلس_جوب_قائمة": "soundsource.models.JobList",
    "مكتبة_وتيلس_أسّي_باكوف": "soundsource.utils.exponential_backoff",
    "مكتبة_ويبهوكس_ويبهوك_فيريفير": "soundsource.webhooks.WebhookVerifier",
    "مكتبة_ويبهوكس_ويبهوك_فيريفير_فيريفي": "soundsource.webhooks.WebhookVerifier.verify",
    "مكتبة_يكسيبتيونس_اوثينتيكاتيون_خطأ": "soundsource.exceptions.AuthenticationError",
    "مكتبة_يكسيبتيونس_ساوند_ساورك_خطأ": "soundsource.exceptions.SoundSourceError",
    "مكتبة_يكسيبتيونس_سيرفير_خطأ": "soundsource.exceptions.ServerError",
    "مكتبة_يكسيبتيونس_فاليداتيون_خطأ": "soundsource.exceptions.ValidationError",
    "مكتبة_يكسيبتيونس_معدل_حد_خطأ": "soundsource.exceptions.RateLimitError",
    "مكتبة_يكسيبتيونس_نوت_فاوند_خطأ": "soundsource.exceptions.NotFoundError",
}

SOUNDSOURCE_CONSTS = {
    "مكتبة_إعداد_افتراضي_BASE_URL": "soundsource.config.DEFAULT_BASE_URL",
    "مكتبة_إعداد_افتراضي_MAX_ريتريس": "soundsource.config.DEFAULT_MAX_RETRIES",
    "مكتبة_إعداد_افتراضي_مهلة": "soundsource.config.DEFAULT_TIMEOUT",
    "مكتبة_موديلس_اوديو_فورمات_FLAC": "soundsource.models.AudioFormat.FLAC",
    "مكتبة_موديلس_اوديو_فورمات_M4A": "soundsource.models.AudioFormat.M4A",
    "مكتبة_موديلس_اوديو_فورمات_MP3": "soundsource.models.AudioFormat.MP3",
    "مكتبة_موديلس_اوديو_فورمات_OGG": "soundsource.models.AudioFormat.OGG",
    "مكتبة_موديلس_اوديو_فورمات_WAV": "soundsource.models.AudioFormat.WAV",
    "مكتبة_موديلس_جوب_ستاتوس_بروسيسينج": "soundsource.models.JobStatus.PROCESSING",
    "مكتبة_موديلس_جوب_ستاتوس_بيندينج": "soundsource.models.JobStatus.PENDING",
    "مكتبة_موديلس_جوب_ستاتوس_فيليد": "soundsource.models.JobStatus.FAILED",
    "مكتبة_موديلس_جوب_ستاتوس_كومبليتيد": "soundsource.models.JobStatus.COMPLETED",
}

IMPORT_MODULES = ['soundsource', 'soundsource.client', 'soundsource.config', 'soundsource.exceptions', 'soundsource.models', 'soundsource.utils', 'soundsource.webhooks']
IMPORT_CHECK = r"(?<![\w.])(?:soundsource)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SOUNDSOURCE_HELP = [
    "# soundsource - مكتبة soundsource للغة APL",
]

_SOUNDSOURCE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _soundsource_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SOUNDSOURCE_CONSTS:
        return SOUNDSOURCE_CONSTS[word]
    if word in SOUNDSOURCE_FUNCS:
        return SOUNDSOURCE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SOUNDSOURCE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SOUNDSOURCE_TOKEN.sub(_soundsource_replace, text)
