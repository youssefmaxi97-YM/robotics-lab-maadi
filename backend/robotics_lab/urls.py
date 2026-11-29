from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.http import JsonResponse
from django.urls import include, path
from django.views.decorators.cache import never_cache
from wagtail import urls as wagtail_urls
from wagtail.admin import urls as wagtailadmin_urls
from wagtail.documents import urls as wagtaildocs_urls

from .api import api_router


@never_cache
def healthcheck_view(request):
    response = JsonResponse(
        {
            "status": "ok",
            "service": "Robotics Lab (Maadi) - Wagtail CMS API",
            "api_v2_pages": "/api/v2/pages/",
            "api_v2_testimonials": "/api/v2/testimonials/",
        }
    )
    response["Cache-Control"] = "no-cache, no-store, must-revalidate"
    return response


urlpatterns = [
    path("healthz/", healthcheck_view, name="healthcheck"),
    path("django-admin/", admin.site.urls),
    path("admin/", include(wagtailadmin_urls)),
    path("documents/", include(wagtaildocs_urls)),
    path("api/v2/", api_router.urls),
]

if settings.DEBUG or not getattr(settings, "USE_S3_MEDIA", False):
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

urlpatterns += [
    path("", include(wagtail_urls)),
]
