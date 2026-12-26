from django.shortcuts import render
from django.http import HttpResponse
from django.views import View
# Create your views here.


def hello_Ethiopia(request):
    return HttpResponse("Hello Ethiopia")


class HelloEthiopiaView(View):
    def get(self, request):
        return HttpResponse("Hello Ethiopia from class-based view")