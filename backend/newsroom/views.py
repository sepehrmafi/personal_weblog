from django.conf import settings
from django.db.models import Q
from django.http import FileResponse, HttpResponse, JsonResponse
from django.views.decorators.http import require_safe

from .models import Category, Post, Profile, ResumeEntry


def category_data(category):
    return {
        "name": category.name,
        "slug": category.slug,
        "cover_label": category.cover_label,
    }


def post_data(post):
    words = len(post.body.split())
    return {
        "title": post.title,
        "slug": post.slug,
        "excerpt": post.excerpt,
        "cover": post.cover,
        "category": category_data(post.category),
        "published_at": post.published_at.isoformat(),
        "reading_minutes": max(1, (words + 199) // 200),
    }


@require_safe
def posts(request):
    queryset = Post.objects.published().select_related("category")
    category = request.GET.get("category", "")[:60]
    query = request.GET.get("q", "").strip()[:120]
    if category:
        queryset = queryset.filter(category__slug=category)
    if query:
        queryset = queryset.filter(
            Q(title__icontains=query) | Q(excerpt__icontains=query) | Q(body__icontains=query)
        )
    limit = request.GET.get("limit")
    if limit is not None:
        if not limit.isascii() or not limit.isdecimal() or len(limit) > 2 or int(limit) < 1:
            return JsonResponse({"detail": "محدودهٔ تعداد نوشته‌ها معتبر نیست."}, status=400)
        queryset = queryset[:int(limit)]
    return JsonResponse({"posts": [post_data(post) for post in queryset]})


@require_safe
def post_detail(request, slug):
    post = Post.objects.published().select_related("category").filter(slug=slug).first()
    if post is None:
        return JsonResponse({"detail": "نوشته پیدا نشد."}, status=404)
    return JsonResponse({**post_data(post), "body": post.body})


@require_safe
def categories(request):
    posts = Post.objects.published()
    visible = Category.objects.filter(posts__in=posts).distinct()
    return JsonResponse([category_data(category) for category in visible], safe=False)


def nonempty_lines(value):
    return list(dict.fromkeys(line for line in map(str.strip, value.splitlines()) if line))


def profile_data(record):
    grouped_entries = {key: [] for key in ResumeEntry.Kind.values}
    for entry in record.entries.values("id", "kind", "title", "organization", "period", "description", "url"):
        grouped_entries[entry.pop("kind")].append(entry)

    return {
        "name": record.name,
        "role": record.role,
        "intro": record.intro,
        "bio": record.bio,
        "location": record.location,
        "skills": nonempty_lines(record.skills),
        "languages": nonempty_lines(record.languages),
        "email": record.email,
        "github_url": record.github_url,
        "linkedin_url": record.linkedin_url,
        **grouped_entries,
    }


@require_safe
def profile(request):
    record = Profile.objects.filter(pk=1).first()
    if record is None:
        return JsonResponse({"detail": "رزومه هنوز تنظیم نشده است."}, status=404)
    return JsonResponse(profile_data(record))


@require_safe
def site(request, slug=None):
    try:
        frontend = (settings.FRONTEND_DIST / "index.html").open("rb")
    except FileNotFoundError:
        return HttpResponse("ابتدا frontend را با npm run build بسازید.", status=503)

    status = 200
    if slug and not Post.objects.published().filter(slug=slug).exists():
        status = 404
    return FileResponse(frontend, content_type="text/html; charset=utf-8", status=status)
