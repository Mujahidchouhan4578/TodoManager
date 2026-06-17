from django.shortcuts import render,redirect
# from django.http import HttpResponse,JsonResponse
# Create your views here.
from todolist.models import Task
from todolist.forms import TaskForm
from django.contrib import messages
from django.core.paginator import Paginator

from django.contrib.auth.decorators import login_required
def homepage(request):
    # return HttpResponse("<h1>this is a todolist</h1>")
    
    # data={
    #     "name":"Mujahid",
    #     "Surname":"Chouhan"
    # }
    
    # return JsonResponse(data)
    # context={
    #  "page":"Home section"   
    # }
    return render(request,"main.html",{})#context)


def about(request):
    # context={
    #  "page":"About section"   
    # }
    return render(request,"about.html",{})

def contact(request):
    # context={
    #  "page":"Contact section"   
    # }
    return render(request,"contact.html",{})

@login_required
def delete_task(request,task_id):
    task_obj=Task.objects.get(id=task_id)
    task_obj.delete()
    messages.success(request,f"Task -({task_obj.task}) deleted.")
    return redirect("todolist")

@login_required
def edit_task(request,task_id):
    current_task=Task.objects.get(id=task_id)
    if request.method=="POST":
        form_data=TaskForm(request.POST or None,instance=current_task) # instance help it to update on that task only othervise it create new entry
        if form_data.is_valid():
            form_data.save()
            messages.success(request,"Task Updated Succesfully!")
            return redirect("todolist")
        
        messages.success(request,"Error encounter in Task Updation!.")  
    else:
        
        context={
           "current_task":current_task,
        }
 
 
 
        return render(request,"edit.html",context)

@login_required
def complete_task(request,task_id):
    task_obj=Task.objects.get(id=task_id)
    task_obj.is_completed=True
    task_obj.save()
    messages.success(request,"Status Has Been Changed!")
    return redirect("todolist")

@login_required
def pending_task(request,task_id):
    task_obj=Task.objects.get(id=task_id)
    task_obj.is_completed=False
    task_obj.save()
    messages.success(request,"Status Has Been Changed!")
    return redirect("todolist")

@login_required
def todolist(request):
    if request.method == "POST":
        form_data = TaskForm(request.POST)

        if form_data.is_valid():
            task = form_data.save(commit=False)
            task.owner = request.user
            task.save()

            messages.success(request, "Task Added Successfully!")
            return redirect("todolist")

        messages.success(request, "Something Went Wrong.")

    all_tasks = Task.objects.filter(owner=request.user)

    paginator = Paginator(all_tasks, 5)
    page = request.GET.get("page")
    all_tasks = paginator.get_page(page)

    context = {
        "page": "Todo Task section",
        "all_tasks": all_tasks,
    }

    return render(request, "todolist.html", context)