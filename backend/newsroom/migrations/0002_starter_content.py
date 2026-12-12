from datetime import datetime
from zoneinfo import ZoneInfo

from django.db import migrations


ARTICLES = [
    {
        "slug": "django-from-model-to-api",
        "title": "از مدل داده تا API با Django",
        "excerpt": "چطور یک مدل ساده را به یک API قابل‌فهم تبدیل کنیم و مرز بین داده‌های عمومی و پیش‌نویس را روشن نگه داریم.",
        "category": ("بک‌اند", "backend", "DJANGO"),
        "cover": "terminal",
        "day": 12,
        "body": """هر API عمومی به یک تصمیم ساده نیاز دارد: چه داده‌ای باید از سیستم بیرون بیاید؟ در یک وبلاگ، این سؤال قبل از انتخاب قالب پاسخ یا کتابخانهٔ سریال‌سازی مطرح می‌شود.

## از رفتار واقعی شروع کنیم

یک نوشته می‌تواند پیش‌نویس باشد، منتشر شده باشد یا برای آینده زمان‌بندی شده باشد. فهرست وبلاگ و صفحهٔ جزئیات باید دقیقاً یک تعریف از انتشار داشته باشند. اگر هر دو از یک QuerySet مشترک استفاده کنند، تغییر این تعریف فقط در یک نقطه انجام می‌شود.

```python
def published(self):
    return self.filter(
        status="published",
        published_at__lte=timezone.now(),
    )
```

## قرارداد پاسخ را کوچک نگه داریم

در فهرست نوشته‌ها معمولاً عنوان، خلاصه، دسته و تاریخ کافی است. متن کامل را هنگام باز شدن صفحهٔ نوشته برگردانید. ساختار API این‌طوری از نیاز صفحه پیروی می‌کند و حتی با تغییر مدل، فیلدهای عمومی را می‌توان ثابت نگه داشت.

## همان قرارداد را آزمایش کنیم

یک تست برای فهرست و یک تست برای آدرس مستقیمِ پیش‌نویس بنویسید. تست دوم جلوی خطایی را می‌گیرد که در نگاه اول از رابط کاربری دیده نمی‌شود.""",
    },
    {
        "slug": "better-react-component-boundaries",
        "title": "کامپوننت‌های قابل نگهداری در React",
        "excerpt": "چند نشانه برای اینکه بدانیم چه زمانی یک کامپوننت را جدا کنیم و state را کجا نگه داریم.",
        "category": ("فرانت‌اند", "frontend", "REACT"),
        "cover": "react",
        "day": 10,
        "body": """هنگامی که یک صفحه بزرگ می‌شود، جدا کردن کد به فایل‌های کوچک فقط بخشی از کار است. هر کامپوننت باید مسئولیت مشخصی داشته باشد تا بفهمیم تغییر بعدی به کجا تعلق دارد.

## مسئولیت به عنوان مرز کامپوننت

کارت نوشته می‌تواند نمایش عنوان، معرفی کوتاه و تاریخ را بر عهده بگیرد. دریافت داده و انتخاب دسته‌بندی در سطح صفحهٔ آرشیو باقی می‌ماند. با این مرزبندی، می‌توانیم همان کارت را هم در خانه و هم در آرشیو استفاده کنیم.

## state را نزدیک مصرف‌کننده نگه داریم

اگر یک مقدار فقط وضعیت باز بودن یک منو را تعیین می‌کند، خود منو می‌تواند مالک آن باشد. برای فیلتری که باید با بازگشت مرورگر و اشتراک‌گذاری پیوند حفظ شود، پارامتر URL انتخاب مناسبی است.

## حالت‌های صفحه را هم طراحی کنیم

در طراحی صفحه چهار وضعیت را در نظر بگیرید: در حال بارگذاری، دریافت موفق، فهرست خالی و خطا. هر کدام باید جمله یا نشانه‌ای داشته باشند که کاربر بداند چه اتفاقی افتاده است.""",
    },
    {
        "slug": "designing-small-software-systems",
        "title": "طراحی یک سیستم نرم‌افزاری کوچک",
        "excerpt": "از تعریف مسئله و مدل داده تا پیدا کردن مرزهای ساده برای رشد سیستم.",
        "category": ("معماری", "architecture", "SYSTEM DESIGN"),
        "cover": "architecture",
        "day": 7,
        "body": """اولین نمودار یک سیستم را می‌توان با نوشتن سه جمله آغاز کرد: چه کسی از آن استفاده می‌کند، چه کاری انجام می‌دهد و نتیجهٔ موفق را چطور می‌بینیم؟

## یک مسیر را کامل کنیم

در وبلاگ، مسیر از نوشتن و انتشار شروع می‌شود و به خواندن مطلب در صفحهٔ عمومی می‌رسد. وقتی هر دو طرف این مسیر را اجرا کنیم، محدودیت‌های واقعی مثل ویرایش عنوان، آدرس ثابت و دسته‌بندی روشن‌تر می‌شوند.

## نقش هر بخش را ثبت کنیم

رابط کاربری مسئول نمایش و تعامل است. سرور تصمیم می‌گیرد کدام نوشته عمومی است. پایگاه داده قواعدی مثل یکتایی نامک را تضمین می‌کند. ثبت این تقسیم کار، تغییرات بعدی را قابل پیش‌بینی‌تر می‌کند.

## نگهداری را از روز اول ببینیم

برای گرفتن نسخهٔ پشتیبان و بازیابی آن، یک مسیر مشخص بنویسید. یک تمرین بازیابی روی پایگاه دادهٔ آزمایشی کمک می‌کند مطمئن شویم نسخهٔ پشتیبان واقعاً به کار می‌آید.""",
    },
]


def seed_content(apps, schema_editor):
    Category = apps.get_model("newsroom", "Category")
    Post = apps.get_model("newsroom", "Post")
    Profile = apps.get_model("newsroom", "Profile")
    ResumeEntry = apps.get_model("newsroom", "ResumeEntry")
    database = schema_editor.connection.alias

    profile, _ = Profile.objects.using(database).get_or_create(
        pk=1,
        defaults={
            "name": "سپهر مافی بردبار",
            "role": "توسعه‌دهندهٔ نرم‌افزار",
            "intro": "اینجا دربارهٔ مهندسی نرم‌افزار، توسعهٔ وب و درس‌هایی که از ساختن می‌گیرم می‌نویسم.",
            "bio": "این وب‌سایت محل انتشار یادداشت‌های فنی و معرفی پروژه‌های من است.",
        },
    )
    ResumeEntry.objects.using(database).get_or_create(
        profile=profile,
        kind="projects",
        title="وبلاگ و رزومهٔ شخصی",
        defaults={
            "description": "وب‌سایت شخصی با React و Django شامل وبلاگ، رزومهٔ آنلاین و پنل مدیریت محتوا.",
        },
    )

    for article in ARTICLES:
        name, slug, cover_label = article["category"]
        category, _ = Category.objects.using(database).get_or_create(
            slug=slug, defaults={"name": name, "cover_label": cover_label},
        )
        Post.objects.using(database).get_or_create(
            slug=article["slug"],
            defaults={
                "title": article["title"],
                "excerpt": article["excerpt"],
                "body": article["body"],
                "category": category,
                "cover": article["cover"],
                "status": "published",
                "published_at": datetime(2026, 12, article["day"], 8, tzinfo=ZoneInfo("Asia/Tehran")),
            },
        )


class Migration(migrations.Migration):
    dependencies = [("newsroom", "0001_initial")]
    operations = [migrations.RunPython(seed_content, migrations.RunPython.noop)]
