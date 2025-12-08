from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponse
from .models import student
from django.shortcuts import render,redirect



# CREATE
@csrf_exempt
def add(request):
    if request.method == "POST":   # POST must be UPPERCASE
        name = request.POST.get("name")   # request.POST, not request.post
        age = request.POST.get("age")

        student.objects.create(name=name, age=age)
        return redirect("read")

    return render(request,'add.html')


# READ
@csrf_exempt
def list_students(request):
    students = student.objects.all()   # this must be inside a function

    text = ", ".join(f"{s.id}: {s.name} ({s.age})" for s in students)
    if not text:
        text = "No students found"

    return render(request,'read.html',{'students': students})


# UPDATE
@csrf_exempt
def update(request, id):
    s = student.objects.get(id=id)   # avoid naming it Student (confusing)

    if request.method == "POST":
        s.name = request.POST.get("name", s.name)
        s.age = request.POST.get("age", s.age)
        s.save()
        return redirect("read")

    return render(request,'update.html' ,{'student': s})


# DELETE
@csrf_exempt
def delete(request, id):
    s = student.objects.get(id=id)

    if request.method == "POST":
        s.delete()
        return redirect("read")

    return render(request,'delete.html',{'s': s})
