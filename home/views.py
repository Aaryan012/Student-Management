from django.shortcuts import render,redirect
from django.http import HttpResponse
from home.models import *
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required

# Create your views here.
@login_required(login_url='/login/')
def home(request):
    if request.GET.get('search'):
        querystd=Student.objects.all().filter(name__icontains=request.GET.get('search'))
        context={'student_details':querystd}
        return render(request,"home/findstd.html",context)
    elif request.method =='POST':
        data=request.POST
        std_name=data.get("name")
        std_id=data.get("std_id")
        std_address=data.get("address")
        dob=data.get("dob")
        img=request.FILES.get('std_img')

        Student.objects.create(
            std_id=std_id,
            name=std_name,
            address=std_address,
            dob=dob,
            std_img=img
            )
        return redirect("/Student/")
    return render(request,"home/index.html")
    
@login_required(login_url='/login/')
def findstd(request):
    queryall=Student.objects.all()
    if request.GET.get('search'):
        queryall=queryall.filter(name__icontains=request.GET.get('search'))
    context={'student_details':queryall}
    return render(request,"home/findstd.html",context)

@login_required(login_url='/login/')
def delete_std(request,id):
    Student.objects.get(std_id=id).delete()
    return redirect("/Student/")

@login_required(login_url='/login/')
def update_std(request,id):
    query_set=Student.objects.get(std_id=id)
    if request.method=='POST':
        data=request.POST
        sname=data.get("name")
        sid=data.get("std_id")
        s_address=data.get("address")
        sdob=data.get("dob")
        if data.get("std_img"):
            img=data.get('std_img')
        else:
            img=query_set.std_img
            query_set.std_id=sid
            query_set.name=sname
            query_set.address=s_address
            query_set.dob=sdob
            query_set.std_img=img
        query_set.save()
        return redirect("/Student/")       
    context={'query_set':query_set}
    return render(request,'home/update.html',context)

def login_page(request):
    if request.method=='POST':
        data=request.POST
        username=data.get('username')
        password=data.get('password')
        if not User.objects.filter(username=username).exists():
            messages.error(request,"invalid username")
            return redirect('/login/')        
        user = authenticate(request,username=username,password=password)
        if user is None:
            messages.error(request,"Invalid password")
            return redirect('/login/')
        else:
            login(request,user)
            return redirect("/Student/")
    return render(request,'home/login.html')


def register(request):
    if request.method=='POST':
        data=request.POST
        username=data.get('username')
        pass1=data.get('password')
        pass2=data.get('repassword')
        user = User.objects.filter(username=username)
        if user.exists():
            messages.info(request,'Username already taken.')
            return redirect('/register/')
        if pass1!=pass2:
            alertmsg="Password Incorrect."
            messages.info(request,alertmsg)
        else:
            user=User.objects.create(
                username=username,
            )
            user.set_password(pass1)
            user.save()
            messages.info (request,"Account created successfully.")
            return redirect("/login/")
                
    return render(request,'home/register.html')

def logout_user(request):
    logout(request)
    return redirect ("/login")