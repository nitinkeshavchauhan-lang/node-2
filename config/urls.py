from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include
from django.urls import path
from django.views import defaults as default_views
from django.views.generic import TemplateView

from study_on_campus.utils.common_functions import get_ip

urlpatterns = [
    path(
        "",
        login_required(TemplateView.as_view(template_name="pages/home.html")),
        name="home",
    ),
    path(
        "about/",
        TemplateView.as_view(template_name="pages/about.html"),
        name="about",
    ),
    path("services/users/", include("user_management.urls.web_urls")),
    path("services/curriculum/", include("curriculum_management.urls.web_urls")),
    path("services/classroom/", include("classroom_management.urls.web_urls")),
    path("services/registration/", include("registration_management.urls.web_urls")),
    path("services/profile/", include("profile_management.urls.web_urls")),
    path("services/course/", include("course_management.urls.web_urls")),
    path("services/grades/", include("grade_management.urls")),
    # Django Admin, use {% url 'admin:index' %}
    path(settings.ADMIN_URL, admin.site.urls),
    path("about/ip/", get_ip, name="get-ip"),
    # User management
    # Your stuff: custom urls includes go here
    # https://docs.djangoproject.com/en/5.1/howto/static-files/#serving-static-files-during-development
    # Media files
]
urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


if settings.DEBUG:
    # This allows the error pages to be debugged during development, just visit
    # these url in browser to see how these error pages look like.
    urlpatterns += [
        path(
            "400/",
            default_views.bad_request,
            kwargs={"exception": Exception("Bad Request!")},
        ),
        path(
            "403/",
            default_views.permission_denied,
            kwargs={"exception": Exception("Permission Denied")},
        ),
        path(
            "404/",
            default_views.page_not_found,
            kwargs={"exception": Exception("Page not Found")},
        ),
        path("500/", default_views.server_error),
    ]
    if "debug_toolbar" in settings.INSTALLED_APPS:
        import debug_toolbar

        urlpatterns = [
            path("__debug__/", include(debug_toolbar.urls)),
            *urlpatterns,
        ]
