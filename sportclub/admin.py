from django.contrib import admin
from .models import Athlete, Coach, Tournament

@admin.register(Athlete)
class AthleteAdmin(admin.ModelAdmin):
    list_display = ('name', 'surname', 'sport', 'age', 'coach')
admin.site.register(Coach)
admin.site.register(Tournament)