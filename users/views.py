from django.shortcuts import render
from django.shortcuts import redirect
# from django.http import HttpResponse,JsonResponse
# from django.contrib.auth.forms import UserCreationForm
from .forms import Customregistrationform
from django.contrib import messages
def register(request):
    if request.method=="POST":
        register_form=Customregistrationform(request.POST)
        
        if register_form.is_valid():
            register_form.save()
            messages.success(request,"User Created Successfully!")
            return redirect("todolist")    
    else:
        register_form=Customregistrationform()
    
    return render(request,'register.html',{'register_form':register_form})
