from django.shortcuts import render
from .models import Enquiry

def contact_view(request):

    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        message = request.POST.get("message")

        Enquiry.objects.create(
            name=name,
            email=email,
            message=message
        )

        return render(request, "success.html", {
            "name": name,
            "email": email,
            "message": message
        })

    # 👇 THIS LINE WAS MISSING
    return render(request, "index.html")
