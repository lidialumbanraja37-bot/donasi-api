from django.contrib import admin
from .models import Donatur, KategoriDonasi, Donasi, PenerimaDonasi, Distribusi

@admin.register(Donatur)
class DonaturAdmin(admin.ModelAdmin):
    list_display = ['id', 'nama', 'email', 'telepon', 'created_at']
    search_fields = ['nama', 'email']

@admin.register(KategoriDonasi)
class KategoriDonasiAdmin(admin.ModelAdmin):
    list_display = ['id', 'nama_kategori', 'created_at']

@admin.register(Donasi)
class DonasiAdmin(admin.ModelAdmin):
    list_display = ['id', 'donatur', 'jenis_donasi', 'jumlah_uang', 'tanggal_donasi', 'status']
    list_filter = ['status', 'jenis_donasi']
    search_fields = ['donatur__nama']

@admin.register(PenerimaDonasi)
class PenerimaDonasiAdmin(admin.ModelAdmin):
    list_display = ['id', 'nama', 'nik', 'kategori_kebutuhan', 'status']
    list_filter = ['status']

@admin.register(Distribusi)
class DistribusiAdmin(admin.ModelAdmin):
    list_display = ['id', 'donasi', 'penerima', 'tanggal_distribusi', 'status', 'petugas']
    list_filter = ['status']
