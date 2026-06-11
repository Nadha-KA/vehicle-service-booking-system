from django.shortcuts import render, redirect
from .forms import BookingForm

def home(request):
    if request.method == 'POST':
        form = BookingForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('/')

    else:
        form = BookingForm()

    return render(request, 'booking/home.html', {'form': form})
def services(request):
    return render(request, 'booking/services.html')
def about(request):
    return render(request, 'booking/about.html')
def contact(request):
    return render(request, 'booking/contact.html')
