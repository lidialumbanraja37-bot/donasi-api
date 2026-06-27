from django.db import models

class Donatur(models.Model):
    nama = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    telepon = models.CharField(max_length=15)
    alamat = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'donatur'
        ordering = ['-created_at']

    def __str__(self):
        return self.nama


class KategoriDonasi(models.Model):
    nama_kategori = models.CharField(max_length=100)
    deskripsi = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'kategori_donasi'

    def __str__(self):
        return self.nama_kategori


class Donasi(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('diterima', 'Diterima'),
        ('diverifikasi', 'Diverifikasi'),
    ]
    JENIS_CHOICES = [
        ('uang', 'Uang'),
        ('barang', 'Barang'),
    ]

    donatur = models.ForeignKey(Donatur, on_delete=models.CASCADE, related_name='donasi')
    kategori = models.ForeignKey(KategoriDonasi, on_delete=models.SET_NULL, null=True)
    jenis_donasi = models.CharField(max_length=10, choices=JENIS_CHOICES, default='uang')
    jumlah_uang = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    deskripsi_barang = models.TextField(blank=True)
    tanggal_donasi = models.DateField()
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='pending')
    catatan = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'donasi'
        ordering = ['-tanggal_donasi']

    def __str__(self):
        return f"Donasi #{self.id} - {self.donatur.nama}"


class PenerimaDonasi(models.Model):
    STATUS_CHOICES = [
        ('aktif', 'Aktif'),
        ('tidak_aktif', 'Tidak Aktif'),
    ]

    nama = models.CharField(max_length=100)
    nik = models.CharField(max_length=16, unique=True)
    telepon = models.CharField(max_length=15)
    alamat = models.TextField()
    kategori_kebutuhan = models.CharField(max_length=100)
    jumlah_tanggungan = models.IntegerField(default=0)
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='aktif')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'penerima_donasi'
        ordering = ['-created_at']

    def __str__(self):
        return self.nama


class Distribusi(models.Model):
    STATUS_CHOICES = [
        ('dijadwalkan', 'Dijadwalkan'),
        ('dalam_proses', 'Dalam Proses'),
        ('selesai', 'Selesai'),
        ('dibatalkan', 'Dibatalkan'),
    ]

    donasi = models.ForeignKey(Donasi, on_delete=models.CASCADE, related_name='distribusi')
    penerima = models.ForeignKey(PenerimaDonasi, on_delete=models.CASCADE, related_name='distribusi')
    jumlah_distribusi_uang = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    deskripsi_barang_distribusi = models.TextField(blank=True)
    tanggal_distribusi = models.DateField()
    lokasi_distribusi = models.CharField(max_length=200)
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='dijadwalkan')
    petugas = models.CharField(max_length=100)
    catatan = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'distribusi'
        ordering = ['-tanggal_distribusi']

    def __str__(self):
        return f"Distribusi #{self.id} ke {self.penerima.nama}"
