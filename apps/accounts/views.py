from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect
from django.urls import reverse_lazy


class CustomLoginView(LoginView):
    """
    Представление для входа в систему.
    """
    template_name = 'accounts/login.html'
    redirect_authenticated_user = True


class CustomLogoutView(LogoutView):
    """
    Представление для выхода из системы.
    """
    next_page = reverse_lazy('accounts:login')



