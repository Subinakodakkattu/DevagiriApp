from django.shortcuts import render,redirect
from django.views import View
from django.http import HttpResponse
from leeds.models import Student

# Create your views here.
def homepview(request):
    return render(request,"homep.html")

class Homepview(View):
    def get(self,request):
        return render(request,"homep.html")
    
class studentlistokview(View):
    def get(self,request,*args,**kwargs):
        student_qs=Student.objects.all()
        
        return render(request,"studentlist2.html",{"data":student_qs})
    
class addstudentview(View):
    def get(self,request,*args,**kwargs):
        
        return render(request,"addstudent.html")
    
    def post(self,request):
        name=request.POST.get('name')
        age=request.POST.get('age')
        batch=request.POST.get('batch')
        place=request.POST.get('place')
        Student.objects.create(name=name,age=age,batch=batch,place=place)
        return redirect('slistok')
    

class editstudentview(View):
    def get(self,request,**kwargs):
        student_id=kwargs.get('sid')
        student_obj=Student.objects.get(id=student_id)
        return render(request,"editstu.html",{"student":student_obj})
    def post(self,request,**kwargs):
        name=request.POST.get('name')
        age=request.POST.get('age')
        batch=request.POST.get('batch')
        place=request.POST.get('place')
        student_obj=Student.objects.get(id=kwargs.get('sid'))
        student_obj.name=name
        student_obj.age=age
        student_obj.batch=batch
        student_obj.place=place
        student_obj.save()
        return redirect('slistok')

class deletestudentview(View):
    def get(self,request,*args,**kwargs):
        student_id=kwargs.get('sid')
        Student.objects.get(id=student_id).delete()
        return redirect('slistok')
    

class DashboardView(View):
    def get(self, request):
        total_students = Student.objects.count()
        return render(request, "dashboard.html", {
            "total_students": total_students
        })



