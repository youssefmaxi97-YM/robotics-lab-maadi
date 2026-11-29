from django.contrib import admin
from .models import Testimonial


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ("author_name", "role", "category", "rating", "is_approved", "created_at")
    list_filter = ("category", "is_approved", "rating")
    search_fields = ("author_name", "role", "quote", "project_or_course")
    list_editable = ("is_approved",)
