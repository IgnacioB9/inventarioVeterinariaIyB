from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView, UpdateView, DeleteView
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.contrib import messages
from django.contrib.auth.models import User

from .forms import SignUpForm, UserUpdateForm
from .models import Usuario


class SignUpView(CreateView):
    form_class = SignUpForm
    template_name = "registration/signup.html"
    success_url = reverse_lazy("login")


@login_required
def Panel_Admin(request):
    return render(request, "base.html")

def home(request):
    return render(request, 'home.html')

class SuperUserRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_superuser


class UserListView(LoginRequiredMixin, SuperUserRequiredMixin, ListView):
    model = User
    template_name = 'gestorUserApp/lista_User.html'
    context_object_name = 'users'
    ordering = ['-date_joined']


class UserUpdateView(LoginRequiredMixin, SuperUserRequiredMixin, SuccessMessageMixin, UpdateView):
    model = User
    form_class = UserUpdateForm
    template_name = 'gestorUserApp/form_User.html'
    success_url = reverse_lazy('lista_User')
    success_message = "Usuario actualizado correctamente."


class UserDeleteView(LoginRequiredMixin, SuperUserRequiredMixin, DeleteView):
    model = User
    template_name = 'gestorUserApp/eliminar_User.html'
    success_url = reverse_lazy('lista_User')

    def form_valid(self, form):
        user_to_delete = self.get_object()

        # No dejar que alguien se borre a sí mismo
        if user_to_delete.id == self.request.user.id:
            messages.error(self.request, "No puedes eliminar tu propia cuenta.")
            return render(self.request, self.template_name, {'object': user_to_delete})

        messages.success(self.request, "Usuario eliminado correctamente.")
        return super().form_valid(form)
    
class AdminCreateUserView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    model = User
    form_class = SignUpForm
    template_name = 'gestorUserApp/register_User.html'
    success_url = reverse_lazy('lista_User')

    def test_func(self):
        return self.request.user.is_superuser

