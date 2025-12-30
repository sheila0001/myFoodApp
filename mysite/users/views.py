from django.shortcuts import render, redirect

from django.contrib import messages
from .forms import RegisterForm
# Create your views here.

def register(request):
    #checks if request method is a POST one
    if request.method =='POST':
        # means that the form will contain all the datas from the POST
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Welcome {username}, your account is created')
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'users/register.html', {'form':form})