<div align="center" dir="rtl">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio Taskiq">
  </picture>
  <h1>Papilio Taskiq</h1>
  <p dir="ltr">
    <a href="https://github.com/PapilioAPI/papilio-taskiq/blob/main/CHANGELOG.md"><img alt="Repository version 0.0.1" src="https://img.shields.io/badge/version-0.0.1-2458B8"></a>
    <a href="https://pypi.org/project/papilio-taskiq/"><img alt="PyPI" src="https://img.shields.io/pypi/v/papilio-taskiq?color=2458B8"></a>
    <a href="https://t.me/papilio_framework"><img alt="Papilio Telegram channel" src="https://img.shields.io/badge/Telegram-Papilio-26A5E4?logo=telegram&amp;logoColor=white"></a>
    <a href="https://pypi.org/project/papilio-taskiq/"><img alt="Python 3.11+" src="https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&amp;logoColor=white"></a>
    <a href="https://github.com/PapilioAPI/papilio-taskiq/blob/main/LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-7C3AED"></a>
  </p>
  <p>
    <a href="https://github.com/PapilioAPI/papilio-taskiq/tree/main/docs">مستندات</a> ·
    <a href="https://github.com/PapilioAPI/papilio-taskiq/releases">انتشارها</a> ·
    <a href="https://github.com/PapilioAPI/papilio-taskiq/blob/main/CHANGELOG.md">تغییرات</a> ·
    <a href="https://github.com/PapilioAPI/papilio-taskiq/blob/main/CONTRIBUTING.md">مشارکت</a> ·
    <a href="https://github.com/PapilioAPI/papilio-taskiq/issues">گزارش مشکل</a> ·
    <a href="https://github.com/PapilioAPI/papilio-taskiq/blob/main/README.md">English</a>
  </p>
</div>

<div dir="rtl">

ارسال کار، اجرای ورکر، زمان‌بندی و خواندن نتیجه با بروکرهای Taskiq.

برنامهٔ زمانی، صف و محل نتیجه را تعیین کنید. زمان‌بند کارهای موعدرسیده را ارسال می‌کند و پردازشگر آن‌ها را اجرا می‌کند.

## نصب

<div dir="ltr">

```sh
python -m pip install papilio-taskiq
```

</div>

## نمونهٔ استفاده

تسک را در همین فرایند اجرا کنید و نتیجهٔ محاسبه را از صف دریافت کنید. مثال بدون کارگزار خارجی ۳۷۵ را چاپ می‌کند.

<div dir="ltr">

```python
import asyncio

from papilio_taskiq.brokers.memory import InMemoryApp, InMemoryRouter

billing = InMemoryRouter()


@billing.task
async def total_cents(unit_cents: int, quantity: int) -> int:
    return unit_cents * quantity


app = InMemoryApp()
app.include_router(billing)


async def main() -> None:
    async with app.run() as runner:
        task = runner.task(total_cents)
        job = await task.kiq(unit_cents=125, quantity=3)
        result = await job.wait_result(timeout=5)
        print(result.raise_for_error().return_value)


if __name__ == "__main__":
    asyncio.run(main())
```

</div>

## امکانات اختیاری

`zmq`, `rabbit`, `dishka`, `rabbit-dishka`, `redis`, `nats`, `kafka`, `sqs`, `aio-sqs`, `postgresql`, `postgres-schedule`, `ydb`, `service-bus`, `all`

<div dir="ltr">

```sh
python -m pip install "papilio-taskiq[zmq]"
```

</div>

## راهنماهای کاربردی

- [Broker compatibility](https://github.com/PapilioAPI/papilio-taskiq/blob/main/docs/compatibility.md)
- [Taskiq brokers](https://github.com/PapilioAPI/papilio-taskiq/blob/main/docs/taskiq/brokers.md)
- [Taskiq CLI](https://github.com/PapilioAPI/papilio-taskiq/blob/main/docs/taskiq/cli.md)
- [Dishka in Taskiq workers](https://github.com/PapilioAPI/papilio-taskiq/blob/main/docs/taskiq/dishka.md)
- [Kafka broker](https://github.com/PapilioAPI/papilio-taskiq/blob/main/docs/taskiq/kafka.md)

## بسته‌های مرتبط

[`papilio-celery`](https://github.com/PapilioAPI/papilio-celery) · [`papilio-faststream`](https://github.com/PapilioAPI/papilio-faststream) · [`papilio-redis`](https://github.com/PapilioAPI/papilio-redis) · [همهٔ بسته‌های Papilio](https://github.com/PapilioAPI/papilio/blob/main/README.fa.md#ابزارهای-اکوسیستم)

## مجوز

کد این پروژه با [مجوز MIT](https://github.com/PapilioAPI/papilio-taskiq/blob/main/LICENSE) منتشر می‌شود.

---

[معماری](https://github.com/PapilioAPI/papilio-taskiq/blob/main/ARCHITECTURE.md) · [مشارکت](https://github.com/PapilioAPI/papilio-taskiq/blob/main/CONTRIBUTING.md) · [امنیت](https://github.com/PapilioAPI/papilio-taskiq/blob/main/SECURITY.md)

</div>
