from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponse
from .models import student



# CREATE
@csrf_exempt
def add(request):
    if request.method == "POST":   # POST must be UPPERCASE
        name = request.POST.get("name")   # request.POST, not request.post
        age = request.POST.get("age")

        student.objects.create(name=name, age=age)
        return HttpResponse("Student added")

    return HttpResponse("Send name and age using POST")


# READ
@csrf_exempt
def list_students(request):
    students = student.objects.all()   # this must be inside a function

    text = ", ".join(f"{s.id}: {s.name} ({s.age})" for s in students)
    if not text:
        text = "No students found"

    return HttpResponse(text)


# UPDATE
@csrf_exempt
def update(request, id):
    s = student.objects.get(id=id)   # avoid naming it Student (confusing)

    if request.method == "POST":
        s.name = request.POST.get("name", s.name)
        s.age = request.POST.get("age", s.age)
        s.save()
        return HttpResponse("Student updated")

    return HttpResponse("Send new name and age using POST")


# DELETE
@csrf_exempt
def delete(request, id):
    s = student.objects.get(id=id)

    if request.method == "POST":
        s.delete()
        return HttpResponse("Student deleted")

    return HttpResponse("Send POST request to delete")
