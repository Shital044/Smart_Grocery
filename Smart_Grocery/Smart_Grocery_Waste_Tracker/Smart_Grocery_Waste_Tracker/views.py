from django.shortcuts import render

# ✅ Static / simple pages only

def index(request):
    return render(request, "index.html")

def about(request):
    return render(request, "about.html")

def contact(request):
    return render(request, "contact.html")

def dashboard(request):
    return render(request, "dashboard.html")

def howitworks(request):
    return render(request, "howitworks.html")

def functionality(request):
    return render(request, "functionality.html")