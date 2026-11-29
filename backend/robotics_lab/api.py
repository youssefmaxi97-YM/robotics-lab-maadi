from django.utils.decorators import method_decorator
from django.views.decorators.cache import never_cache
from wagtail.api.v2.router import WagtailAPIRouter
from wagtail.api.v2.views import BaseAPIViewSet, PagesAPIViewSet
from wagtail.documents.api.v2.views import DocumentsAPIViewSet
from wagtail.images.api.v2.views import ImagesAPIViewSet

from home.models import Testimonial

CACHE_BUST_PARAMS = {"t", "_t", "timestamp", "nocache", "_"}


class ZeroCacheMixin:
    """
    Mixin for Wagtail API v2 ViewSets:
    1. Allows cache-busting query params (?t=...) without triggering Wagtail's
       strict unknown query parameter 400 error.
    2. Injects Cache-Control: no-cache, no-store, must-revalidate on every response.
    """

    @method_decorator(never_cache)
    def dispatch(self, request, *args, **kwargs):
        return super().dispatch(request, *args, **kwargs)

    def finalize_response(self, request, response, *args, **kwargs):
        response = super().finalize_response(request, response, *args, **kwargs)
        response["Cache-Control"] = "no-cache, no-store, must-revalidate, max-age=0"
        response["Pragma"] = "no-cache"
        response["Expires"] = "0"
        return response


class NoCachePagesAPIViewSet(ZeroCacheMixin, PagesAPIViewSet):
    known_query_parameters = PagesAPIViewSet.known_query_parameters.union(
        CACHE_BUST_PARAMS
    )


class NoCacheImagesAPIViewSet(ZeroCacheMixin, ImagesAPIViewSet):
    known_query_parameters = ImagesAPIViewSet.known_query_parameters.union(
        CACHE_BUST_PARAMS
    )


class NoCacheDocumentsAPIViewSet(ZeroCacheMixin, DocumentsAPIViewSet):
    known_query_parameters = DocumentsAPIViewSet.known_query_parameters.union(
        CACHE_BUST_PARAMS
    )


class ApprovedTestimonialsAPIViewSet(ZeroCacheMixin, BaseAPIViewSet):
    """
    Exposes approved Testimonial snippets (is_approved=True) directly at
    /api/v2/testimonials/
    """

    model = Testimonial
    known_query_parameters = BaseAPIViewSet.known_query_parameters.union(
        CACHE_BUST_PARAMS | {"category", "is_approved"}
    )
    body_fields = BaseAPIViewSet.body_fields + [
        "author_name",
        "role",
        "category",
        "quote",
        "rating",
        "project_or_course",
        "avatar_data",
        "is_approved",
        "created_at",
    ]
    listing_default_fields = BaseAPIViewSet.listing_default_fields + [
        "author_name",
        "role",
        "category",
        "quote",
        "rating",
        "project_or_course",
        "avatar_data",
        "is_approved",
        "created_at",
    ]

    def get_queryset(self):
        qs = Testimonial.objects.filter(is_approved=True).order_by("-created_at", "id")
        category = self.request.GET.get("category")
        if category:
            qs = qs.filter(category=category)
        return qs


api_router = WagtailAPIRouter("wagtailapi")
api_router.register_endpoint("pages", NoCachePagesAPIViewSet)
api_router.register_endpoint("images", NoCacheImagesAPIViewSet)
api_router.register_endpoint("documents", NoCacheDocumentsAPIViewSet)
api_router.register_endpoint("testimonials", ApprovedTestimonialsAPIViewSet)
