Last updated: 2026-12-29

# مكتبة soundsource للغة APL

مكتبة soundsource للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `soundsource`.

## التثبيت

```
عمار مكتبة تحميل soundsource
```

أو من داخل مشروعك:

```apl
استورد soundsource
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `soundsource`، فلازم تكون متسطبة:

```
pip install soundsource
```

## الكلمات اللي بتضيفها

**54 عنصراً عربياً** (الدوال: 42، الثوابت: 12).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكتبة_إعداد_إعداد` | `soundsource.config.Config` | دالة |
| `مكتبة_إعداد_إعداد_جلب_هيديرس` | `soundsource.config.Config.get_headers` | دالة |
| `مكتبة_إعداد_إعداد_فروم_ينف` | `soundsource.config.Config.from_env` | دالة |
| `مكتبة_كلينت_اسينك_ساوند_ساورك` | `soundsource.client.AsyncSoundSource` | دالة |
| `مكتبة_كلينت_اسينك_ساوند_ساورك_أغلق` | `soundsource.client.AsyncSoundSource.close` | دالة |
| `مكتبة_كلينت_اسينك_ساوند_ساورك_إنشاء_باتش` | `soundsource.client.AsyncSoundSource.create_batch` | دالة |
| `مكتبة_كلينت_اسينك_ساوند_ساورك_إنشاء_جوب` | `soundsource.client.AsyncSoundSource.create_job` | دالة |
| `مكتبة_كلينت_اسينك_ساوند_ساورك_احذف_جوب` | `soundsource.client.AsyncSoundSource.delete_job` | دالة |
| `مكتبة_كلينت_اسينك_ساوند_ساورك_انتظار_فور_كومبليتيون` | `soundsource.client.AsyncSoundSource.wait_for_completion` | دالة |
| `مكتبة_كلينت_اسينك_ساوند_ساورك_ترانسكريب_ورل` | `soundsource.client.AsyncSoundSource.transcribe_url` | دالة |
| `مكتبة_كلينت_اسينك_ساوند_ساورك_جلب_جوب` | `soundsource.client.AsyncSoundSource.get_job` | دالة |
| `مكتبة_كلينت_اسينك_ساوند_ساورك_قائمة_جوبس` | `soundsource.client.AsyncSoundSource.list_jobs` | دالة |
| `مكتبة_كلينت_اسينك_ساوند_ساورك_هيلث_تشيك` | `soundsource.client.AsyncSoundSource.health_check` | دالة |
| `مكتبة_كلينت_اسينك_ساوند_ساورك_وبلود_ملف` | `soundsource.client.AsyncSoundSource.upload_file` | دالة |
| `مكتبة_كلينت_ساوند_ساورك` | `soundsource.client.SoundSource` | دالة |
| `مكتبة_كلينت_ساوند_ساورك_أغلق` | `soundsource.client.SoundSource.close` | دالة |
| `مكتبة_كلينت_ساوند_ساورك_إنشاء_باتش` | `soundsource.client.SoundSource.create_batch` | دالة |
| `مكتبة_كلينت_ساوند_ساورك_إنشاء_جوب` | `soundsource.client.SoundSource.create_job` | دالة |
| `مكتبة_كلينت_ساوند_ساورك_احذف_جوب` | `soundsource.client.SoundSource.delete_job` | دالة |
| `مكتبة_كلينت_ساوند_ساورك_انتظار_فور_كومبليتيون` | `soundsource.client.SoundSource.wait_for_completion` | دالة |
| `مكتبة_كلينت_ساوند_ساورك_ترانسكريب_ورل` | `soundsource.client.SoundSource.transcribe_url` | دالة |
| `مكتبة_كلينت_ساوند_ساورك_جلب_جوب` | `soundsource.client.SoundSource.get_job` | دالة |
| `مكتبة_كلينت_ساوند_ساورك_قائمة_جوبس` | `soundsource.client.SoundSource.list_jobs` | دالة |
| `مكتبة_كلينت_ساوند_ساورك_هيلث_تشيك` | `soundsource.client.SoundSource.health_check` | دالة |
| `مكتبة_كلينت_ساوند_ساورك_وبلود_ملف` | `soundsource.client.SoundSource.upload_file` | دالة |
| `مكتبة_موديلس_إنشاء_جوب_ريكويست` | `soundsource.models.CreateJobRequest` | دالة |
| `مكتبة_موديلس_اوديو_جوب` | `soundsource.models.AudioJob` | دالة |
| `مكتبة_موديلس_اوديو_فورمات` | `soundsource.models.AudioFormat` | دالة |
| `مكتبة_موديلس_باتش_نتيجة` | `soundsource.models.BatchResult` | دالة |
| `مكتبة_موديلس_ترانسكريبتيون_سيجمينت` | `soundsource.models.TranscriptionSegment` | دالة |
| `مكتبة_موديلس_ترانسكريبتيون_نتيجة` | `soundsource.models.TranscriptionResult` | دالة |
| `مكتبة_موديلس_جوب_ستاتوس` | `soundsource.models.JobStatus` | دالة |
| `مكتبة_موديلس_جوب_قائمة` | `soundsource.models.JobList` | دالة |
| `مكتبة_وتيلس_أسّي_باكوف` | `soundsource.utils.exponential_backoff` | دالة |
| `مكتبة_ويبهوكس_ويبهوك_فيريفير` | `soundsource.webhooks.WebhookVerifier` | دالة |
| `مكتبة_ويبهوكس_ويبهوك_فيريفير_فيريفي` | `soundsource.webhooks.WebhookVerifier.verify` | دالة |
| `مكتبة_يكسيبتيونس_اوثينتيكاتيون_خطأ` | `soundsource.exceptions.AuthenticationError` | دالة |
| `مكتبة_يكسيبتيونس_ساوند_ساورك_خطأ` | `soundsource.exceptions.SoundSourceError` | دالة |
| `مكتبة_يكسيبتيونس_سيرفير_خطأ` | `soundsource.exceptions.ServerError` | دالة |
| `مكتبة_يكسيبتيونس_فاليداتيون_خطأ` | `soundsource.exceptions.ValidationError` | دالة |
| `مكتبة_يكسيبتيونس_معدل_حد_خطأ` | `soundsource.exceptions.RateLimitError` | دالة |
| `مكتبة_يكسيبتيونس_نوت_فاوند_خطأ` | `soundsource.exceptions.NotFoundError` | دالة |
| `مكتبة_إعداد_افتراضي_BASE_URL` | `soundsource.config.DEFAULT_BASE_URL` | ثابت |
| `مكتبة_إعداد_افتراضي_MAX_ريتريس` | `soundsource.config.DEFAULT_MAX_RETRIES` | ثابت |
| `مكتبة_إعداد_افتراضي_مهلة` | `soundsource.config.DEFAULT_TIMEOUT` | ثابت |
| `مكتبة_موديلس_اوديو_فورمات_FLAC` | `soundsource.models.AudioFormat.FLAC` | ثابت |
| `مكتبة_موديلس_اوديو_فورمات_M4A` | `soundsource.models.AudioFormat.M4A` | ثابت |
| `مكتبة_موديلس_اوديو_فورمات_MP3` | `soundsource.models.AudioFormat.MP3` | ثابت |
| `مكتبة_موديلس_اوديو_فورمات_OGG` | `soundsource.models.AudioFormat.OGG` | ثابت |
| `مكتبة_موديلس_اوديو_فورمات_WAV` | `soundsource.models.AudioFormat.WAV` | ثابت |
| `مكتبة_موديلس_جوب_ستاتوس_بروسيسينج` | `soundsource.models.JobStatus.PROCESSING` | ثابت |
| `مكتبة_موديلس_جوب_ستاتوس_بيندينج` | `soundsource.models.JobStatus.PENDING` | ثابت |
| `مكتبة_موديلس_جوب_ستاتوس_فيليد` | `soundsource.models.JobStatus.FAILED` | ثابت |
| `مكتبة_موديلس_جوب_ستاتوس_كومبليتيد` | `soundsource.models.JobStatus.COMPLETED` | ثابت |
