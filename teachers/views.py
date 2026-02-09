from django.shortcuts import render, redirect

def teacher_list(request):
    teachers = ["Dr. Smith", "Prof. Johnson", "Ms. Lee"]
    return render(request, "teacher_list.html", {"teachers": teachers, "message": "Welcome Teachers!"})

def teacher_add(request):
    if request.method == "POST":
        return redirect("teachers:list")
    return render(request, "teacher_form.html")

