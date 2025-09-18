from django.db import models


# Create your models here.


class home(models.Model):
    language = models.CharField(max_length=100)
    description = models.TextField(max_length=700)


    def __str__(self):

        return self.language

class about(models.Model):
    lang_name = models.CharField(max_length=100)
    complete_projects = models.IntegerField()
    experience_years = models.IntegerField()
    happy_clients = models.IntegerField()
    

    def __str__(self):
        return self.lang_name    
    
class Skill(models.Model):
    skill_name = models.CharField(max_length=100)
    skill_icon = models.CharField(max_length=100)
    skill_des = models.TextField(max_length=300)


    def __str__(self):
        return self.skill_name
    
class Language(models.Model):
    lang_name = models.CharField(max_length=100)
    lang_icon = models.CharField(max_length=50)
    lang_width = models.CharField(max_length=100)

    def __str__(self):
        return self.lang_name
    
class Experience(models.Model):
    job_title = models.CharField(max_length=200)
    company_name = models.CharField(max_length=300)
    job_des = models.TextField()
    job_lang = models.CharField(max_length=500)
    experience_date = models.CharField(max_length=500)

    def __str__(self):
        return self.job_title

class Projects(models.Model):
    project_name = models.CharField(max_length=100)
    project_des = models.TextField()
    project_image = models.ImageField(upload_to='projects/')
    project_link = models.URLField(max_length=200)
    project_lang = models.CharField(max_length=200)


    def __str__(self):
        return self.project_name
    

class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(max_length=100)
    subject = models.CharField(max_length=200)
    message = models.TextField()

    def __str__(self):
        return self.name
    

class Footer(models.Model):
    footer_copyright = models.CharField(max_length=200)


    def __str__(self):
        return self.footer_copyright 