from django.contrib import admin
from .models import Result

@admin.register(Result)
class ResultAdmin(admin.ModelAdmin):
    list_display  = ('usn', 'subject_code', 'marks', 'sgpa', 'category', 'admission_quota')
    list_filter   = ('subject_code', 'category', 'admission_quota')
    search_fields = ('usn', 'subject_code')
