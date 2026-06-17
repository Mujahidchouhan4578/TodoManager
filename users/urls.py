from django.urls import path,include
from users import views as users_views
from django.contrib.auth import views as auth_views
urlpatterns = [
    path("register/",users_views.register,name="register"), # this is function based view mean in view there actually a function name register where the logic is
    path("login/",auth_views.LoginView.as_view(template_name="login.html"),name="login"), # class base view mean already a class we have we are using it only
    path("logout/",auth_views.LogoutView.as_view(template_name="logout.html"),name="logout") 

]