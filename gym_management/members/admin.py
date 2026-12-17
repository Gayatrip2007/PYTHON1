from django.contrib import admin
from .models import Member


@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'age',
        'city',
        'membership_type',
        'personal_trainer',
        'joining_date'
    )

    list_filter = ('membership_type', 'city', 'personal_trainer')

    search_fields = ('name', 'email', 'city')