from django.http import HttpResponse

def student(request):
    return HttpResponse("""
        <h1>Student Details</h1>
        <p>Name: Gayatri</p>
        <p>Age: 20</p>
        <p>Branch: Computer Engineering</p>
        <p>College: Saraswati</p>
    """)