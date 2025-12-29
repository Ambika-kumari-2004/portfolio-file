from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib import messages
from portfolioapp import models
from portfolioapp.models import Contact

# from django.contrib.auth.decorators import login_required

def home(request):
    return render(request, 'home.html')


def contact(request):
    if request.method == "POST":
        print('post')

        name = request.POST.get('name')
        email = request.POST.get('email')
        number = request.POST.get('number')
        content = request.POST.get('content')

        print(name, email, number, content)

        # Validate Name
        if len(name) > 1 and len(name) < 30:
            pass
        else:
            messages.error(request, 'Length of name should be greater than 2 and less than 30 characters.')
            return render(request, 'home.html')

        # Validate Phone Number
        print(len(number))
        if len(number) > 9 and len(number) < 13:
            pass
        else:
            messages.error(request, 'Invalid number, please try again.')
            return render(request, 'home.html')

        # Save to Database
        ins = models.Contact(name=name, email=email, content=content, number=number)
        ins.save()

        messages.success(request, 'Thank You for contacting me! Your message has been saved.')
        print('Data has been saved to database')
    else:
        print('The request is not POST')

    return render(request, 'home.html')
