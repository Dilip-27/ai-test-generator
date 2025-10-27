from django.urls import path
from . import views

urlpatterns = [
    path("landing_page/", views.landing_page, name="landing_page"),       # root landing page (with issues)
    path("items/", views.item_list, name="item_list"),       # <--- required by tests
    path("", views.generate_ai_test, name="generate_ai_test"),
    path('blog/', views.blog_view, name='blog-home'),
    path('post/<int:id>/', views.blog_view, name='post-detail')
]
