import json
from pathlib import Path

from django.core.exceptions import ValidationError
from django.core.management.base import BaseCommand, CommandError
from django.core.validators import validate_unicode_slug

from newsroom.models import Post, Profile
from newsroom.views import category_data, post_data, profile_data, visible_categories


class Command(BaseCommand):
    help = "Export the public website to an existing GitHub Pages build."

    def add_arguments(self, parser):
        parser.add_argument("output", type=Path)
        parser.add_argument("--include-email", action="store_true")

    def handle(self, *, output, include_email, **options):
        index = output / "index.html"
        if not index.is_file():
            raise CommandError("Run npm run build:pages first and pass its output directory.")

        record = Profile.objects.filter(pk=1).first()
        if record is None:
            raise CommandError("Set up the résumé profile before exporting.")

        articles_by_language = {}
        for language, filename in (("fa", "content.json"), ("en", "content-en.json")):
            profile = profile_data(record, language)
            if not include_email:
                profile["email"] = ""

            posts = Post.objects.published_in(language)
            articles = []
            for post in posts.select_related("category"):
                try:
                    validate_unicode_slug(post.slug)
                except ValidationError as exc:
                    raise CommandError(f"Invalid slug on published post {post.pk}.") from exc
                articles.append(post_data(post, language, include_body=True))

            data = {
                "profile": profile,
                "categories": [category_data(category, language) for category in visible_categories(posts)],
                "posts": articles,
            }
            (output / filename).write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            articles_by_language[language] = articles

        html = index.read_text(encoding="utf-8")
        if '<base id="pages-base"' in html:
            html = html.replace('\n    <base id="pages-base" href="./">', "", 1)

        # Known routes have a relative base so CSS and scripts load without running JavaScript first.
        for language, articles in articles_by_language.items():
            prefixes = (Path(), Path("en")) if language == "en" else (Path("fa"),)
            pages = [Path(), Path("resume"), Path("blog"), *(Path("blog") / article["slug"] for article in articles)]
            routes = [prefix / page for prefix in prefixes for page in pages]
            template = html
            if language == "fa":
                template = html.replace('<html lang="en" dir="ltr">', '<html lang="fa" dir="rtl">', 1)
                template = template.replace("Sepehr Mafi Bordbar | Blog &amp; Resume", "سپهر مافی بردبار | وبلاگ و رزومه")
                template = template.replace(
                    "Sepehr Mafi Bordbar, a backend developer writing about Python, Django, API design and Docker.",
                    "رزومه و نوشته‌های سپهر مافی بردبار، توسعه‌دهندهٔ بک‌اند با تمرکز بر Python، Django، طراحی API و Docker.",
                ).replace("Please enable JavaScript to view the blog.", "برای دیدن وبلاگ، جاوااسکریپت را فعال کنید.")
            for route in routes:
                directory = output / route
                directory.mkdir(parents=True, exist_ok=True)
                depth = "../" * len(route.parts) or "./"
                base = f'<base id="pages-base" href="{depth}">'
                page = template.replace("<head>", f"<head>\n    {base}", 1)
                (directory / "index.html").write_text(page, encoding="utf-8")

        # For unknown routes, the depth is arbitrary and the browser determines the site root.
        fallback_base = """<script>
      const projectRoot = '/personal_weblog/';
      const base = document.createElement('base');
      base.href = location.pathname.startsWith(projectRoot) ? projectRoot : '/';
      document.currentScript.before(base);
    </script>"""
        fallback = html.replace("<head>", f"<head>\n    {fallback_base}", 1)
        (output / "404.html").write_text(fallback, encoding="utf-8")
        (output / ".nojekyll").touch()

        counts = ", ".join(f"{language}: {len(posts)}" for language, posts in articles_by_language.items())
        self.stdout.write(self.style.SUCCESS(f"Exported résumé and published posts ({counts})."))
