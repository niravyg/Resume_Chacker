from django.contrib import admin
from .models import Resume, JobDescription, MatchResult


# Resume Class
class ResumeAdmin(admin.ModelAdmin):
    list_display = ('user', 'file_upload', 'uploaded_at')
    search_fields = ('user__username', 'user__email')
    list_filter = ('uploaded_at',)
    ordering = ('-uploaded_at',)
    
class JobDescriptionAdmin(admin.ModelAdmin):
    list_display = ('user','title','company','description','created_at')
    search_fields = ('user__username', 'user__email','title','company')
    list_filter = ('created_at',)
    ordering = ('-created_at',)
    
class MatchResultAdmin(admin.ModelAdmin):
    list_display = ('user','resume','job','score','matched_keywords','missing_keywords','created_at')
    search_fields = ('user__username','user_email','resume__file_uploaded','job__title','job__company')
    list_filter = ('created_at',)
    ordering = ('-created_at',)
    

admin.site.register(Resume,ResumeAdmin)
admin.site.register(JobDescription,JobDescriptionAdmin)
admin.site.register(MatchResult,MatchResultAdmin)

    
