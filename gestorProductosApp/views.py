# gestorProductos/views.py
from django.shortcuts import render , redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib.messages.views import SuccessMessageMixin
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from .models import Producto, Categoria
from .forms import ProductoForm, CategoriaForm


class ProductoListView(LoginRequiredMixin, ListView):
    model = Producto
    template_name = 'gestorProductosApp/lista_productos.html'
    context_object_name = 'productos'

    def get_queryset(self):
        user = self.request.user
        if user.is_superuser:
            # Admin ve todos los productos
            return Producto.objects.all()
        else:
            # Usuario normal solo ve los productos que él creó
            return Producto.objects.filter(creado_por=user)

class ProductoCreateView(SuccessMessageMixin, CreateView):
    model = Producto
    form_class = ProductoForm
    template_name = 'gestorProductosApp/form_producto.html'
    success_url = reverse_lazy('lista_productos')
    success_message = "Producto '%(nombre)s' creado exitosamente."
    
    def form_valid(self, form):
        form.instance.creado_por = self.request.user
        return super().form_valid(form)

class ProductoUpdateView(SuccessMessageMixin, UpdateView):
    model = Producto
    form_class = ProductoForm
    template_name = 'gestorProductosApp/form_producto.html'
    success_url = reverse_lazy('lista_productos')
    success_message = "Producto actualizado correctamente."

class ProductoDeleteView(DeleteView):
    model = Producto
    template_name = 'gestorProductosApp/producto_eliminado.html'
    success_url = reverse_lazy('lista_productos')
    
    def dispatch(self, request, *args, **kwargs):
        # Solo superusuario puede eliminar
        if not request.user.is_superuser:
            messages.error(request, "Solo el administrador puede eliminar productos.")
            return redirect('lista_productos')
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        messages.success(self.request, "El producto fue eliminado correctamente.")
        return super().form_valid(form)

# --- VISTAS DE CATEGORÍAS ---

class CategoriaListView(ListView):
    model = Categoria
    template_name = 'gestorProductosApp/lista_categoria.html'
    context_object_name = 'categorias'
    
    
class CategoriaCreateView(SuccessMessageMixin, CreateView):
    model = Categoria
    form_class = CategoriaForm
    template_name = 'gestorProductosApp/form_categoria.html'
    success_url = reverse_lazy('lista_categorias')
    success_message = "Categoría creada exitosamente."
    

class CategoriaUpdateView(SuccessMessageMixin, UpdateView):
    model = Categoria
    form_class = CategoriaForm
    template_name = 'gestorProductosApp/form_categoria.html'
    success_url = reverse_lazy('lista_categorias')
    success_message = "Categoría actualizada correctamente."
    

class CategoriaDeleteView(DeleteView):
    model = Categoria
    template_name = 'gestorProductosApp/producto_eliminado.html' # Podemos reusar el template de confirmación
    success_url = reverse_lazy('lista_categorias')

    def form_valid(self, form):
        messages.success(self.request, "Categoría eliminada.")
        return super().form_valid(form)