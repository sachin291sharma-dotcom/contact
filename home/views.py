from django.shortcuts import render,redirect
from django.contrib import messages
from django.http import HttpResponseRedirect
from .models import Contact
from datetime import datetime


def contact(request):
    if request.method == 'POST':
        try:
            # Safe date parsing - skip if empty or invalid
            birthday_str = request.POST.get('birthday', '').strip()
            birthday = None
            if birthday_str:
                # Try common date formats from MDBootstrap
                for fmt in ['%Y-%m-%d']:
                    try:
                        birthday = datetime.strptime(birthday_str, fmt).date()
                        break
                    except ValueError:
                        continue
            
            # Create contact (birthday=None if invalid/empty)
            contact = Contact(
                first_name=request.POST.get('first_name', ''),
                last_name=request.POST.get('last_name', ''),
                email=request.POST.get('email', ''),
                phone=request.POST.get('phone', ''),
                gender=request.POST.get('gender', ''),
                birthday=birthday,  # Will be None if invalid
                subject=request.POST.get('subject', '')
            )
            contact.save()
            messages.success(request, 'Thank you! Your message has been sent.')
            return HttpResponseRedirect(request.path)
        except Exception as e:
            messages.error(request, f'Error: {str(e)}')
    
    return render(request, 'contact.html')
















