from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    DonaturViewSet,
    KategoriDonasiViewSet,
    DonasiViewSet,
    PenerimaDonasiViewSet,
    DistribusiViewSet,
)

router = DefaultRouter()
router.register(r'donatur', DonaturViewSet, basename='donatur')
router.register(r'kategori-donasi', KategoriDonasiViewSet, basename='kategori-donasi')
router.register(r'donasi', DonasiViewSet, basename='donasi')
router.register(r'penerima', PenerimaDonasiViewSet, basename='penerima')
router.register(r'distribusi', DistribusiViewSet, basename='distribusi')

urlpatterns = [
    path('', include(router.urls)),
]
