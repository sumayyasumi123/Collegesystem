from django.shortcuts import render, redirect

def student_list(request):
    students = ["Alice", "Bob", "Charlie"]
    return render(request, "student_list.html", {"students": students, "message": "Welcome Students!"})

def student_add(request):
    if request.method == "POST":
        # Normally save form data here
        return redirect("students:list")
    return render(request, "student_form.html")

