from rest_framework import serializers
from .models import Donatur, KategoriDonasi, Donasi, PenerimaDonasi, Distribusi


class DonaturSerializer(serializers.ModelSerializer):
    class Meta:
        model = Donatur
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']


class KategoriDonasiSerializer(serializers.ModelSerializer):
    class Meta:
        model = KategoriDonasi
        fields = '__all__'
        read_only_fields = ['created_at']


class DonasiSerializer(serializers.ModelSerializer):
    donatur_nama = serializers.CharField(source='donatur.nama', read_only=True)
    kategori_nama = serializers.CharField(source='kategori.nama_kategori', read_only=True)

    class Meta:
        model = Donasi
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']


class DonasiDetailSerializer(serializers.ModelSerializer):
    donatur = DonaturSerializer(read_only=True)
    kategori = KategoriDonasiSerializer(read_only=True)
    donatur_id = serializers.PrimaryKeyRelatedField(
        queryset=Donatur.objects.all(), source='donatur', write_only=True)
    kategori_id = serializers.PrimaryKeyRelatedField(
        queryset=KategoriDonasi.objects.all(), source='kategori', write_only=True, allow_null=True)

    class Meta:
        model = Donasi
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']


class PenerimaDonasiSerializer(serializers.ModelSerializer):
    class Meta:
        model = PenerimaDonasi
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']


class DistribusiSerializer(serializers.ModelSerializer):
    penerima_nama = serializers.CharField(source='penerima.nama', read_only=True)
    donasi_id_display = serializers.IntegerField(source='donasi.id', read_only=True)

    class Meta:
        model = Distribusi
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']


class DistribusiDetailSerializer(serializers.ModelSerializer):
    donasi = DonasiSerializer(read_only=True)
    penerima = PenerimaDonasiSerializer(read_only=True)
    donasi_id = serializers.PrimaryKeyRelatedField(
        queryset=Donasi.objects.all(), source='donasi', write_only=True)
    penerima_id = serializers.PrimaryKeyRelatedField(
        queryset=PenerimaDonasi.objects.all(), source='penerima', write_only=True)

    class Meta:
        model = Distribusi
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']
