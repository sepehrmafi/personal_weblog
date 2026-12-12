from django.contrib import admin

from .models import Category, Post, Profile, ResumeEntry

admin.site.site_header = "مدیریت وبلاگ سپهر"
admin.site.site_title = "مدیریت وبلاگ"
admin.site.index_title = "محتوای وب‌سایت"


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "status", "published_at", "updated_at")
    list_filter = ("status", "category", "published_at")
    list_select_related = ("category",)
    search_fields = ("title", "excerpt", "body")
    prepopulated_fields = {"slug": ("title",)}
    autocomplete_fields = ("category",)
    fieldsets = (
        ("نوشته", {"fields": ("title", "slug", "excerpt", "body", "category", "cover")}),
        ("انتشار", {"fields": ("status", "published_at")}),
    )


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "cover_label")
    search_fields = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}


class ResumeEntryInline(admin.StackedInline):
    model = ResumeEntry
    extra = 0


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    fieldsets = (
        ("معرفی", {"fields": ("name", "role", "location", "intro", "bio", "skills", "languages")}),
        ("راه‌های ارتباطی عمومی", {"fields": ("email", "github_url", "linkedin_url")}),
    )
    inlines = [ResumeEntryInline]

    def has_add_permission(self, request):
        return super().has_add_permission(request) and not Profile.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False
