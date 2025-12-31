from django.shortcuts import render
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings

def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        message = request.POST.get('message', '').strip()

        if not name or not email or not message:
            messages.error(request, "Please fill in all required fields.")
        else:
            email_subject = f"New contact message from {name}"
            email_body = f"""
You received a new contact message.

Name: {name}
Email: {email}

Message:
{message}
"""

            send_mail(
                email_subject,
                email_body,
                settings.DEFAULT_FROM_EMAIL,
                [settings.CONTACT_RECEIVER_EMAIL],
                fail_silently=False,
            )

            messages.success(
                request,
                "Thank you for contacting us. We will get back to you shortly."
            )

    return render(request, 'contact/contact.html')
