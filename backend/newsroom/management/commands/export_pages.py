import json
from pathlib import Path

from django.core.exceptions import ValidationError
from django.core.management.base import BaseCommand, CommandError
from django.core.validators import validate_unicode_slug

from newsroom.models import Category, Post, Profile
from newsroom.views import category_data, post_data, profile_data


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

        profile = profile_data(record)
        if not include_email:
            profile["email"] = ""

        posts = Post.objects.published()
        categories = Category.objects.filter(posts__in=posts).distinct()
        articles = []
        for post in posts.select_related("category"):
            try:
                validate_unicode_slug(post.slug)
            except ValidationError as exc:
                raise CommandError(f"Invalid slug on published post {post.pk}.") from exc
            articles.append({**post_data(post), "body": post.body})

        data = {
            "profile": profile,
            "categories": [category_data(category) for category in categories],
            "posts": articles,
        }
        (output / "content.json").write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")

        html = index.read_text(encoding="utf-8")
        if '<base id="pages-base"' in html:
            html = html.replace('\n    <base id="pages-base" href="./">', "", 1)

        # Known routes have a relative base so CSS and scripts load without running JavaScript first.
        routes = [Path(), Path("resume"), Path("blog")]
        routes.extend(Path("blog") / article["slug"] for article in articles)
        for route in routes:
            directory = output / route
            directory.mkdir(parents=True, exist_ok=True)
            depth = "../" * len(route.parts) or "./"
            base = f'<base id="pages-base" href="{depth}">'
            page = html.replace("<head>", f"<head>\n    {base}", 1)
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

        self.stdout.write(self.style.SUCCESS(f"Exported résumé and {len(articles)} published posts."))
