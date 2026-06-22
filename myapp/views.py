from django.contrib.auth.decorators import login_required
from django.shortcuts import render,redirect
from .models import Student

# Create your views here.
@login_required
def student_list(request):
    students=Student.objects.all()

    return render(request,'myapp/student_list.html',{'students':students})

@login_required
def add_student(request):
    if request.method == "POST":
        name=request.POST.get('name')
        age=request.POST.get('age')
        email=request.POST.get('email')
        gender=request.POST.get('gender')
        course=request.POST.get('course')

        Student.objects.create(
            name=name,
            age=age,
            email=email,
            gender=gender,
            course=course
        )
        return redirect('/')
    return render(request,'myapp/add_student.html')

@login_required
def update_student(request, id):
    student = Student.objects.get(id=id)

    if request.method == "POST":
        student.name = request.POST.get('name')
        student.age = request.POST.get('age')
        student.email = request.POST.get('email')
        student.gender = request.POST.get('gender')
        student.course = request.POST.get('course')
        student.save()

        return redirect('/')

    return render(request, 'myapp/update_student.html', {'student': student})

@login_required
def delete_student(request, id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect('/')