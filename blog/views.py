from django.shortcuts import render
from blog.models import Coffe, About, Gallery, Services, Coment, Contact
# Create your views here.
def index(request):
    title='home'
    coffe=Coffe.objects.all()
    about=About.objects.all().first()
    gallery=Gallery.objects.all()
    services=Services.objects.all()
    testimonial=Coment.objects.all().first()
    contact=Contact.objects.all().first()
    malumotlar={
        'title':title,
        'coffe':coffe,
        'about':about,
        'gallery':gallery,
        'services':services,
        'testimonial':testimonial,
        'contact':contact
    }
    return render(request, 'index.html',context=malumotlar)
def about(request):
    title='about'
    about = About.objects.all().first()
    malumotlar={
        'title':title,
        'about':about
    }
    return render(request, 'about.html',context=malumotlar)
def contact(request):
    title='contact'
    contact = Contact.objects.all().first()
    malumotlar={
        'title':title,
        'contact':contact
    }
    return render(request, 'contact.html',context=malumotlar)
def services(request):
    title='services'
    services = Services.objects.all()
    malumotlar={
        'title':title,
        'services':services
    }
    return render(request, 'services.html',context=malumotlar)
def gallery(request):
    title='gallery'
    gallery = Gallery.objects.all()
    malumotlar={
        'title':title,
        'gallery':gallery
    }
    return render(request, 'gallery.html',context=malumotlar)