from django.shortcuts import render, redirect
from .forms import ContactForm
# Create your views here.


#this is the home page view function
def home_view(request):
    return render(request, 'formapp/home.html' )


#define contact_view to handle the contact form
def contact_view(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.send_email()
            return redirect('contact-success')
        
    else:
        form = ContactForm()
    context = {'form': form}
    return render (request, 'formapp/contact.html', context)


#define the contact_success_view function to handle the success page 
def contact_success_view(request):
    return render(request, 'formapp/contact-success.html')
