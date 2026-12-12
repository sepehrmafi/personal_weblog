# وبلاگ و رزومهٔ سپهر مافی بردبار

سایت فارسی و راست‌چین با React، Django و SQLite. نوشته‌ها، دسته‌بندی‌ها و اطلاعات رزومه در پنل Django مدیریت می‌شوند.

## اجرا روی این سیستم

```sh
cd '/Users/sepehrmafibordbar/Work/sepehr-weblog'
.venv/bin/python backend/manage.py runserver 127.0.0.1:8017
```

- [صفحهٔ اصلی](http://127.0.0.1:8017/)
- [وبلاگ](http://127.0.0.1:8017/blog/)
- [رزومه](http://127.0.0.1:8017/resume/)
- [پنل مدیریت](http://127.0.0.1:8017/admin/)

حساب محلی `sepehr` در پایگاه دادهٔ این پوشه ساخته شده است. رمز تصادفی آن در فایل محلی `.local-admin.txt` قرار دارد.

## نصب در محیط تازه

با Python 3.11 و Node.js 24 آزمایش شده است. دستورها را از ریشهٔ پروژه اجرا کنید.

```sh
python3.11 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
npm --prefix frontend ci
npm --prefix frontend run build
.venv/bin/python backend/manage.py migrate
.venv/bin/python backend/manage.py collectstatic --noinput
.venv/bin/python backend/manage.py createsuperuser
.venv/bin/python backend/manage.py runserver 127.0.0.1:8017
```

برای توسعهٔ React، Django را در پورت 8017 و در ترمینال دیگری `npm --prefix frontend run dev` را اجرا کنید. Vite در [پورت 5181](http://127.0.0.1:5181/) باز می‌شود و درخواست‌های API را به Django می‌فرستد.

## مدیریت محتوا

- در «نوشته‌ها» مطلب را با Markdown بنویسید و به‌صورت پیش‌نویس ذخیره کنید. وضعیت «انتشار» با تاریخ خالی، مطلب را همان لحظه عمومی می‌کند. با تاریخ آینده، مطلب از همان زمان به بعد در سایت دیده می‌شود.
- در «دسته‌بندی‌ها» نام، نامک و برچسب روی جلد را ویرایش کنید. نامک در نشانی صفحه استفاده می‌شود. هر نوشته یکی از سه طرح جلد را دارد.
- در «پروفایل و رزومه» عنوان، معرفی، موقعیت، مهارت‌ها، زبان‌ها، سوابق، تحصیلات، پروژه‌ها و راه‌های ارتباطی را وارد کنید. بخش‌های دارای داده در رزومه نمایش داده می‌شوند. دکمهٔ چاپ امکان ذخیرهٔ PDF را از مرورگر فراهم می‌کند.
- محتوای اولیهٔ رزومه، پروژه‌های منتخب و یادداشت‌های فنی در پنل قابل ویرایش هستند. صفحهٔ اصلی پنج مهارت و سه پروژهٔ اول رزومه را نمایش می‌دهد.

## ساخت و بررسی

```sh
npm --prefix frontend run build
.venv/bin/python backend/manage.py check
.venv/bin/python backend/manage.py test backend/newsroom
```

نسخهٔ ساخته‌شدهٔ React از همان نشانی Django سرو می‌شود. محتوای پنل در `backend/db.sqlite3` ذخیره می‌شود. برای انتقال یا پشتیبان‌گیری محتوا از فایل SQLite نسخهٔ پشتیبان بگیرید.

برای استقرار عمومی، پس از build، migration و collectstatic، برنامه را با سرور WSGI پشت HTTPS اجرا کنید. `DJANGO_DEBUG=0`، یک `DJANGO_SECRET_KEY` اختصاصی و `DJANGO_ALLOWED_HOSTS` دامنه را در محیط تنظیم کنید. `DJANGO_DB_PATH` برای تعیین مسیر دائمی پایگاه داده اختیاری است.

## انتشار در GitHub Pages

نسخهٔ عمومی از ریشهٔ شاخهٔ `gh-pages` منتشر می‌شود. با یک بار انتخاب این شاخه در تنظیمات GitHub Pages، هر پوش بعدی آن به‌روزرسانی سایت را فعال می‌کند.

نوشته‌ها و رزومه را از پنل محلی Django ویرایش کنید. سپس از ریشهٔ پروژه دستور زیر را اجرا کنید.

```sh
./scripts/publish-pages.sh
```

دستور فقط محتوای عمومی و نوشته‌های منتشرشده را از SQLite به سایت استاتیک می‌برد. پیش‌نویس‌ها و نوشته‌هایی که زمان انتشارشان نرسیده در خروجی عمومی قرار نمی‌گیرند. برای انتشار ایمیلِ فیلد عمومی رزومه، دستور را با `--include-email` اجرا کنید.
