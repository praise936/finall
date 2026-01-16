from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated,AllowAny
from django.core.mail import send_mail
from django.utils import timezone
from .models import ContactMessage
from .serializers import ContactMessageSerializer, CreateContactMessageSerializer
import logging

logger = logging.getLogger(__name__)

class ContactMessageListCreate(generics.ListCreateAPIView):
    queryset = ContactMessage.objects.all()
    
    def get_serializer_class(self):
        if self.request.method == 'POST':
            return CreateContactMessageSerializer
        return ContactMessageSerializer
    
    def get_permissions(self):
        if self.request.method == 'GET':
            return [AllowAny()]
        return []
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        # Get client info
        ip_address = self.get_client_ip(request)
        user_agent = request.META.get('HTTP_USER_AGENT', '')
        
        # Create message with additional info
        message = ContactMessage.objects.create(
            **serializer.validated_data,
            ip_address=ip_address,
            user_agent=user_agent
        )
        
        # Send email notification
        try:
            self.send_email_notification(message)
        except Exception as e:
            logger.error(f"Failed to send email: {e}")
        
        return Response({
            'message': 'Message sent successfully!',
            'data': ContactMessageSerializer(message).data
        }, status=status.HTTP_201_CREATED)
    
    def get_client_ip(self, request):
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        return ip
    
    def send_email_notification(self, message):
        subject = f"New Contact Message: {message.subject or 'No Subject'}"
        body = f"""
        New message from {message.name} ({message.email}):
        
        Subject: {message.subject or 'No Subject'}
        
        Message:
        {message.message}
        
        ---
        Received at: {message.created_at}
        IP Address: {message.ip_address}
        """
        
        send_mail(
            subject=subject,
            message=body,
            from_email='Unconventional Design <hello@unconventional.design>',
            recipient_list=['hello@unconventional.design'],  # Your email here
            fail_silently=False,
        )

class ContactMessageDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = ContactMessage.objects.all()
    serializer_class = ContactMessageSerializer
    permission_classes = [AllowAny]
    
    def update(self, request, *args, **kwargs):
        instance = self.get_object()
        
        # If updating status to 'read', set timestamp
        if 'status' in request.data and request.data['status'] == 'read':
            instance.read_at = timezone.now()
            instance.save()
        
        return super().update(request, *args, **kwargs)