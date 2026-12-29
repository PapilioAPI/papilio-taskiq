<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="1120" alt="Papilio Taskiq">
  </picture>
  <h1>Papilio Taskiq</h1>
</div>

[English](README.md) · [راهنما](docs/README.md) · [معماری](ARCHITECTURE.md) · [مشارکت](CONTRIBUTING.md) · [امنیت](SECURITY.md) · [MIT](LICENSE)

ارسال کار، اجرای ورکر، زمان‌بندی و خواندن نتیجه با بروکرهای Taskiq.

برنامهٔ زمانی، صف و محل نتیجه را تعیین کنید. زمان‌بند کارهای موعدرسیده را ارسال می‌کند و پردازشگر آن‌ها را اجرا می‌کند.

## نصب از کد محلی

پایتون >=3.11 · دستور را از ریشهٔ مخزن در یک محیط مجازی اجرا کنید.

```sh
python -m pip install "papilio-cli @ git+https://github.com/PapilioAPI/papilio-cli.git@main" .
```

وابستگی‌های خانواده از شاخهٔ اصلی دریافت می‌شوند. برای نصب تکرارپذیر، شناسهٔ کامیت را جایگزین `main` کنید.

## نمونه

```python
from papilio_taskiq import Cron

daily = Cron("0 1 * * *")
assert daily.expression == "0 1 * * *"
```

## امکانات اختیاری

`zmq`, `rabbit`, `dishka`, `rabbit-dishka`, `redis`, `nats`, `kafka`, `sqs`, `aio-sqs`, `postgresql`, `postgres-schedule`, `ydb`, `service-bus`, `all`

نمونهٔ نصب

```sh
python -m pip install "papilio-cli @ git+https://github.com/PapilioAPI/papilio-cli.git@main" ".[zmq]"
```

## بسته‌های مرتبط

[`papilio-celery`](https://github.com/PapilioAPI/papilio-celery) · [`papilio-faststream`](https://github.com/PapilioAPI/papilio-faststream) · [`papilio-redis`](https://github.com/PapilioAPI/papilio-redis) · [همهٔ بسته‌های Papilio](https://github.com/PapilioAPI/papilio/blob/main/README.fa.md#ابزارهای-اکوسیستم)

[راهنمای استفاده و تنظیمات](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-taskiq/issues)
