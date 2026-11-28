

# Create your views here.
from django.shortcuts import render

def home(request):
    return render(request, 'server/index.html')