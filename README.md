Last updated: 2026-12-07

# مكتبة wsgiproxy2 للغة APL

مكتبة wsgiproxy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `wsgiproxy`.

## التثبيت

```
عمار مكتبة تحميل wsgiproxy2
```

أو من داخل مشروعك:

```apl
استورد wsgiproxy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `wsgiproxy`، فلازم تكون متسطبة:

```
pip install WSGIProxy2
```

## الكلمات اللي بتضيفها

**14 عنصراً عربياً** (الدوال: 11، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وسجيبروكسي_بروكسيس_بروكسي` | `wsgiproxy.proxies.Proxy` | دالة |
| `وسجيبروكسي_بروكسيس_بروكسي_بروسيس_ريكويست` | `wsgiproxy.proxies.Proxy.process_request` | دالة |
| `وسجيبروكسي_بروكسيس_بروكسي_يكستراكت_وري` | `wsgiproxy.proxies.Proxy.extract_uri` | دالة |
| `وسجيبروكسي_بروكسيس_ترانسبارينت_بروكسي` | `wsgiproxy.proxies.TransparentProxy` | دالة |
| `وسجيبروكسي_بروكسيس_ترانسبارينت_بروكسي_يكستراكت_وري` | `wsgiproxy.proxies.TransparentProxy.extract_uri` | دالة |
| `وسجيبروكسي_بروكسيس_ريوريت_لوكاتيون` | `wsgiproxy.proxies.rewrite_location` | دالة |
| `وسجيبروكسي_بروكسيس_هتب_كلينت` | `wsgiproxy.proxies.HttpClient` | دالة |
| `وسجيبروكسي_بروكسيس_هوست_بروكسي` | `wsgiproxy.proxies.HostProxy` | دالة |
| `وسجيبروكسي_بروكسيس_هوست_بروكسي_يكستراكت_وري` | `wsgiproxy.proxies.HostProxy.extract_uri` | دالة |
| `وسجيبروكسي_ريكويستس_كلينت_هتب_كلينت` | `wsgiproxy.requests_client.HttpClient` | دالة |
| `وسجيبروكسي_ورليب_3_كلينت_هتب_كلينت` | `wsgiproxy.urllib3_client.HttpClient` | دالة |
| `وسجيبروكسي_بروكسيس_LOW_CHAR_SAFE` | `wsgiproxy.proxies.LOW_CHAR_SAFE` | ثابت |
| `وسجيبروكسي_بروكسيس_PY3` | `wsgiproxy.proxies.PY3` | ثابت |
| `وسجيبروكسي_بروكسيس_WEBOB_ERROR` | `wsgiproxy.proxies.WEBOB_ERROR` | ثابت |
