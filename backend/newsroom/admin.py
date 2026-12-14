from django.contrib import admin
from django.urls import reverse
from django.utils import timezone
from django.utils.html import format_html

from .admin_site import PUBLICATION_STATES, with_publication_state
from .models import Category, Post, Profile, ResumeEntry


class PublicationFilter(admin.SimpleListFilter):
    title = "وضعیت انتشار"
    parameter_name = "publication"

    def lookups(self, request, model_admin):
        return [(state, label) for state, (label, _) in PUBLICATION_STATES.items()]

    def queryset(self, request, queryset):
        if self.value() in PUBLICATION_STATES:
            return queryset.filter(publication_state=self.value())
        return queryset


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    change_list_template = "newsroom/admin/post_list.html"
    change_form_template = "newsroom/admin/post_form.html"
    list_display = ("title", "category", "publication_badge", "publication_date", "last_update")
    list_filter = (PublicationFilter, "category", "published_at")
    list_select_related = ("category",)
    ordering = ("-updated_at", "-id")
    search_fields = ("title", "excerpt", "body", "title_en", "excerpt_en", "body_en")
    prepopulated_fields = {"slug": ("title",)}
    list_per_page = 20
    show_facets = admin.ShowFacets.NEVER
    fieldsets = (
        ("متن نوشته", {"fields": ("title", "slug", "excerpt", "body")}),
        ("ترجمهٔ انگلیسی", {"fields": ("title_en", "excerpt_en", "body_en")}),
        ("تنظیمات انتشار", {"fields": ("category", "cover", "status", "published_at")}),
    )

    def get_queryset(self, request):
        return with_publication_state(super().get_queryset(request), timezone.now())

    @admin.display(description="وضعیت", ordering="publication_state")
    def publication_badge(self, obj):
        label, _ = PUBLICATION_STATES[obj.publication_state]
        return format_html('<span class="publication-badge {}">{}</span>', obj.publication_state, label)

    @admin.display(description="زمان انتشار", ordering="published_at", empty_value="—")
    def publication_date(self, obj):
        if obj.publication_state != "draft":
            return self.date_markup(obj.published_at)
        return None

    @admin.display(description="آخرین ویرایش", ordering="updated_at")
    def last_update(self, obj):
        return self.date_markup(obj.updated_at)

    @staticmethod
    def date_markup(value):
        value = timezone.localtime(value)
        return format_html('<time datetime="{}" data-persian-date>{}</time>', value.isoformat(), value.strftime("%Y/%m/%d"))

    def view_on_site(self, obj):
        if obj.publication_state == "published":
            return reverse("blog_post", args=(obj.slug,))
        return None


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "cover_label")
    search_fields = ("name", "name_en", "slug")
    prepopulated_fields = {"slug": ("name",)}


class ResumeEntryInline(admin.StackedInline):
    model = ResumeEntry
    extra = 0


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    fieldsets = (
        ("معرفی", {"fields": ("name", "role", "location", "intro", "bio", "skills", "languages")}),
        ("نسخهٔ انگلیسی", {"fields": ("name_en", "role_en", "location_en", "intro_en", "bio_en", "languages_en")}),
        ("راه‌های ارتباطی عمومی", {"fields": ("email", "github_url", "linkedin_url")}),
    )
    inlines = [ResumeEntryInline]

    def has_add_permission(self, request):
        return super().has_add_permission(request) and not Profile.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False
