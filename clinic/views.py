from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Service, Testimonial, Appointment, BlogPost, FAQ
from .forms import AppointmentForm


def home(request):
    services = Service.objects.filter(is_active=True)[:8]
    testimonials = Testimonial.objects.filter(is_approved=True)[:6]
    faqs = FAQ.objects.filter(is_active=True)[:6]
    form = AppointmentForm()
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Appointment booked! We will contact you shortly.')
            return redirect('home')
    return render(request, 'clinic/home.html', {
        'services': services,
        'testimonials': testimonials,
        'faqs': faqs,
        'form': form,
    })


def about(request):
    return render(request, 'clinic/about.html')


def services(request):
    all_services = Service.objects.filter(is_active=True)
    return render(request, 'clinic/services.html', {'services': all_services})


def service_detail(request, slug):
    service = get_object_or_404(Service, slug=slug, is_active=True)
    other_services = Service.objects.filter(is_active=True).exclude(slug=slug)[:4]
    return render(request, 'clinic/service_detail.html', {
        'service': service,
        'other_services': other_services
    })


def testimonials(request):
    all_testimonials = Testimonial.objects.filter(is_approved=True)
    return render(request, 'clinic/testimonials.html', {'testimonials': all_testimonials})


def blog(request):
    posts = BlogPost.objects.filter(is_published=True)
    return render(request, 'clinic/blog.html', {'posts': posts})


def blog_detail(request, slug):
    post = get_object_or_404(BlogPost, slug=slug, is_published=True)
    recent = BlogPost.objects.filter(is_published=True).exclude(slug=slug)[:3]
    return render(request, 'clinic/blog_detail.html', {'post': post, 'recent': recent})


def appointment(request):
    form = AppointmentForm()
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your appointment has been booked! We will call you to confirm.')
            return redirect('appointment')
    return render(request, 'clinic/appointment.html', {'form': form})


def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        messages.success(request, f"Thank you {name}! We received your message and will respond soon.")
        return redirect('contact')
    return render(request, 'clinic/contact.html')
