from django.shortcuts import render
from .models import *
from django.core.paginator import Paginator



# Create your views here.

def index(request):
    resu = home.objects.all()
    about_info = about.objects.all()
    skill_info = Skill.objects.all()
    lang_info = Language.objects.all()
    experience_info = Experience.objects.all()
    project_info = Projects.objects.all()

    paginator=Paginator(project_info, 6)
    page_number=request.GET.get('page')
    project_info=paginator.get_page(page_number)

    footer_info = Footer.objects.all()
    

    content = {
        'resu': resu,
        'about_info': about_info,
        'skill_info': skill_info,
        'lang_info': lang_info,
        'experience_info': experience_info,
        'project_info': project_info,
        'footer_info': footer_info,

        }
    
    return render(request, "index.html", content)


def contact(request):
    if request.method=="POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        print(name, email, subject, message)

    return render(request, "index.html")

