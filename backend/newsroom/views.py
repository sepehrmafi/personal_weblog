from django.conf import settings
from django.db.models import Q
from django.http import FileResponse, HttpResponse, JsonResponse
from django.views.decorators.http import require_safe

from .models import Category, Post, Profile, ResumeEntry


def request_language(request):
    return "en" if request.GET.get("lang") == "en" else "fa"


def localized(record, field, language):
    if language == "en":
        return getattr(record, f"{field}_en") or getattr(record, field)
    return getattr(record, field)


def category_data(category, language="fa"):
    return {
        "name": localized(category, "name", language),
        "slug": category.slug,
        "cover_label": category.cover_label,
    }


def post_data(post, language="fa", *, include_body=False):
    body = localized(post, "body", language)
    words = len(body.split())
    data = {
        "title": localized(post, "title", language),
        "slug": post.slug,
        "excerpt": localized(post, "excerpt", language),
        "cover": post.cover,
        "category": category_data(post.category, language),
        "published_at": post.published_at.isoformat(),
        "reading_minutes": max(1, (words + 199) // 200),
    }
    if include_body:
        data["body"] = body
    return data


@require_safe
def posts(request):
    language = request_language(request)
    queryset = Post.objects.published_in(language).select_related("category")
    category = request.GET.get("category", "")[:60]
    query = request.GET.get("q", "").strip()[:120]
    if category:
        queryset = queryset.filter(category__slug=category)
    if query:
        suffix = "_en" if language == "en" else ""
        queryset = queryset.filter(
            Q(**{f"title{suffix}__icontains": query})
            | Q(**{f"excerpt{suffix}__icontains": query})
            | Q(**{f"body{suffix}__icontains": query})
        )
    limit = request.GET.get("limit")
    if limit is not None:
        if not limit.isascii() or not limit.isdecimal() or len(limit) > 2 or int(limit) < 1:
            detail = "Invalid post limit." if language == "en" else "محدودهٔ تعداد نوشته‌ها معتبر نیست."
            return JsonResponse({"detail": detail}, status=400)
        queryset = queryset[:int(limit)]
    return JsonResponse({"posts": [post_data(post, language) for post in queryset]})


@require_safe
def post_detail(request, slug):
    language = request_language(request)
    post = Post.objects.published_in(language).select_related("category").filter(slug=slug).first()
    if post is None:
        detail = "Post not found." if language == "en" else "نوشته پیدا نشد."
        return JsonResponse({"detail": detail}, status=404)
    return JsonResponse(post_data(post, language, include_body=True))


def visible_categories(posts):
    return Category.objects.filter(posts__in=posts).distinct()


@require_safe
def categories(request):
    language = request_language(request)
    visible = visible_categories(Post.objects.published_in(language))
    return JsonResponse([category_data(category, language) for category in visible], safe=False)


def nonempty_lines(value):
    return list(dict.fromkeys(line for line in map(str.strip, value.splitlines()) if line))


def profile_data(record, language="fa"):
    grouped_entries = {key: [] for key in ResumeEntry.Kind.values}
    for entry in record.entries.all():
        grouped_entries[entry.kind].append({
            "id": entry.id,
            "url": entry.url,
            **{key: localized(entry, key, language) for key in ("title", "organization", "period", "description")},
        })

    return {
        **{key: localized(record, key, language) for key in ("name", "role", "intro", "bio", "location")},
        "skills": nonempty_lines(record.skills),
        "languages": nonempty_lines(localized(record, "languages", language)),
        "email": record.email,
        "github_url": record.github_url,
        "linkedin_url": record.linkedin_url,
        **grouped_entries,
    }


@require_safe
def profile(request):
    language = request_language(request)
    record = Profile.objects.filter(pk=1).first()
    if record is None:
        detail = "The résumé is not available." if language == "en" else "رزومه هنوز تنظیم نشده است."
        return JsonResponse({"detail": detail}, status=404)
    return JsonResponse(profile_data(record, language))


@require_safe
def site(request, slug=None, language="en"):
    try:
        frontend = (settings.FRONTEND_DIST / "index.html").open("rb")
    except FileNotFoundError:
        return HttpResponse("ابتدا frontend را با npm run build بسازید.", status=503)

    status = 200
    if slug and not Post.objects.published_in(language).filter(slug=slug).exists():
        status = 404
    return FileResponse(frontend, content_type="text/html; charset=utf-8", status=status)
