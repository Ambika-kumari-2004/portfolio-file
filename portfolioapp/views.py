import re
from django.contrib import messages
from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from django.shortcuts import redirect, render
from django.urls import reverse

from portfolioapp.models import Contact


def _normalize_phone(raw_number: str) -> str:
    """Strip formatting and normalize optional Indian country/trunk prefixes to 10 digits."""
    digits = re.sub(r"[\s\-().+]", "", raw_number)
    if digits.startswith("91") and len(digits) == 12:
        digits = digits[2:]
    elif digits.startswith("0") and len(digits) == 11:
        digits = digits[1:]
    return digits


def home(request):
    """Render the portfolio landing page."""
    return render(request, 'home.html')


def contact(request):
    """Validate and store contact form submissions, preserving user input on errors."""
    if request.method != "POST":
        return redirect(f"{reverse('home')}#contact")

    name = (request.POST.get('name') or '').strip()
    email = (request.POST.get('email') or '').strip()
    raw_number = (request.POST.get('number') or '').strip()
    content = (request.POST.get('content') or '').strip()
    form_data = {
        'name': name,
        'email': email,
        'number': raw_number,
        'content': content,
    }

    if not (2 <= len(name) <= 40):
        messages.error(request, 'Name must be between 2 and 40 characters.')
        return render(request, 'home.html', {'form_data': form_data, 'scroll_to': 'contact'})

    try:
        validate_email(email)
    except ValidationError:
        messages.error(request, 'Please enter a valid email address.')
        return render(request, 'home.html', {'form_data': form_data, 'scroll_to': 'contact'})

    if len(email) > 40:
        messages.error(request, 'Email must be 40 characters or fewer.')
        return render(request, 'home.html', {'form_data': form_data, 'scroll_to': 'contact'})

    number = _normalize_phone(raw_number)
    if not (number.isdigit() and len(number) == 10):
        messages.error(request, 'Please enter a valid 10-digit phone number.')
        return render(request, 'home.html', {'form_data': form_data, 'scroll_to': 'contact'})

    if not (5 <= len(content) <= 400):
        messages.error(request, 'Message must be between 5 and 400 characters.')
        return render(request, 'home.html', {'form_data': form_data, 'scroll_to': 'contact'})

    Contact.objects.create(name=name, email=email, content=content, number=number)
    messages.success(request, 'Thank you for reaching out! Your message has been sent.')
    return redirect(f"{reverse('home')}#contact")
