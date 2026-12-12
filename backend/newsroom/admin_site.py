from django.contrib.admin import AdminSite
from django.db.models import Case, Count, Value, When
from django.urls import reverse
from django.utils import timezone

from .models import Post

PUBLICATION_STATES = {
    "published": ("منتشرشده", "check-circle"),
    "draft": ("پیش‌نویس", "file-pen"),
    "scheduled": ("زمان‌بندی‌شده", "calendar"),
}

NAVIGATION_ICONS = {
    "newsroom.Post": "files",
    "newsroom.Category": "tags",
    "newsroom.Profile": "profile",
    "auth.User": "users",
    "auth.Group": "shield",
}


def with_publication_state(queryset, now):
    return queryset.annotate(
        publication_state=Case(
            When(status=Post.Status.PUBLISHED, published_at__lte=now, then=Value("published")),
            When(status=Post.Status.PUBLISHED, published_at__gt=now, then=Value("scheduled")),
            default=Value("draft"),
        ),
    )


class NewsroomAdminSite(AdminSite):
    site_header = "مدیریت وبلاگ"
    site_title = "مدیریت وبلاگ سپهر"
    index_title = "داشبورد"
    index_template = "newsroom/admin/dashboard.html"
    login_template = "newsroom/admin/login.html"
    enable_nav_sidebar = False

    def each_context(self, request):
        context = super().each_context(request)
        match = request.resolver_match
        route = (match.url_name or "") if match else ""
        context["available_apps"].sort(key=lambda app: app["app_label"] != "newsroom")
        for app in context["available_apps"]:
            if app["app_label"] == "newsroom":
                app["models"].sort(key=lambda model: model["object_name"] != "Post")
            for model in app["models"]:
                model_name = model["object_name"]
                model["icon"] = NAVIGATION_ICONS.get(f'{app["app_label"]}.{model_name}', "files")
                model["active"] = route.startswith(f'{app["app_label"]}_{model_name.lower()}_')
        return context

    def index(self, request, extra_context=None):
        post_admin = self.get_model_admin(Post)
        can_view_posts = post_admin.has_view_or_change_permission(request)
        context = {
            "can_view_posts": can_view_posts,
            "can_add_post": post_admin.has_add_permission(request),
        }
        if can_view_posts:
            posts = post_admin.get_queryset(request)
            counts = {
                row["publication_state"]: row["count"]
                for row in posts.order_by().values("publication_state").annotate(count=Count("pk"))
            }
            post_list = reverse("admin:newsroom_post_changelist")
            tiles = [{
                "label": "همهٔ نوشته‌ها",
                "count": sum(counts.values()),
                "icon": "files",
                "tone": "all",
                "url": post_list,
            }]
            for state, (label, icon) in PUBLICATION_STATES.items():
                tiles.append({
                    "label": label,
                    "count": counts.get(state, 0),
                    "icon": icon,
                    "tone": state,
                    "url": f"{post_list}?publication={state}",
                })

            recent = list(posts.order_by("-updated_at", "-pk")[:6])
            for post in recent:
                post.publication_label = PUBLICATION_STATES[post.publication_state][0]
            context.update(
                tiles=tiles,
                recent_posts=recent,
                scheduled_posts=posts.filter(publication_state="scheduled").order_by("published_at")[:3],
            )
        return super().index(request, {**context, **(extra_context or {})})
