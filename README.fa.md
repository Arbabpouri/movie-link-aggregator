🌐 [English](README.md) · **فارسی**

# movie-link-aggregator

[![Python](https://img.shields.io/badge/Python-3.13%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.141%2B-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![uv](https://img.shields.io/badge/uv-package%20manager-DE5FE9?logo=uv&logoColor=white)](https://docs.astral.sh/uv/)
[![Docker](https://img.shields.io/badge/Docker-ready-2496ED?logo=docker&logoColor=white)](Dockerfile)

یک وب‌اپلیکیشن FastAPI (با عنوان `WhatsMyMovie` در رابط کاربری) برای جستجوی فیلم و سریال و جمع‌آوری لینک‌های مستقیم دانلود بر اساس فصل، قسمت و کیفیت ویدیو در یک رابط وب فارسی و راست‌به‌چپ (RTL).

## ویژگی‌ها

- **اسکرپینگ ناهمگام (Async)**: جستجو در سایت `upko.ir` با استفاده از `httpx.AsyncClient` (تایم‌اوت ۱۵ ثانیه) و استخراج لینک‌ها با `BeautifulSoup`.
- **تطبیق فازی عنوان (Fuzzy Matching)**: استفاده از `rapidfuzz` (`token_sort_ratio` با حداقل امتیاز `50`) برای پیدا کردن نزدیک‌ترین عنوان در نتایج جستجو.
- **دسته‌بندی فصل، قسمت و کیفیت**: مرتب‌سازی لینک‌های دانلود بر اساس فصل، قسمت و کیفیت‌های `480p`، `720p`، `1080p`، `1440p`، `2160p` و `4320p` همراه با حذف لینک‌های «پخش آنلاین».
- **رابط کاربری فارسی راست‌به‌چپ (RTL)**: رندر صفحه نتایج با Jinja2 و فونت `Vazirmatn` (`movie_finded.html`) به همراه صفحه اختصاصی `404.html`.
- **پشتیبانی از Docker و استقرار خودکار**: دارای `Dockerfile` چندمرحله‌ای مبتنی بر `uv` و ورک‌فلو GitHub Actions برای دیپلوی از طریق SSH (`.github/workflows/main.yml`).

## فناوری‌ها

- **بک‌اند**: Python 3.13+، FastAPI، Uvicorn
- **قالب‌سازی**: Jinja2
- **درخواست HTTP و پارس HTML**: `httpx`، `beautifulsoup4` (`bs4`)
- **تطبیق فازی**: `rapidfuzz`
- **مدیریت پکیج و دیپلوی**: `uv`، Docker، GitHub Actions

## ساختار پروژه

```text
movie-link-aggregator/
├── .github/
│   └── workflows/
│       └── main.yml               # ورک‌فلو دیپلوی SSH در GitHub Actions
├── app/
│   ├── main.py                    # نقطه شروع برنامه (Uvicorn)
│   ├── routers/
│   │   └── movie.py               # هندلر مسیر GET /movie/{name}
│   ├── scrapers/
│   │   └── upko.py                # اسکرپر UpkoScraper برای upko.ir
│   ├── settings/
│   │   └── configs.py             # نمونه FastAPI و ثبت روتر
│   ├── templates/
│   │   ├── 404.html               # صفحه خطای ۴۰۴ فارسی
│   │   └── movie_finded.html      # صفحه نمایش فصل‌ها، قسمت‌ها و لینک‌های کیفیت
│   └── utils/
│       ├── dependencies.py        # پیکربندی Jinja2Templates
│       └── functions.py           # تابع کمکی best_fuzzy_match()
├── .python-version
├── Dockerfile
├── pyproject.toml
├── uv.lock
├── README.md
└── README.fa.md
```

## شروع به کار و نصب

### پیش‌نیازها

- Python نسخه `3.13+`
- [uv](https://docs.astral.sh/uv/) (یا Docker)

### نصب محلی

۱. کلون کردن مخزن:

```bash
git clone https://github.com/Arbabpouri/movie-link-aggregator.git
cd movie-link-aggregator
```

۲. نصب وابستگی‌ها با `uv`:

```bash
uv sync --locked
```

### اجرا با Docker

```bash
docker build -t movie-link-aggregator .
docker run -d --name movie-link-aggregator -p 8080:8080 movie-link-aggregator
```

> **نکته:** در `app/main.py` سرور Uvicorn به‌صورت پیش‌فرض روی `127.0.0.1:8080` تنظیم شده است.

## پیکربندی

این پروژه نیازی به فایل `.env` یا متغیر محیطی زمان اجرا ندارد. تنظیمات برنامه در کد و سکرت‌های CI قرار دارند:

| تنظیم / سکرت | محل تعریف | مقدار پیش‌فرض / کاربرد |
| --- | --- | --- |
| `host`, `port`, `reload` | `app/main.py` | `127.0.0.1`، `8080`، `True` |
| `docs_url`, `redoc_url`, `openapi_url` | `app/settings/configs.py` | `None` (غیرفعال‌سازی مستندات OpenAPI/Swagger) |
| `__time_out`, `__search_url` | `app/scrapers/upko.py` | `15.0` ثانیه و `https://upko.ir/?s=...` |
| آستانه تطبیق فازی | `app/utils/functions.py` | حداقل امتیاز `50` در `token_sort_ratio` |
| `HOST`, `PORT`, `USER`, `SSH_KEY` | `.github/workflows/main.yml` | سکرت‌های GitHub Actions برای دیپلوی SSH روی شاخه `main` |

## نحوه استفاده

با توجه به importهای نسبی در `app/main.py` و مسیر `templates/`، برنامه را از داخل پوشه `app/` اجرا کنید:

```bash
cd app
uv run main.py
```

پس از اجرا، برنامه روی نشانی `http://127.0.0.1:8080` در دسترس خواهد بود.

### اندپوینت‌ها

| متد | مسیر | توضیح |
| --- | --- | --- |
| `GET` | `/movie/{name}` | جستجوی عنوان `{name}` در `upko.ir` با تطبیق فازی و نمایش صفحه `movie_finded.html` (`200 OK`) شامل لینک‌های دسته‌بندی‌شده بر اساس فصل، قسمت و کیفیت، یا صفحه `404.html` (`404 Not Found`) در صورت نبود نتیجه. |

نمونه درخواست در مرورگر:

```text
http://127.0.0.1:8080/movie/breaking%20bad
```
