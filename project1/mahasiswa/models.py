from django.db import models

class Mahasiswa(models.Model):
    nama = models.CharField(max_length=100)
    npm = models.CharField(max_length=20)
    email = models.EmailField()
    nohp = models.CharField(max_length=20, default='')
    jurusan = models.CharField(max_length=100, default='')

    class Meta:
        verbose_name = "Mahasiswa"
        verbose_name_plural = "Mahasiswas"

    def __str__(self):
        return f"{self.nama} ({self.npm})"


class Dosen(models.Model):
    nama = models.CharField(max_length=100)
    nip = models.CharField(max_length=20)
    email = models.EmailField()
    nohp = models.CharField(max_length=20, default='')
    bidang_keahlian = models.CharField(max_length=100, default='')

    class Meta:
        verbose_name = "Dosen"
        verbose_name_plural = "Dosen"

    def __str__(self):
        return f"{self.nama} ({self.nip})"


class MataKuliah(models.Model):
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
    
    nama_mk = models.CharField(max_length=150)
    kode_mk = models.CharField(max_length=20, unique=True)
    sks = models.IntegerField(default=3)
    semester = models.IntegerField(choices=SEMESTER_CHOICES, default=1)
    mahasiswa = models.ManyToManyField(Mahasiswa, related_name='mata_kuliah_diambil', blank=True)
    dosen = models.ForeignKey(Dosen, on_delete=models.SET_NULL, null=True, blank=True, related_name='mata_kuliah_dosen')

    class Meta:
        verbose_name = "Mata Kuliah"
        verbose_name_plural = "Mata Kuliah"

    def __str__(self):
        return f"{self.nama_mk} ({self.kode_mk})"
