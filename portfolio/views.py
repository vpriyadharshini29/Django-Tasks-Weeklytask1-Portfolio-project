from django.contrib import messages
from django.views.generic import ListView, DetailView, CreateView
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.urls import reverse_lazy
from .models import Project
from .forms import ProjectForm, ContactForm

class ProjectListView(ListView):
    model = Project
    template_name = "portfolio/project_list.html"
    context_object_name = "projects"

class ProjectDetailView(DetailView):
    model = Project
    template_name = "portfolio/project_detail.html"

@login_required
def project_create(request):
    if request.method == "POST":
        form = ProjectForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("project_list")
    else:
        form = ProjectForm()
    return render(request, "portfolio/project_form.html", {"form": form})

def contact_view(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Your message has been sent successfully!")
            return redirect("contact")
    else:
        form = ContactForm()
    return render(request, "portfolio/contact.html", {"form": form})


from django.contrib.auth.views import LogoutView

class CustomLogoutView(LogoutView):
    next_page = "project_list"

    # Allow GET to behave like POST
    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)
