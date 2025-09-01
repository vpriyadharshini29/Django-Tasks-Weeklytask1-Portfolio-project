from django.urls import path
from .views import ProjectListView, ProjectDetailView, project_create, contact_view
from django.contrib.auth import views as auth_views
from .views import CustomLogoutView
urlpatterns = [
    path("", ProjectListView.as_view(), name="project_list"),
    path("project/<int:pk>/", ProjectDetailView.as_view(), name="project_detail"),
    path("project/new/", project_create, name="project_create"),
    path("contact/", contact_view, name="contact"),
    path("login/", auth_views.LoginView.as_view(template_name="portfolio/login.html"), name="login"),
   
     path("logout/", CustomLogoutView.as_view(), name="logout"),
]
