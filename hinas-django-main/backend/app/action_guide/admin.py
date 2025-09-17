from django.contrib import admin

from app.action_guide.models import ActionGuide


@admin.register(ActionGuide)
class ActionGuideAdmin(admin.ModelAdmin):
    pass
