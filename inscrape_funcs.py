"""مولّد تلقائياً — مكتبة inscrape لـ APL.

مكتبة inscrape للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية inscrape، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

INSCRAPE_FUNCS = {
    "ينسكراب_كلينت_اسينك_ينسكراب": "inscrape.client.AsyncInscrape",
    "ينسكراب_كلينت_اسينك_ينسكراب_أغلق": "inscrape.client.AsyncInscrape.close",
    "ينسكراب_كلينت_اسينك_ينسكراب_تويتير": "inscrape.client.AsyncInscrape.twitter",
    "ينسكراب_كلينت_اسينك_ينسكراب_سكراب": "inscrape.client.AsyncInscrape.scrape",
    "ينسكراب_كلينت_اسينك_ينسكراب_سكرينشوت": "inscrape.client.AsyncInscrape.screenshot",
    "ينسكراب_كلينت_اسينك_ينسكراب_ماركدون": "inscrape.client.AsyncInscrape.markdown",
    "ينسكراب_كلينت_اسينك_ينسكراب_يستيمات": "inscrape.client.AsyncInscrape.estimate",
    "ينسكراب_كلينت_اسينك_ينسكراب_ينستاجرام": "inscrape.client.AsyncInscrape.instagram",
    "ينسكراب_كلينت_ينسكراب": "inscrape.client.Inscrape",
    "ينسكراب_كلينت_ينسكراب_أغلق": "inscrape.client.Inscrape.close",
    "ينسكراب_كلينت_ينسكراب_تويتير": "inscrape.client.Inscrape.twitter",
    "ينسكراب_كلينت_ينسكراب_سكراب": "inscrape.client.Inscrape.scrape",
    "ينسكراب_كلينت_ينسكراب_سكرينشوت": "inscrape.client.Inscrape.screenshot",
    "ينسكراب_كلينت_ينسكراب_ماركدون": "inscrape.client.Inscrape.markdown",
    "ينسكراب_كلينت_ينسكراب_يستيمات": "inscrape.client.Inscrape.estimate",
    "ينسكراب_كلينت_ينسكراب_ينستاجرام": "inscrape.client.Inscrape.instagram",
    "ينسكراب_موديلس_اوث_خطأ": "inscrape.models.AuthError",
    "ينسكراب_موديلس_سكراب_فيليد_خطأ": "inscrape.models.ScrapeFailedError",
    "ينسكراب_موديلس_سكراب_نتيجة": "inscrape.models.ScrapeResult",
    "ينسكراب_موديلس_سكراب_نتيجة_جسون": "inscrape.models.ScrapeResult.json",
    "ينسكراب_موديلس_كوتا_يكسهاوستيد_خطأ": "inscrape.models.QuotaExhaustedError",
    "ينسكراب_موديلس_كونيكتيون_خطأ": "inscrape.models.ConnectionError",
    "ينسكراب_موديلس_معدل_حد_خطأ": "inscrape.models.RateLimitError",
    "ينسكراب_موديلس_ينسكراب_خطأ": "inscrape.models.InscrapeError",
}

INSCRAPE_CONSTS = {
    "ينسكراب_كلينت_RETRY_باكوف_عامل": "inscrape.client.RETRY_BACKOFF_FACTOR",
    "ينسكراب_كلينت_SDK_USER_AGENT": "inscrape.client.SDK_USER_AGENT",
    "ينسكراب_كلينت_افتراضي_BASE_URL": "inscrape.client.DEFAULT_BASE_URL",
    "ينسكراب_كلينت_افتراضي_MAX_ريتريس": "inscrape.client.DEFAULT_MAX_RETRIES",
    "ينسكراب_كلينت_افتراضي_مهلة": "inscrape.client.DEFAULT_TIMEOUT",
    "ينسكراب_كونستانتس_API_فيرسيون": "inscrape.constants.API_VERSION",
    "ينسكراب_كونستانتس_RETRY_باكوف_عامل": "inscrape.constants.RETRY_BACKOFF_FACTOR",
    "ينسكراب_كونستانتس_SDK_USER_AGENT": "inscrape.constants.SDK_USER_AGENT",
    "ينسكراب_كونستانتس_SDK_فيرسيون": "inscrape.constants.SDK_VERSION",
    "ينسكراب_كونستانتس_افتراضي_BASE_URL": "inscrape.constants.DEFAULT_BASE_URL",
    "ينسكراب_كونستانتس_افتراضي_MAX_ريتريس": "inscrape.constants.DEFAULT_MAX_RETRIES",
    "ينسكراب_كونستانتس_افتراضي_مهلة": "inscrape.constants.DEFAULT_TIMEOUT",
}

IMPORT_MODULES = ['inscrape', 'inscrape.client', 'inscrape.constants', 'inscrape.models']
IMPORT_CHECK = r"(?<![\w.])(?:inscrape)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

INSCRAPE_HELP = [
    "# inscrape - مكتبة inscrape للغة APL",
]

_INSCRAPE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _inscrape_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in INSCRAPE_CONSTS:
        return INSCRAPE_CONSTS[word]
    if word in INSCRAPE_FUNCS:
        return INSCRAPE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def INSCRAPE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _INSCRAPE_TOKEN.sub(_inscrape_replace, text)
