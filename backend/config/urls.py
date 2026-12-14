from django.contrib import admin
from django.urls import path

from newsroom import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/profile/", views.profile),
    path("api/categories/", views.categories),
    path("api/posts/", views.posts),
    path("api/posts/<str:slug>/", views.post_detail),
    path("", views.site, name="home"),
    path("blog/", views.site),
    path("blog/<str:slug>/", views.site),
    path("resume/", views.site),
    path("fa/", views.site, {"language": "fa"}),
    path("fa/blog/", views.site, {"language": "fa"}),
    path("fa/blog/<str:slug>/", views.site, {"language": "fa"}, name="blog_post"),
    path("fa/resume/", views.site, {"language": "fa"}),
    path("en/", views.site, {"language": "en"}),
    path("en/blog/", views.site, {"language": "en"}),
    path("en/blog/<str:slug>/", views.site, {"language": "en"}),
    path("en/resume/", views.site, {"language": "en"}),
]
