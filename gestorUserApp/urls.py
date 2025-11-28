from django.urls import path
# Importamos las nuevas vistas
from .views import SignUpView, UserListView, UserUpdateView, UserDeleteView, AdminCreateUserView

urlpatterns = [
    # --- TU CÓDIGO ORIGINAL ---
    path("signup/", SignUpView.as_view(), name="signup"),

    # --- LO NUEVO ---
    path('', UserListView.as_view(), name='lista_User'),
    path('usuarios/editar/<int:pk>/', UserUpdateView.as_view(), name='editar_User'),
    path('usuarios/eliminar/<int:pk>/', UserDeleteView.as_view(), name='eliminar_User'),
    path('admin/crear-usuario/', AdminCreateUserView.as_view(), name='admin_crear_usuario'),
]