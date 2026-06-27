from django.contrib import admin
from django.urls import path, include
from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['GET'])
def api_root(request):
    return Response({
        "message": "Selamat datang di REST API Sistem Informasi Donasi Kemanusiaan",
        "versi": "1.0.0",
        "endpoints": {
            "donatur": "/api/donatur/",
            "kategori_donasi": "/api/kategori-donasi/",
            "donasi": "/api/donasi/",
            "penerima": "/api/penerima/",
            "distribusi": "/api/distribusi/",
        }
    })

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('donasi.urls')),
    path('', api_root),
]
