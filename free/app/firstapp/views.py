from django.shortcuts import render
from django.http import HttpResponse
from django.views import View
from .forms import ReservationForm
# Create your views here.
def hello_world(request):
    return HttpResponse("Hello, World!")


class HelloEthiopia(View):
    def get(self , request):
        return HttpResponse("Hello World")

# next
def home(request):
    if request.method == 'POST':
        form = ReservationForm(request.POST)
        if form.is_valid():
            form.save()
            return render(
                request,
                'index.html',
                {
                    'form': ReservationForm(),
                    'success': 'Reservation submitted successfully!',
                },
            )
    else:
        form = ReservationForm()

    return render(request, 'index.html', {'form': form})