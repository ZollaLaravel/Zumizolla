from django import forms
from .models import Mahasiswa, Dosen, MataKuliah

class MahasiswaForm(forms.Form):
    nama = forms.CharField(label='Nama', max_length=100)
    npm = forms.CharField(label='NPM', max_length=20)
    email = forms.EmailField(label='Email')
    nohp = forms.CharField(label='No. HP', max_length=20)
    jurusan = forms.CharField(label='Jurusan', max_length=100)


class DosenForm(forms.Form):
    nama = forms.CharField(label='Nama', max_length=100)
    nip = forms.CharField(label='NIP', max_length=20)
    email = forms.EmailField(label='Email')
    nohp = forms.CharField(label='No. HP', max_length=20)
    bidang_keahlian = forms.CharField(label='Bidang Keahlian', max_length=100)


class MataKuliahForm(forms.Form):
    SEMESTER_CHOICES = [
        (1, 'Semester 1'),
        (2, 'Semester 2'),
        (3, 'Semester 3'),
        (4, 'Semester 4'),
        (5, 'Semester 5'),
        (6, 'Semester 6'),
        (7, 'Semester 7'),
        (8, 'Semester 8'),
    ]
    
    nama_mk = forms.CharField(label='Nama Mata Kuliah', max_length=150)
    kode_mk = forms.CharField(label='Kode Mata Kuliah', max_length=20)
    sks = forms.IntegerField(label='SKS', initial=3, min_value=1, max_value=6)
    semester = forms.ChoiceField(label='Semester', choices=SEMESTER_CHOICES)
    dosen = forms.ModelChoiceField(label='Dosen', queryset=Dosen.objects.all(), required=False)


class MahasiswaMataKuliahForm(forms.Form):
    """Form untuk mahasiswa memilih mata kuliah"""
    mata_kuliah = forms.ModelMultipleChoiceField(
        label='Pilih Mata Kuliah',
        queryset=MataKuliah.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=True
    )
