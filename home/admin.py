from django.contrib import admin
from .models import *   
# Register your models here.


class homeAdmin(admin.ModelAdmin):
    list_display = ('language', 'description')

admin.site.register(home, homeAdmin)

class aboutAdmin(admin.ModelAdmin):
    list_display = ('lang_name', 'complete_projects', 'experience_years', 'happy_clients')

admin.site.register(about, aboutAdmin)


class SkillAdmin(admin.ModelAdmin):
    list_display = ('skill_name', 'skill_icon', 'skill_des')

admin.site.register(Skill, SkillAdmin)


class LanguageAdmin(admin.ModelAdmin):
    list_display = ('lang_name', 'lang_icon', 'lang_width')

admin.site.register(Language, LanguageAdmin)


class ExperienceAdmin(admin.ModelAdmin):
    list_display = ('job_title', 'company_name', 'job_des', 'job_lang', 'experience_date')

admin.site.register(Experience, ExperienceAdmin)


class ProjectsAdmin(admin.ModelAdmin):
    list_display = ('project_name', 'project_des', 'project_image', 'project_link', 'project_lang')

admin.site.register(Projects, ProjectsAdmin)

class ContectAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'message')

admin.site.register(Contact, ContectAdmin)


class FooterAdmin(admin.ModelAdmin):
    list_display = ('footer_copyright',)

admin.site.register(Footer, FooterAdmin)