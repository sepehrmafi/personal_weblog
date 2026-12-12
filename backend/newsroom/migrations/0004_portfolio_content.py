from datetime import datetime, timezone

from django.db import migrations


PROFILE_FIELDS = {
    "role": ("توسعه‌دهندهٔ نرم‌افزار", "توسعه‌دهندهٔ بک‌اند"),
    "intro": (
        "اینجا دربارهٔ مهندسی نرم‌افزار، توسعهٔ وب و درس‌هایی که از ساختن می‌گیرم می‌نویسم.",
        "با Python، Django و FastAPI سرویس‌های وب و API می‌سازم. در این وبلاگ از طراحی بک‌اند، پایگاه داده و اجرای سرویس‌ها با Docker می‌نویسم.",
    ),
    "bio": (
        "این وب‌سایت محل انتشار یادداشت‌های فنی و معرفی پروژه‌های من است.",
        "توسعه‌دهندهٔ بک‌اند هستم و تمرکزم روی ساخت سرویس‌های وب و طراحی API با Python و Django است. "
        "در پروژه‌هایی در حوزهٔ رایانش ابری، سیستم مدیریت محتوا، بازارگاه و هوش مصنوعی مشارکت کرده‌ام.\n\n"
        "در کار تیمی به حل مسئله، خلاقیت و تحقیق‌وتوسعه علاقه دارم.",
    ),
    "location": ("", "قزوین، ایران"),
    "skills": (
        "",
        "\n".join((
            "Python", "Django", "FastAPI", "PostgreSQL", "Docker", "Flask", "gRPC", "REST API",
            "WebSocket", "HTML", "CSS", "JavaScript", "Selenium", "Beautiful Soup",
            "MongoDB", "Aerospike", "SQLite", "MySQL", "Ubuntu", "Git", "Redis",
        )),
    ),
    "languages": ("", "انگلیسی · سطح متوسط"),
    "github_url": ("", "https://github.com/sepehrmafi"),
    "linkedin_url": ("", "https://www.linkedin.com/in/sepehr-mafi-bordbar/"),
}

EXPERIENCE = [
    ("داتین (Dotin)", "از ۲۰۲۴"),
    ("HayTech", "۲۰۲۲ تا ۲۰۲۴"),
    ("فریلنس", "۲۰۲۱ تا ۲۰۲۲"),
]

PROJECTS = [
    ("Eryx", "مولد سرویس برای توسعه‌دهندگان بک‌اند و فرانت‌اند."),
    ("EryxHub", "پروژهٔ رایانش ابری که با Docker پروژه‌های نرم‌افزاری را به محصول قابل اجرا تبدیل می‌کند."),
    ("Farapy", "سیستم مدیریت محتوای مبتنی بر Django."),
    ("Pamisha", "بازارگاه آنلاین."),
    ("Marsam", "فروشگاه اینترنتی."),
    ("Khatam", "دستیار گفت‌وگومحور مبتنی بر هوش مصنوعی."),
    ("AIFA", "بازارگاه هوش مصنوعی."),
    ("پروژهٔ وام", "پروژه‌ای در حوزهٔ وام."),
]

EDUCATION = [
    ("کارشناسی علوم کامپیوتر", "دانشگاه آزاد اسلامی قزوین"),
    ("کاردانی مهندسی نرم‌افزار", "شهید بابایی، قزوین"),
    ("دیپلم فنی", "دبیرستان خاتم‌الانبیا، قزوین"),
]

ARTICLES = [
    {
        "slug": "choosing-rest-grpc-websocket",
        "title": "چه زمانی REST، gRPC یا WebSocket را انتخاب کنیم؟",
        "excerpt": "با نگاه به مصرف‌کنندهٔ API، الگوی تبادل پیام و هزینهٔ نگهداری، روش مناسب ارتباط را انتخاب کنیم.",
        "category": ("طراحی API", "api", "API DESIGN"),
        "cover": "architecture",
        "published_at": datetime(2026, 12, 12, 9, 30, tzinfo=timezone.utc),
        "body": """وقتی برای یک سرویس API طراحی می‌کنیم، سه سؤال مسیر انتخاب را روشن می‌کنند. چه کسی از API استفاده می‌کند؟ هر بار چند پیام ردوبدل می‌شود؟ اگر اتصال قطع شد، کاربر چه رفتاری را انتظار دارد؟

## REST برای عملیات روی منابع

برای فهرست و جزئیات سفارش‌ها، یک API مبتنی بر HTTP معمولاً نقطهٔ شروع ساده‌ای است. می‌توان منابع را با نشانی‌های ثابت مدل کرد و رفتارهایی مثل کش کردن، صفحه‌بندی و اعلام خطا را به‌شکل مستند به مصرف‌کننده نشان داد. نمونهٔ پاسخ و شکل خطا برای مصرف‌کننده به اندازهٔ خود مسیر مهم‌اند.

## gRPC برای قرارداد مشترک بین سرویس‌ها

وقتی چند سرویس داخلی با زبان‌های مختلف با هم کار می‌کنند، تعریف متدها و پیام‌ها در فایل `.proto` می‌تواند قرارداد روشنی ایجاد کند. برای هر فراخوانی سقف زمانی تعیین کنید و سازگاری نسخه‌های قدیم و جدید پیام را در نظر بگیرید. اگر سرویس قرار است مستقیماً از مرورگر استفاده شود، پشتیبانی کلاینت و لایهٔ واسط را هم بررسی کنید.

## WebSocket برای پیام‌های دوطرفه و پیوسته

برای گفت‌وگو یا به‌روزرسانی زنده، اتصال WebSocket امکان ارسال پیام از هر دو سمت را روی یک اتصال باز فراهم می‌کند. در طراحی آن رفتار قطع و وصل، اعتبار نشست و دریافت پیام‌های جامانده را مشخص کنید. اگر هر پیام شناسه داشته باشد، کلاینت می‌تواند آخرین وضعیت شناخته‌شدهٔ خود را پس از اتصال دوباره اعلام کند.

یک محصول می‌تواند برای خواندن سوابق از HTTP، برای ارتباط داخلی از gRPC و برای اعلان زنده از WebSocket استفاده کند. انتخاب را برای هر مسیر جداگانه بسنجید تا هزینهٔ بهره‌برداری متناسب با نیاز همان مسیر بماند.

[مفاهیم gRPC](https://grpc.io/docs/what-is-grpc/core-concepts/) · [راهنمای WebSocket در MDN](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API)""",
    },
    {
        "slug": "packaging-python-services-with-docker",
        "title": "از سرویس پایتون تا کانتینر Docker",
        "excerpt": "چطور وابستگی‌ها، تنظیمات اجرا، بررسی سلامت و خاموش‌شدن سرویس را در یک فرایند قابل‌تکرار مدیریت کنیم.",
        "category": ("دواپس", "devops", "DOCKER"),
        "cover": "terminal",
        "published_at": datetime(2026, 12, 12, 9, 0, tzinfo=timezone.utc),
        "body": """هدف از آماده‌کردن یک کانتینر این است که بتوانیم همان نسخهٔ سرویس را در محیط‌های مختلف با رفتار قابل پیش‌بینی اجرا کنیم. برای یک سرویس پایتون، این مسیر از وابستگی‌ها شروع می‌شود و تا رفتار سرویس در لحظهٔ توقف ادامه دارد.

## وابستگی‌ها و مراحل ساخت

نسخهٔ پایتون و وابستگی‌ها را مشخص کنید. فایل وابستگی‌ها را پیش از کد برنامه به مرحلهٔ نصب کپی کنید تا تغییر کد به‌تنهایی کش نصب را باطل نکند. فایل‌هایی مثل محیط مجازی محلی، خروجی تست و فایل تنظیمات توسعه را از زمینهٔ ساخت کنار بگذارید. اگر ساخت بعضی بسته‌ها به ابزار کامپایل نیاز دارد، ساخت چندمرحله‌ای به کوچک ماندن تصویر اجرا کمک می‌کند.

## تنظیمات اجرا و وضعیت داده‌ها

به‌جای ساخت تصویر متفاوت برای هر محیط، تنظیمات لازم را هنگام اجرا تزریق کنید. اطلاعات اتصال به پایگاه داده یا کلیدهای سرویس را در تصویر قرار ندهید. تصویر لایه‌های برنامه را نگه می‌دارد و دادهٔ پایدار در پایگاه داده یا حجم جداگانه باقی می‌ماند. اجرای سرویس با کاربر غیرریشه نیز انتخاب مناسبی برای محدود کردن دسترسی فرایند است.

## سلامت و پایان کار

یک مسیر بررسی سلامت سبک مشخص کنید و روشن کنید چه زمانی نمونه آمادهٔ دریافت درخواست است. اجرای برنامه با فرمانی که سیگنال توقف را به فرایند اصلی می‌رساند، فرصت می‌دهد درخواست‌های در حال اجرا در زمان تعیین‌شده پایان یابند. پیش از استقرار، ساخت تصویر، راه‌اندازی، پاسخ سلامت و توقف سرویس را با همان تصویر امتحان کنید.

[بهترین روش‌های ساخت تصویر در مستندات Docker](https://docs.docker.com/build/building/best-practices/)""",
    },
]


def populate_portfolio(apps, schema_editor):
    Profile = apps.get_model("newsroom", "Profile")
    ResumeEntry = apps.get_model("newsroom", "ResumeEntry")
    Category = apps.get_model("newsroom", "Category")
    Post = apps.get_model("newsroom", "Post")
    database = schema_editor.connection.alias

    profiles = Profile.objects.using(database)
    profile, _ = profiles.get_or_create(
        pk=1,
        defaults={"name": "سپهر مافی بردبار", **{key: value for key, (_, value) in PROFILE_FIELDS.items()}},
    )
    updates = {key: value for key, (old, value) in PROFILE_FIELDS.items() if getattr(profile, key) == old}
    if updates:
        profiles.filter(pk=profile.pk).update(**updates)

    entries = ResumeEntry.objects.using(database).filter(profile_id=profile.pk)
    entries.filter(
        kind="projects",
        title="وبلاگ و رزومهٔ شخصی",
        description="وب‌سایت شخصی با React و Django شامل وبلاگ، رزومهٔ آنلاین و پنل مدیریت محتوا.",
        position=0,
    ).update(position=90)
    for position, (organization, period) in enumerate(EXPERIENCE):
        lookup = {"kind": "experience", "title": "توسعه‌دهندهٔ بک‌اند", "organization": organization}
        if not entries.filter(**lookup).exists():
            entries.create(profile_id=profile.pk, **lookup, period=period, position=position)

    for position, (title, description) in enumerate(PROJECTS):
        if not entries.filter(kind="projects", title=title).exists():
            entries.create(
                profile_id=profile.pk, kind="projects", title=title, description=description, position=position,
            )

    for position, (title, organization) in enumerate(EDUCATION):
        if not entries.filter(kind="education", title=title, organization=organization).exists():
            entries.create(
                profile_id=profile.pk, kind="education", title=title, organization=organization, position=position,
            )

    for article in ARTICLES:
        name, category_slug, label = article["category"]
        category, _ = Category.objects.using(database).get_or_create(
            slug=category_slug, defaults={"name": name, "cover_label": label},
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
                "published_at": article["published_at"],
            },
        )


class Migration(migrations.Migration):
    dependencies = [("newsroom", "0003_profile_location_and_languages")]
    operations = [migrations.RunPython(populate_portfolio, migrations.RunPython.noop)]
