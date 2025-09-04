from django.contrib import admin
from core.models import Entity, SocialLinks, Question


@admin.register(Entity)
class EntityAdmin(admin.ModelAdmin):
    list_display = ('name', 'owner', 'is_active', 'category', 'created_at')
    search_fields = ('name', 'owner__username', 'category')
    list_filter = ('is_active', 'category', 'created_at')


@admin.register(SocialLinks)
class SocialLinksAdmin(admin.ModelAdmin):
    list_display = ('entity', 'instagram', 'facebook', 'twitter')
    search_fields = ('entity__name',)


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ('entity', 'question_text_en', 'created_at')
    search_fields = ('entity__name', 'question_text_en', 'question_text_ar')
    list_filter = ('created_at',)