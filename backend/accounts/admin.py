from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django import forms
from django.urls import reverse
from django.utils.html import format_html
from .models import User


class CEIPasswordChangeForm(forms.Form):
    """
    Form para alterar apenas a senha CEI
    """
    cei_cpf = forms.CharField(
        label='CPF (CEI)',
        max_length=14,
        required=True,
        help_text='CPF usado para acessar o CEI'
    )
    cei_password = forms.CharField(
        label='Nova Senha CEI',
        required=True,
        widget=forms.PasswordInput,
        help_text='Será criptografada automaticamente'
    )
    cei_password_confirm = forms.CharField(
        label='Confirme a Senha CEI',
        required=True,
        widget=forms.PasswordInput
    )
    
    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('cei_password')
        confirm = cleaned_data.get('cei_password_confirm')
        
        if password and confirm and password != confirm:
            raise forms.ValidationError('As senhas não coincidem')
        
        return cleaned_data


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ['username', 'email', 'balance', 'has_cei_configured', 'is_staff']
    readonly_fields = ['cei_password_status', 'cei_password_link']
    
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Saldo', {'fields': ('balance',)}),
        ('CEI - Sincronização', {
            'fields': ('cei_cpf', 'cei_password_link', 'cei_password_status'),
            'description': 'Configure o CPF e senha do CEI para sincronização automática de transações.'
        }),
    )
    
    def has_cei_configured(self, obj):
        """Indica se o usuário tem credenciais CEI configuradas"""
        return bool(obj.cei_cpf and obj.cei_password)
    has_cei_configured.boolean = True
    has_cei_configured.short_description = 'CEI Configurado'
    
    def cei_password_status(self, obj):
        """Mostra status da senha CEI"""
        if obj.cei_password:
            return '✅ Senha configurada (criptografada)'
        return '❌ Senha não configurada'
    cei_password_status.short_description = 'Status da Senha CEI'
    
    def cei_password_link(self, obj):
        """Link para formulário de alteração de senha CEI"""
        if obj.pk:
            url = reverse('admin:auth_user_cei_password_change', args=[obj.pk])
            if obj.cei_password:
                return format_html(
                    '<a class="button" href="{}">Alterar Senha CEI</a>',
                    url
                )
            else:
                return format_html(
                    '<a class="button" href="{}">Configurar Senha CEI</a>',
                    url
                )
        return '-'
    cei_password_link.short_description = 'Senha CEI'
    
    def get_urls(self):
        """Adiciona URL customizada para alteração de senha CEI"""
        from django.urls import path
        urls = super().get_urls()
        custom_urls = [
            path(
                '<int:user_id>/cei-password/',
                self.admin_site.admin_view(self.cei_password_change),
                name='auth_user_cei_password_change',
            ),
        ]
        return custom_urls + urls
    
    def cei_password_change(self, request, user_id):
        """View para alterar senha CEI"""
        from django.shortcuts import render, redirect
        from django.contrib import messages
        from cryptography.fernet import Fernet
        from django.conf import settings
        
        user = User.objects.get(pk=user_id)
        
        if request.method == 'POST':
            form = CEIPasswordChangeForm(request.POST)
            if form.is_valid():
                # Criptografa e salva
                cei_cpf = form.cleaned_data['cei_cpf']
                cei_password = form.cleaned_data['cei_password']
                
                key = settings.CEI_ENCRYPTION_KEY.encode()
                cipher = Fernet(key)
                encrypted_password = cipher.encrypt(cei_password.encode()).decode()
                
                user.cei_cpf = cei_cpf
                user.cei_password = encrypted_password
                user.save()
                
                messages.success(request, f'Senha CEI do usuário {user.username} alterada com sucesso!')
                return redirect('admin:accounts_user_change', user_id)
        else:
            # Preenche CPF se já existir
            initial = {}
            if user.cei_cpf:
                initial['cei_cpf'] = user.cei_cpf
            form = CEIPasswordChangeForm(initial=initial)
        
        context = {
            'form': form,
            'user': user,
            'opts': self.model._meta,
            'title': f'Alterar Senha CEI: {user.username}',
            'has_view_permission': True,
        }
        
        return render(request, 'admin/accounts/cei_password_change.html', context)
