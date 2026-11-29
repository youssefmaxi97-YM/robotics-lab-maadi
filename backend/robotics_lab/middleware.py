from django.utils.cache import add_never_cache_headers


class NoCacheAPIMiddleware:
    """
    Enforces strict zero-cache headers on all Wagtail API v2 responses (/api/v2/*)
    so content edits in Wagtail CMS reflect immediately on the Vercel Astro SSR frontend.
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        if request.path.startswith("/api/"):
            add_never_cache_headers(response)
            response["Cache-Control"] = "no-cache, no-store, must-revalidate, max-age=0"
            response["Pragma"] = "no-cache"
            response["Expires"] = "0"
            response["Surrogate-Control"] = "no-store"
            response["CDN-Cache-Control"] = "no-store"
            response["Vercel-CDN-Cache-Control"] = "no-store"
        return response
