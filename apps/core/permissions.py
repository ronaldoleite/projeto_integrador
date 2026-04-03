from functools import wraps
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.shortcuts import redirect
from django.contrib.auth.mixins import LoginRequiredMixin


def admin_required(view_func):
    @login_required
    @wraps(view_func)
    def _wrapped(request, *args, **kwargs):
        if not getattr(request.user, 'is_admin_area', lambda: False)():
            messages.error(request, 'Você não tem permissão para acessar esta área.')
            return redirect('site:home')
        return view_func(request, *args, **kwargs)
    return _wrapped


class AdminRequiredMixin(LoginRequiredMixin):
    def dispatch(self, request, *args, **kwargs):
        if not getattr(request.user, 'is_admin_area', lambda: False)():
            raise PermissionDenied('Acesso restrito à área administrativa.')
        return super().dispatch(request, *args, **kwargs)
