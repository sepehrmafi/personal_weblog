from django.core.validators import URLValidator
from django.db import models
from django.utils import timezone

web_url = URLValidator(schemes=["https", "http"])


class Category(models.Model):
    name = models.CharField("نام", max_length=60)
    slug = models.SlugField("نامک", max_length=60, unique=True, allow_unicode=True)
    cover_label = models.CharField("عنوان روی جلد", max_length=36, blank=True)
    name_en = models.CharField("نام انگلیسی", max_length=60, blank=True)

    class Meta:
        ordering = ("name",)
        verbose_name = "دسته‌بندی"
        verbose_name_plural = "دسته‌بندی‌ها"

    def __str__(self):
        return self.name


class PostQuerySet(models.QuerySet):
    def published(self):
        return self.filter(status=Post.Status.PUBLISHED, published_at__lte=timezone.now())

    def published_in(self, language):
        posts = self.published()
        if language == "en":
            posts = posts.filter(~models.Q(title_en=""), ~models.Q(excerpt_en=""), ~models.Q(body_en=""))
        return posts


class Post(models.Model):
    class Status(models.TextChoices):
        DRAFT = "draft", "پیش‌نویس"
        PUBLISHED = "published", "انتشار"

    class Cover(models.TextChoices):
        TERMINAL = "terminal", "ترمینال"
        REACT = "react", "اتم"
        ARCHITECTURE = "architecture", "لایه‌ها"

    title = models.CharField("عنوان", max_length=180)
    slug = models.SlugField("نامک", max_length=160, unique=True, allow_unicode=True)
    excerpt = models.CharField("خلاصه", max_length=300)
    body = models.TextField("متن نوشته", help_text="قالب Markdown پشتیبانی می‌شود.")
    title_en = models.CharField("عنوان انگلیسی", max_length=180, blank=True)
    excerpt_en = models.CharField("خلاصهٔ انگلیسی", max_length=300, blank=True)
    body_en = models.TextField("متن انگلیسی", blank=True, help_text="وقتی هر سه فیلد انگلیسی کامل باشند، ترجمه با نوشته منتشر می‌شود.")
    category = models.ForeignKey(
        Category, on_delete=models.PROTECT, related_name="posts", verbose_name="دسته‌بندی",
    )
    cover = models.CharField("طرح جلد", max_length=12, choices=Cover, default=Cover.TERMINAL)
    status = models.CharField("وضعیت", max_length=9, choices=Status, default=Status.DRAFT)
    published_at = models.DateTimeField(
        "زمان انتشار", null=True, blank=True,
        help_text="اگر خالی باشد، در اولین انتشار زمان فعلی ثبت می‌شود. زمان آینده انتشار را زمان‌بندی می‌کند.",
    )
    updated_at = models.DateTimeField("آخرین ویرایش", auto_now=True)

    objects = PostQuerySet.as_manager()

    class Meta:
        ordering = ("-published_at", "-id")
        indexes = [models.Index(fields=["status", "-published_at"])]
        verbose_name = "نوشته"
        verbose_name_plural = "نوشته‌ها"

    def save(self, *args, **kwargs):
        if self.status == self.Status.PUBLISHED and self.published_at is None:
            self.published_at = timezone.now()
            if kwargs.get("update_fields"):
                kwargs["update_fields"] = {*kwargs["update_fields"], "published_at"}
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class Profile(models.Model):
    id = models.PositiveSmallIntegerField(primary_key=True, default=1, editable=False)
    name = models.CharField("نام و نام خانوادگی", max_length=90)
    role = models.CharField("عنوان شغلی", max_length=120)
    intro = models.CharField("متن صفحهٔ اصلی", max_length=280)
    bio = models.TextField("متن رزومه", blank=True)
    location = models.CharField("موقعیت", max_length=120, blank=True)
    skills = models.TextField("مهارت‌ها", blank=True, help_text="هر مهارت را در یک سطر بنویسید.")
    languages = models.TextField("زبان‌ها", blank=True, help_text="هر زبان و سطح آن را در یک سطر بنویسید.")
    email = models.EmailField("ایمیل عمومی", blank=True)
    github_url = models.URLField("نشانی گیت‌هاب", blank=True, validators=[web_url])
    linkedin_url = models.URLField("نشانی لینکدین", blank=True, validators=[web_url])
    name_en = models.CharField("نام انگلیسی", max_length=90, blank=True)
    role_en = models.CharField("عنوان شغلی انگلیسی", max_length=120, blank=True)
    intro_en = models.CharField("معرفی انگلیسی", max_length=280, blank=True)
    bio_en = models.TextField("متن انگلیسی رزومه", blank=True)
    location_en = models.CharField("موقعیت به انگلیسی", max_length=120, blank=True)
    languages_en = models.TextField("زبان‌ها به انگلیسی", blank=True)

    class Meta:
        constraints = [models.CheckConstraint(condition=models.Q(id=1), name="single_profile")]
        verbose_name = "پروفایل و رزومه"
        verbose_name_plural = "پروفایل و رزومه"

    def __str__(self):
        return self.name


class ResumeEntry(models.Model):
    class Kind(models.TextChoices):
        EXPERIENCE = "experience", "سابقهٔ کاری"
        PROJECT = "projects", "پروژه"
        EDUCATION = "education", "تحصیلات"

    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name="entries")
    kind = models.CharField("بخش رزومه", max_length=10, choices=Kind)
    title = models.CharField("عنوان", max_length=160)
    organization = models.CharField("نام سازمان", max_length=140, blank=True)
    period = models.CharField("بازهٔ زمانی", max_length=80, blank=True)
    description = models.TextField("توضیحات", blank=True)
    url = models.URLField("نشانی", blank=True, validators=[web_url])
    position = models.PositiveIntegerField("ترتیب نمایش", default=0)
    title_en = models.CharField("عنوان انگلیسی", max_length=160, blank=True)
    organization_en = models.CharField("نام انگلیسی سازمان", max_length=140, blank=True)
    period_en = models.CharField("بازهٔ زمانی به انگلیسی", max_length=80, blank=True)
    description_en = models.TextField("توضیحات انگلیسی", blank=True)

    class Meta:
        ordering = ("position", "id")
        verbose_name = "ردیف رزومه"
        verbose_name_plural = "ردیف‌های رزومه"

    def __str__(self):
        return self.title
