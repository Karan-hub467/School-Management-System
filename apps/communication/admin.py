from django.contrib import admin
from .models import Announcement, Message


@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ('title', 'priority', 'audience', 'created_by', 'is_active', 'pinned', 'created_at')
    list_filter = ('priority', 'audience', 'is_active', 'pinned', 'created_at')
    search_fields = ('title', 'content', 'created_by__username')


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('subject', 'sender', 'recipient', 'is_read', 'sent_at')
    list_filter = ('is_read', 'sent_at')
    search_fields = ('subject', 'body', 'sender__username', 'recipient__username')
