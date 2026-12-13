
from django.shortcuts import render, redirect
from django.views.generic import ListView, DetailView

from .models import Student

# Create Student
def student_create(request):

    if request.method == 'POST':

        Student.objects.create(
            name=request.POST.get('name'),
            age=request.POST.get('age'),
            email=request.POST.get('email'),
            course=request.POST.get('course'),
            department=request.POST.get('department')
        )

        return redirect('student_list')

    return render(request, 'student/student_form.html')

# Display all Students
class StudentListView(ListView):

    model = Student

    template_name = 'student/student_list.html'

    context_object_name = 'students'

# Display Student Details
class StudentDetailView(DetailView):

    model = Student

    template_name = 'student/student_detail.html'

    context_object_name = 'student'