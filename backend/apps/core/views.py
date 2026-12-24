from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response


@api_view(['GET'])
def health_check(request):
    """
    Endpoint para verificar a saúde da aplicação.
    Retorna um status 200 OK se a aplicação estiver funcionando corretamente.
    """
    return Response({"status": "ok"}, status=200)