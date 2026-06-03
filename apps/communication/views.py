from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, DetailView, CreateView, TemplateView
from django.urls import reverse_lazy
from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect
from .models import Announcement, Message
from .forms import AnnouncementForm, MessageForm
from django.utils import timezone


class AnnouncementListView(LoginRequiredMixin, ListView):
    model = Announcement
    template_name = 'communication/announcement_list.html'
    context_object_name = 'announcements'
    paginate_by = 10

    def get_queryset(self):
        queryset = Announcement.objects.filter(is_active=True).select_related('created_by')
        user = self.request.user
        if user.is_teacher():
            queryset = queryset.filter(
                Q(audience='all') | Q(audience='teachers')
            )
        elif user.is_student():
            queryset = queryset.filter(
                Q(audience='all') | Q(audience='students')
            )
        elif user.is_parent():
            queryset = queryset.filter(
                Q(audience='all') | Q(audience='parents')
            )
        return queryset


class AnnouncementCreateView(LoginRequiredMixin, CreateView):
    model = Announcement
    form_class = AnnouncementForm
    template_name = 'communication/announcement_form.html'
    success_url = reverse_lazy('announcement_list')

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        messages.success(self.request, 'Announcement published successfully.')
        return super().form_valid(form)


class InboxView(LoginRequiredMixin, ListView):
    model = Message
    template_name = 'communication/inbox.html'
    context_object_name = 'messages'
    paginate_by = 20

    def get_queryset(self):
        return Message.objects.filter(recipient=self.request.user).select_related('sender')


class SentMessagesView(LoginRequiredMixin, ListView):
    model = Message
    template_name = 'communication/sent.html'
    context_object_name = 'messages'
    paginate_by = 20

    def get_queryset(self):
        return Message.objects.filter(sender=self.request.user).select_related('recipient')


class MessageDetailView(LoginRequiredMixin, DetailView):
    model = Message
    template_name = 'communication/message_detail.html'
    context_object_name = 'message'

    def get_object(self, queryset=None):
        message = super().get_object(queryset)
        if message.recipient == self.request.user and not message.is_read:
            message.is_read = True
            message.read_at = timezone.now()
            message.save()
        return message


class ComposeMessageView(LoginRequiredMixin, CreateView):
    model = Message
    form_class = MessageForm
    template_name = 'communication/compose.html'
    success_url = reverse_lazy('inbox')

    def form_valid(self, form):
        form.instance.sender = self.request.user
        messages.success(self.request, 'Message sent successfully.')
        return super().form_valid(form)


class NotificationListView(LoginRequiredMixin, ListView):
    template_name = 'communication/notification_list.html'
    context_object_name = 'notifications'
    paginate_by = 20

    def get_queryset(self):
        from apps.users.models import Notification
        return Notification.objects.filter(recipient=self.request.user)


def mark_notification_read(request, pk):
    from apps.users.models import Notification
    notification = get_object_or_404(Notification, pk=pk, recipient=request.user)
    notification.is_read = True
    notification.save()
    return redirect('notification_list')


def mark_all_notifications_read(request):
    from apps.users.models import Notification
    Notification.objects.filter(recipient=request.user, is_read=False).update(is_read=True)
    messages.success(request, 'All notifications marked as read.')
    return redirect('notification_list')
