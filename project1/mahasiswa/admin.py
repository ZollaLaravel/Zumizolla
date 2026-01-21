from django.contrib import admin
from .models import Mahasiswa, Dosen, MataKuliah

# Register your models here.
@admin.register(Mahasiswa)
class MahasiswaAdmin(admin.ModelAdmin):
    list_display = ('id', 'nama', 'npm', 'email', 'nohp', 'jurusan')
    search_fields = ('nama', 'npm', 'email')
    list_filter = ('jurusan',)
    ordering = ('-id',)
    list_per_page = 25


@admin.register(Dosen)
class DosenAdmin(admin.ModelAdmin):
    list_display = ('id', 'nama', 'nip', 'email', 'nohp', 'bidang_keahlian')
    search_fields = ('nama', 'nip', 'email')
    list_filter = ('bidang_keahlian',)
    ordering = ('-id',)
    list_per_page = 25


@admin.register(MataKuliah)
class MataKuliahAdmin(admin.ModelAdmin):
    list_display = ('id', 'nama_mk', 'kode_mk', 'sks', 'semester', 'dosen')
    search_fields = ('nama_mk', 'kode_mk')
    list_filter = ('semester', 'dosen')
    ordering = ('-id',)
    list_per_page = 25
    filter_horizontal = ('mahasiswa',)
