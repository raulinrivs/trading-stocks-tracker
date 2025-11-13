from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from cryptography.fernet import Fernet
from django.conf import settings
from .models import User


class CEICredentialsView(APIView):
    """
    View para gerenciar credenciais do CEI do usuário
    """
    permission_classes = [IsAuthenticated]

    def get_cipher(self):
        """Retorna cipher para criptografia/descriptografia"""
        key = settings.CEI_ENCRYPTION_KEY.encode()
        return Fernet(key)

    def get(self, request):
        """Retorna se o usuário tem credenciais CEI configuradas"""
        user = request.user
        has_credentials = bool(user.cei_cpf and user.cei_password)
        
        return Response({
            'has_credentials': has_credentials,
            'cei_cpf': user.cei_cpf if has_credentials else None,
        })

    def post(self, request):
        """Salva ou atualiza credenciais do CEI"""
        cei_cpf = request.data.get('cei_cpf', '').strip()
        cei_password = request.data.get('cei_password', '').strip()

        if not cei_cpf or not cei_password:
            return Response(
                {'error': 'CPF e senha são obrigatórios'},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Remove formatação do CPF (mantém apenas números)
        cei_cpf = ''.join(filter(str.isdigit, cei_cpf))
        
        if len(cei_cpf) != 11:
            return Response(
                {'error': 'CPF inválido'},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Criptografa a senha
        cipher = self.get_cipher()
        encrypted_password = cipher.encrypt(cei_password.encode()).decode()

        # Atualiza o usuário
        user = request.user
        user.cei_cpf = cei_cpf
        user.cei_password = encrypted_password
        user.save()

        return Response({
            'message': 'Credenciais CEI salvas com sucesso',
            'cei_cpf': cei_cpf,
        })

    def delete(self, request):
        """Remove credenciais do CEI"""
        user = request.user
        user.cei_cpf = None
        user.cei_password = None
        user.save()

        return Response({
            'message': 'Credenciais CEI removidas com sucesso'
        })
