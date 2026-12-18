"""
URL configuration for core project.
"""
from django.contrib import admin
from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView

# Importamos todas las vistas necesarias desde api.views
from api.views import (
    CustomTokenObtainPairView,
    RegistroUsuarioView,
    ListaUsuariosView,
    ListaVentasView,
    ListaPagosView,
    IAVistaPreviaView,
    IADescargarExcelView,
    AIChatPublicoView,
    # Para movil y web inicio de sesion
    GoogleLoginView,
    FacebookLoginView,
    # ---------------------------------------------
    BuscarLocalView,
    PerfilUsuarioView,
    RegistrarEventoView,
    ListaDJsView,
    MobileLoginView,
    ListaPaquetesView,
)

urlpatterns = [
    path('admin/', admin.site.urls),

    # Ruta para el Login (JWT + Roles)
    path('api/login/', CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),

    # Ruta para refrescar el token de acceso
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # Ruta para procesar el registro desde tu formulario
    path('api/registro/', RegistroUsuarioView.as_view(), name='registro_usuario'),

    # Rutas para la Gestión de Usuarios
    path('api/usuarios/', ListaUsuariosView.as_view(), name='lista_usuarios'),
    path('api/usuarios/<int:pk>/', ListaUsuariosView.as_view(), name='detalle_usuario'),

    # Dashboard / Reportes / IA
    path('api/ventas/', ListaVentasView.as_view(), name='lista_ventas'),
    path('api/pagos/', ListaPagosView.as_view(), name='lista_pagos'),
    path('api/reportes/ia-vista-previa/', IAVistaPreviaView.as_view(), name='ia_vista_previa'),
    path('api/reportes/ia-descargar-excel/', IADescargarExcelView.as_view(), name='ia_descargar_excel'),
    path('api/chat-publico/', AIChatPublicoView.as_view(), name='chat_publico'),

    # Auth Social (Google y Facebook)
    path('api/auth/google/', GoogleLoginView.as_view(), name='google_login'),
    path('api/auth/facebook/', FacebookLoginView.as_view(), name='facebook_login'),

    # Catálogo y Operaciones
    path('api/locales/buscar/', BuscarLocalView.as_view(), name='buscar_locales'),
    path('api/eventos/registrar/', RegistrarEventoView.as_view(), name='registrar_evento'),
    path('api/perfil/', PerfilUsuarioView.as_view(), name='perfil_usuario'),
    path('api/djs/', ListaDJsView.as_view(), name='lista_djs'),
    path('api/paquetes/', ListaPaquetesView.as_view(), name='lista_paquetes'),

    # Movil
    path('api/mobile/login/', MobileLoginView.as_view(), name='mobile_login'),
]