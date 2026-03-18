from django.shortcuts import render, redirect
from .models import Contact

# Create your views here.
def index(request):
    return render(request,'index.html')


def project_showcase(request):
    return render(request, 'project_showcase.html')


def contact(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        message = request.POST.get("message")

        # Save into database
        Contact.objects.create(name=name, email=email, message=message)
        return redirect("/?success=true#contact")  # Redirect with success parameter

    return redirect("/#contact")  # Redirect to contact section


# Show submitted contacts
def contactlist(request):
    contacts = Contact.objects.all().order_by("-created_at")  # Latest first
    return render(request, "contactlist.html", {"contacts": contacts})