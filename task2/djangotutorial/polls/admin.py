from django.contrib import admin

from .models import Question

# Register the Question model so it appears in the admin site
# (/admin/), where we can add, edit and delete questions without code.
admin.site.register(Question)
