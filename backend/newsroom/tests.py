from datetime import timedelta

from django.contrib.auth import get_user_model
from django.contrib.auth.models import Permission
from django.test import TestCase
from django.utils import timezone

from .models import Category, Post


class PublicContentTests(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name="آزمایش", slug="آزمایش")
        self.now = timezone.now()

    def create_post(self, slug, status=Post.Status.PUBLISHED, published_at=None):
        return Post.objects.create(
            category=self.category,
            title="عنوان آزمایشی",
            slug=slug,
            excerpt="خلاصهٔ آزمایشی",
            body="متن کامل آزمایشی",
            status=status,
            published_at=published_at,
        )

    def test_public_list_and_detail_exclude_drafts_and_scheduled_posts(self):
        self.create_post("نوشته-عمومی")
        self.create_post("draft", Post.Status.DRAFT, self.now - timedelta(days=2))
        self.create_post("scheduled", published_at=self.now + timedelta(days=2))

        response = self.client.get("/api/posts/", {"category": self.category.slug})
        posts = response.json()["posts"]
        self.assertEqual([post["slug"] for post in posts], ["نوشته-عمومی"])
        self.assertNotIn("body", posts[0])
        self.assertEqual(self.client.get("/api/posts/نوشته-عمومی/").json()["body"], "متن کامل آزمایشی")
        for slug in ("draft", "scheduled"):
            with self.subTest(slug=slug):
                self.assertEqual(self.client.get(f"/api/posts/{slug}/").status_code, 404)

    def test_search_and_limit(self):
        self.create_post("searchable")
        self.assertEqual(len(self.client.get("/api/posts/", {"q": "متن کامل", "limit": 1}).json()["posts"]), 1)
        self.assertEqual(self.client.get("/api/posts/", {"q": "ناموجود"}).json()["posts"], [])
        self.assertEqual(self.client.get("/api/posts/", {"limit": "abc"}).status_code, 400)

    def test_draft_only_category_is_hidden(self):
        self.create_post("draft", Post.Status.DRAFT)
        self.assertNotIn(self.category.slug, {row["slug"] for row in self.client.get("/api/categories/").json()})

    def test_english_lists_only_complete_published_translations(self):
        self.category.name_en = "Bilingual tests"
        self.category.save(update_fields=["name_en"])
        translated = self.create_post("translated")
        draft = self.create_post("translated-draft", Post.Status.DRAFT)
        scheduled = self.create_post("translated-scheduled", published_at=self.now + timedelta(days=1))
        partial = self.create_post("partial")
        Post.objects.filter(pk__in=[translated.pk, draft.pk, scheduled.pk]).update(
            title_en="English title", excerpt_en="English summary", body_en="English Markdown",
        )
        Post.objects.filter(pk=partial.pk).update(title_en="Incomplete translation")

        response = self.client.get("/api/posts/", {"lang": "en", "category": self.category.slug, "q": "Markdown"})
        posts = response.json()["posts"]
        self.assertEqual([post["slug"] for post in posts], ["translated"])
        self.assertEqual(posts[0]["category"]["name"], "Bilingual tests")
        self.assertEqual(self.client.get("/api/posts/translated/?lang=en").json()["body"], "English Markdown")
        self.assertEqual(self.client.get("/api/posts/translated/").json()["body"], "متن کامل آزمایشی")
        for post in (draft, scheduled, partial):
            with self.subTest(slug=post.slug):
                self.assertEqual(self.client.get(f"/api/posts/{post.slug}/?lang=en").status_code, 404)

    def test_english_resume_uses_translated_profile_and_projects(self):
        profile = self.client.get("/api/profile/?lang=en").json()
        self.assertEqual(profile["name"], "Sepehr Mafi Bordbar")
        self.assertEqual(profile["experience"][0]["title"], "Backend Developer")
        self.assertEqual(profile["projects"][0]["title"], "Eryx")

    def test_seeded_resume_and_admin_login(self):
        self.assertTrue(self.client.get("/api/profile/").json()["projects"])
        response = self.client.get("/admin/newsroom/post/")
        self.assertRedirects(response, "/admin/login/?next=/admin/newsroom/post/")


class AdminDashboardTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.staff = get_user_model().objects.create_user(username="editor", is_staff=True)
        cls.scheduled = Post.objects.create(
            category=Category.objects.create(name="داشبورد", slug="dashboard-tests"),
            title="نوشتهٔ زمان‌بندی‌شدهٔ آزمایشی",
            slug="dashboard-scheduled",
            excerpt="خلاصه",
            body="متن",
            status=Post.Status.PUBLISHED,
            published_at=timezone.now() + timedelta(days=2),
        )

    def test_dashboard_keeps_post_details_private_from_staff_without_post_permission(self):
        self.client.force_login(self.staff)
        response = self.client.get("/admin/")
        self.assertContains(response, "پیشخوان")
        self.assertNotContains(response, self.scheduled.title)
        self.assertNotContains(response, "?publication=scheduled")
        self.assertEqual(self.client.get("/admin/newsroom/post/").status_code, 403)

    def test_view_permission_exposes_schedule_and_matching_filter(self):
        self.staff.user_permissions.add(Permission.objects.get(
            content_type__app_label="newsroom", codename="view_post",
        ))
        self.client.force_login(self.staff)
        dashboard = self.client.get("/admin/")
        self.assertContains(dashboard, self.scheduled.title)
        self.assertNotContains(dashboard, "/admin/newsroom/post/add/")
        self.assertEqual(list(dashboard.context["scheduled_posts"]), [self.scheduled])
        scheduled_list = self.client.get("/admin/newsroom/post/", {"publication": "scheduled"})
        self.assertEqual(list(scheduled_list.context["cl"].result_list), [self.scheduled])
