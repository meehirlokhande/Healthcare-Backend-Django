from django.contrib import admin
from .models import Doctor


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'specialization', 'created_at')
    list_filter = ('specialization', 'created_at')
    search_fields = ('name', 'email', 'phone', 'specialization')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Doctor Information', {
            'fields': ('name', 'email', 'phone', 'address', 'specialization', 'experience_years', 'qualifications')
        }),
        ('System Information', {
            'fields': ('created_at', 'updated_at')
        }),
    )

