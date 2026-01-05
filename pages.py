from django.http import HttpResponse

def Services(request):
    return HttpResponse("<h1>welcome services</h1>")

def FAQ(request):
    return HttpResponse("<h1>welcome FAQ pages</h1>")