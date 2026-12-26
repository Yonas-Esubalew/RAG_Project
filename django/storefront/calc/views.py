from os import name

from django.shortcuts import render

from django.http import HttpResponse
# Create your views here.
def home(request):
    return render(request, 'index.html',{"name": "Yonas"})

def add(request):
    if request.method == "POST":
        value1 = int(request.POST['num1'])
        value2 = int(request.POST['num2'])
        result = value1 + value2
        return render(request, 'result.html', {'result': result})
    return render(request, 'index.html')