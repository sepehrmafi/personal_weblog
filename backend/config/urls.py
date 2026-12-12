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
    path("blog/<str:slug>/", views.site, name="blog_post"),
    path("resume/", views.site),
]
