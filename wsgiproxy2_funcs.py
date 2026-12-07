"""مولّد تلقائياً — مكتبة wsgiproxy2 لـ APL.

مكتبة wsgiproxy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية wsgiproxy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WSGIPROXY2_FUNCS = {
    "وسجيبروكسي_بروكسيس_بروكسي": "wsgiproxy.proxies.Proxy",
    "وسجيبروكسي_بروكسيس_بروكسي_بروسيس_ريكويست": "wsgiproxy.proxies.Proxy.process_request",
    "وسجيبروكسي_بروكسيس_بروكسي_يكستراكت_وري": "wsgiproxy.proxies.Proxy.extract_uri",
    "وسجيبروكسي_بروكسيس_ترانسبارينت_بروكسي": "wsgiproxy.proxies.TransparentProxy",
    "وسجيبروكسي_بروكسيس_ترانسبارينت_بروكسي_يكستراكت_وري": "wsgiproxy.proxies.TransparentProxy.extract_uri",
    "وسجيبروكسي_بروكسيس_ريوريت_لوكاتيون": "wsgiproxy.proxies.rewrite_location",
    "وسجيبروكسي_بروكسيس_هتب_كلينت": "wsgiproxy.proxies.HttpClient",
    "وسجيبروكسي_بروكسيس_هوست_بروكسي": "wsgiproxy.proxies.HostProxy",
    "وسجيبروكسي_بروكسيس_هوست_بروكسي_يكستراكت_وري": "wsgiproxy.proxies.HostProxy.extract_uri",
    "وسجيبروكسي_ريكويستس_كلينت_هتب_كلينت": "wsgiproxy.requests_client.HttpClient",
    "وسجيبروكسي_ورليب_3_كلينت_هتب_كلينت": "wsgiproxy.urllib3_client.HttpClient",
}

WSGIPROXY2_CONSTS = {
    "وسجيبروكسي_بروكسيس_LOW_CHAR_SAFE": "wsgiproxy.proxies.LOW_CHAR_SAFE",
    "وسجيبروكسي_بروكسيس_PY3": "wsgiproxy.proxies.PY3",
    "وسجيبروكسي_بروكسيس_WEBOB_ERROR": "wsgiproxy.proxies.WEBOB_ERROR",
}

IMPORT_MODULES = ['wsgiproxy', 'wsgiproxy.proxies', 'wsgiproxy.requests_client', 'wsgiproxy.urllib3_client']
IMPORT_CHECK = r"(?<![\w.])(?:wsgiproxy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WSGIPROXY2_HELP = [
    "# wsgiproxy2 - مكتبة wsgiproxy للغة APL",
]

_WSGIPROXY2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _wsgiproxy2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WSGIPROXY2_CONSTS:
        return WSGIPROXY2_CONSTS[word]
    if word in WSGIPROXY2_FUNCS:
        return WSGIPROXY2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WSGIPROXY2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WSGIPROXY2_TOKEN.sub(_wsgiproxy2_replace, text)
