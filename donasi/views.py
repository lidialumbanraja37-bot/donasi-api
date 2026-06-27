from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Sum, Count
from .models import Donatur, KategoriDonasi, Donasi, PenerimaDonasi, Distribusi
from .serializers import (
    DonaturSerializer, KategoriDonasiSerializer,
    DonasiSerializer, DonasiDetailSerializer,
    PenerimaDonasiSerializer,
    DistribusiSerializer, DistribusiDetailSerializer,
)


class DonaturViewSet(viewsets.ModelViewSet):
    """
    ViewSet untuk manajemen data Donatur.
    Menyediakan operasi CRUD lengkap.
    """
    queryset = Donatur.objects.all()
    serializer_class = DonaturSerializer

    @action(detail=True, methods=['get'])
    def riwayat_donasi(self, request, pk=None):
        """Mendapatkan riwayat donasi dari seorang donatur."""
        donatur = self.get_object()
        donasi = donatur.donasi.all()
        serializer = DonasiSerializer(donasi, many=True)
        return Response({
            'donatur': DonaturSerializer(donatur).data,
            'total_donasi': donasi.count(),
            'riwayat': serializer.data
        })


class KategoriDonasiViewSet(viewsets.ModelViewSet):
    """
    ViewSet untuk manajemen Kategori Donasi.
    """
    queryset = KategoriDonasi.objects.all()
    serializer_class = KategoriDonasiSerializer


class DonasiViewSet(viewsets.ModelViewSet):
    """
    ViewSet untuk manajemen Donasi.
    Mendukung filter berdasarkan status dan jenis donasi.
    """
    queryset = Donasi.objects.select_related('donatur', 'kategori').all()

    def get_serializer_class(self):
        if self.action in ['retrieve']:
            return DonasiDetailSerializer
        return DonasiSerializer

    def get_queryset(self):
        queryset = Donasi.objects.select_related('donatur', 'kategori').all()
        status_filter = self.request.query_params.get('status')
        jenis = self.request.query_params.get('jenis')
        if status_filter:
            queryset = queryset.filter(status=status_filter)
        if jenis:
            queryset = queryset.filter(jenis_donasi=jenis)
        return queryset

    @action(detail=False, methods=['get'])
    def rekap(self, request):
        """Rekap total donasi uang dan jumlah donasi barang."""
        total_uang = Donasi.objects.filter(
            jenis_donasi='uang', status='diverifikasi'
        ).aggregate(total=Sum('jumlah_uang'))['total'] or 0
        total_barang = Donasi.objects.filter(jenis_donasi='barang').count()
        per_status = Donasi.objects.values('status').annotate(jumlah=Count('id'))
        return Response({
            'total_donasi_uang_terverifikasi': total_uang,
            'total_donasi_barang': total_barang,
            'per_status': list(per_status),
        })


class PenerimaDonasiViewSet(viewsets.ModelViewSet):
    """
    ViewSet untuk manajemen Penerima Donasi.
    """
    queryset = PenerimaDonasi.objects.all()
    serializer_class = PenerimaDonasiSerializer

    def get_queryset(self):
        queryset = PenerimaDonasi.objects.all()
        status_filter = self.request.query_params.get('status')
        if status_filter:
            queryset = queryset.filter(status=status_filter)
        return queryset

    @action(detail=True, methods=['get'])
    def riwayat_distribusi(self, request, pk=None):
        """Mendapatkan riwayat distribusi yang diterima oleh penerima."""
        penerima = self.get_object()
        distribusi = penerima.distribusi.select_related('donasi').all()
        serializer = DistribusiSerializer(distribusi, many=True)
        return Response({
            'penerima': PenerimaDonasiSerializer(penerima).data,
            'total_distribusi': distribusi.count(),
            'riwayat': serializer.data
        })


class DistribusiViewSet(viewsets.ModelViewSet):
    """
    ViewSet untuk manajemen Distribusi Donasi kepada Penerima.
    """
    queryset = Distribusi.objects.select_related('donasi', 'penerima').all()

    def get_serializer_class(self):
        if self.action in ['retrieve']:
            return DistribusiDetailSerializer
        return DistribusiSerializer

    def get_queryset(self):
        queryset = Distribusi.objects.select_related('donasi', 'penerima').all()
        status_filter = self.request.query_params.get('status')
        tanggal = self.request.query_params.get('tanggal')
        if status_filter:
            queryset = queryset.filter(status=status_filter)
        if tanggal:
            queryset = queryset.filter(tanggal_distribusi=tanggal)
        return queryset

    @action(detail=False, methods=['get'])
    def rekap(self, request):
        """Rekap distribusi per status."""
        per_status = Distribusi.objects.values('status').annotate(jumlah=Count('id'))
        total_selesai = Distribusi.objects.filter(status='selesai').count()
        return Response({
            'total_distribusi_selesai': total_selesai,
            'per_status': list(per_status),
        })
