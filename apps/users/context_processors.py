from .models import Notification


def notification_count(request):
    if request.user.is_authenticated:
        count = Notification.objects.filter(
            recipient=request.user, is_read=False).count()
        notifications = Notification.objects.filter(
            recipient=request.user, is_read=False)[:5]
        return {
            'unread_notifications_count': count,
            'recent_notifications': notifications,
        }
    return {
        'unread_notifications_count': 0,
        'recent_notifications': [],
    }
