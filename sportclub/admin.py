from django.contrib import admin
from .models import Athlete, Coach, Tournament, Team, Match


@admin.register(Athlete)
class AthleteAdmin(admin.ModelAdmin):
    list_display = ('name', 'surname', 'sport', 'age', 'coach', 'team')


admin.site.register(Coach)
admin.site.register(Tournament)
admin.site.register(Team)
admin.site.register(Match)