from django.shortcuts import render, HttpResponse, redirect, get_object_or_404
from .models import Student, Question, Examcode
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required

# Create your views here.
def index(abhay):
  return render(abhay, 'index.html')

def studentcode(abhay):
  if abhay.method == 'POST':
    name = abhay.POST.get('name')
    roll_no = abhay.POST.get('roll_no')
    email = abhay.POST.get('email')
    mobile = abhay.POST.get('mobile')
    branch = abhay.POST.get('branch')
    question_id = abhay.POST.get('question_id')
    latest_examcode = Examcode.objects.last()
    if not latest_examcode:
      return HttpResponse("<script>alert('No Exam Code Found');window.location.href='../'</script>")
    if question_id == latest_examcode.code:
      student = Student.objects.create(name=name, roll=roll_no, email=email, mobile=mobile, branch=branch, question_id=question_id)
      abhay.session["student_id"] = student.id
      abhay.session["student_name"] = student.name
      # abhay.session['name']=name
      
      return redirect('/examtest')
    else:
      return HttpResponse("<script>alert('Please Enter Valid Question Id');window.location.href='../'</script>")



def loginn(abhay):
  return render(abhay, 'loginn.html')

def admin_login(request):
    error = None
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None and user.is_superuser:
            login(request, user)
            request.session['username'] = username
            return redirect('/studentdash')
        else:
            error = "Invalid credentials or not a superuser"
    return render(request, "loginn.html", {"error": error})

@login_required
def admin_dashboard(abhay):
  username = abhay.session.get('username')
  if not username:
    return HttpResponse("<script>alert('Login First');window.location.href='../loginn'</script>") 
  return render(abhay, 'admin_dashboard.html')

def studentdash(abhay):
  username = abhay.session.get('username')
  if not username:
    return HttpResponse("<script>alert('Login First');window.location.href='../loginn'</script>")
  data = Student.objects.all()
  return render(abhay, 'studentdash.html', {'data': data})

def question_set(abhay):
  username = abhay.session.get('username')
  if not username:
    return HttpResponse("<script>alert('Login First');window.location.href='../loginn'</script>")
  return render(abhay, 'question_set.html')

def setQ(abhay):
  username = abhay.session.get('username')
  if not username:
    return HttpResponse("<script>alert('Login First');window.location.href='../loginn'</script>")
  if abhay.method == 'POST':
    question_text = abhay.POST.get('question_text')
    option1 = abhay.POST.get('option1')
    option2 = abhay.POST.get('option2')
    option3 = abhay.POST.get('option3')
    option4 = abhay.POST.get('option4')
    correct_option = abhay.POST.get('correct_option')
    Question.objects.create(question_text=question_text,option1=option1,option2=option2, option3=option3, option4=option4, correct_option=correct_option)
    return HttpResponse("<script>alert('questions Added');window.location.href='../question_set'</script>")
  
def question_code(abhay):
  username = abhay.session.get('username')
  if not username:
    return HttpResponse("<script>alert('Login First');window.location.href='../loginn'</script>")
  return render(abhay, 'question_code.html')
  
def question_show(abhay):
  username = abhay.session.get('username')
  if not username:
    return HttpResponse("<script>alert('Login First');window.location.href='../loginn'</script>")
  data = Question.objects.all()
  return render(abhay, 'question_show.html', {'data': data})

def deleteD(abhay,id):
  username = abhay.session.get('username')
  if not username:
    return HttpResponse("<script>alert('Login First');window.location.href='../loginn'</script>")
  data = Question.objects.filter(id=id)
  data.delete()
  return HttpResponse("<script>alert('Question Deleted');window.location.href='../question_show'</script>")

def editQ(abhay,id):
  username = abhay.session.get('username')
  if not username:
    return HttpResponse("<script>alert('Login First');window.location.href='../loginn'</script>")
  data = Question.objects.filter(id=id)
  return render(abhay, 'editQ.html', {'data': data})

def updateQ(abhay):
  username = abhay.session.get('username')
  if not username:
    return HttpResponse("<script>alert('Login First');window.location.href='../loginn'</script>")
  if abhay.method == 'POST':
    id = abhay.POST.get('id')
    question_text = abhay.POST.get('question_text')
    option1 = abhay.POST.get('option1')
    option2 = abhay.POST.get('option2')
    option3 = abhay.POST.get('option3')
    option4 = abhay.POST.get('option4')
    correct_option = abhay.POST.get('correct_option')
    Question.objects.filter(id=id).update(question_text=question_text,option1=option1, option2=option2, option3=option3, option4=option4, correct_option=correct_option)
    return HttpResponse("<script>alert('Question Updated');window.location.href='../question_show'</script>")
  
def logoutt(abhay):
  # abhay.session.flush()  
  # logout(abhay)
  if "username" in abhay.session:
    del abhay.session["username"]
  return HttpResponse("<script>alert('Logged Out');window.location.href='../loginn'</script>") 

def deleteS(abhay,id):
  username = abhay.session.get('username')
  if not username:
    return HttpResponse("<script>alert('Login First');window.location.href='../loginn'</script>")
  data = Student.objects.filter(id=id)
  data.delete()
  return HttpResponse("<script>alert('Student Deleted');window.location.href='../studentdash'</script>") 

def editS(abhay,id):
  data = Student.objects.filter(id=id)
  return render(abhay, 'editS.html', {'data': data})

def updateS(abhay):
  if abhay.method == 'POST':
    id = abhay.POST.get('id')
    name = abhay.POST.get('name')
    roll_no = abhay.POST.get('roll_no')
    email = abhay.POST.get('email')
    mobile = abhay.POST.get('mobile')
    branch = abhay.POST.get('branch')
    question_id = abhay.POST.get('question_id')
    Student.objects.filter(id=id).update(name=name, roll=roll_no, email=email, mobile=mobile, branch=branch, question_id=question_id)
    return HttpResponse("<script>alert('Student Updated');window.location.href='../studentdash'</script>") 
  
def examtest(abhay):
  student_id = abhay.session.get('student_id')
  student_name = abhay.session.get('student_name')

  if not student_id:
    return HttpResponse("<script>alert('Please fill the form first');window.location.href='../'</script>")
  data = Question.objects.all()
  return render(abhay, 'examtest.html', {'data': data, 'student_name':student_name})

def exaplog(abhay):
  if "student_id" in abhay.session:
    del abhay.session["student_id"]
    return HttpResponse("<script>alert('Please fill the form first');window.location.href='../'</script>")


# def submit(abhay):
#   if abhay.method == 'POST':
#     # id = abhay.POST.get('id')
#     # key = f"answer_{id}"
#     # answer = abhay.POST.get(key)
#     data = Question.objects.all()
#     for q in data:
#       key = f"answer_{q.id}"
#       selected_option = abhay.POST.get(key)
#       if selected_option:
#         return HttpResponse(f"{q.question_text},{selected_option}")
#     return HttpResponse(f"{selected_option}")
  



def submit(request):
    if request.method == 'POST':
        student_id = request.session.get("student_id")
        if not student_id:
            return HttpResponse("<script>alert('Please fill the form first');window.location.href='../'</script>")

        student = Student.objects.get(id=student_id)  # session se student fetch

        data = Question.objects.all()
        total_questions = data.count()
        attempted = 0
        not_attempted = 0
        obtained_marks = 0
        results = []

        for q in data:
            key = f"answer_{q.id}"
            selected_option = request.POST.get(key)
            
            if selected_option:
                attempted += 1
                selected_option = int(selected_option)
                if selected_option == q.correct_option:
                    obtained_marks += 1
                results.append(f"{q.question_text} - Selected Option: {selected_option}")
            else:
                not_attempted += 1
                results.append(f"{q.question_text} - Not answered")

        
        student.total_questions = total_questions
        student.obtained_marks = obtained_marks
        student.not_attempted = not_attempted
        student.save()

        

        # return HttpResponse(summary + "<br>".join(results))
        return redirect('../result')

def result(abhay):
    student_id = abhay.session.get("student_id")
    if not student_id:
        return HttpResponse("<script>alert('Please login first');window.location.href='../'</script>")

    student = get_object_or_404(Student, id=student_id)
    questions = Question.objects.all()

    results = []
    for q in questions:
        key = f"answer_{q.id}"
        selected_option = abhay.POST.get(key)
        results.append({
            'question_text': q.question_text,
            'selected_option': int(selected_option) if selected_option else None,
            'correct_option': q.correct_option
        })

    context = {
        'student_name': student.name,
        'total_questions': student.total_questions,
        'attempted': student.total_questions - student.not_attempted,
        'not_attempted': student.not_attempted,
        'obtained_marks': student.obtained_marks,
        'results': results
    }
    return render(abhay, 'result.html', context)

def resultdash(abhay,id):
  data = Student.objects.filter(id=id)
  return render(abhay, 'resultdash.html', {'data': data})

def setcode(abhay):
  username = abhay.session.get('username')
  if not username:
    return HttpResponse("<script>alert('Login First');window.location.href='../loginn'</script>") 
  if abhay.method == 'POST':
    code = abhay.POST.get('code')
    Examcode.objects.create(code=code)
    return HttpResponse("<script>alert('Exam code Added');window.location.href='../examcode'</script>")


def examcode(abhay):
  username = abhay.session.get('username')
  if not username:
    return HttpResponse("<script>alert('Login First');window.location.href='../loginn'</script>") 
  data = Examcode.objects.all()
  return render(abhay, 'examcode.html', {'data': data})

def deleteExam(abhay,id):
  username = abhay.session.get('username')
  if not username:
    return HttpResponse("<script>alert('Login First');window.location.href='../loginn'</script>") 
  data = Examcode.objects.filter(id=id)
  data.delete()
  return HttpResponse("<script>alert('Exam code Deleted');window.location.href='../examcode'</script>")