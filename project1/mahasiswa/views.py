from django.shortcuts import render, get_object_or_404, redirect
from .forms import MahasiswaForm, DosenForm, MataKuliahForm, MahasiswaMataKuliahForm
from .models import Mahasiswa, Dosen, MataKuliah
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from django.urls import reverse

def custom_logout(request):
    """Custom logout view yang mengalihkan ke login page."""
    logout(request)
    return redirect('login')

@login_required
@login_required
def mahasiswa_detail(request, pk):
    """Tampilkan detail/profil mahasiswa."""
    mahasiswa = get_object_or_404(Mahasiswa, pk=pk)
    mata_kuliah = mahasiswa.mata_kuliah_diambil.all()
    return render(request, 'mahasiswa/mahasiswa_detail.html', {
        'mahasiswa': mahasiswa,
        'mata_kuliah': mata_kuliah
    })

@login_required
def dosen_detail(request, pk):
    """Tampilkan detail/profil dosen."""
    dosen = get_object_or_404(Dosen, pk=pk)
    mata_kuliah = dosen.mata_kuliah_dosen.all()
    return render(request, 'mahasiswa/dosen_detail.html', {
        'dosen': dosen,
        'mata_kuliah': mata_kuliah
    })

@login_required
def matakuliah_detail(request, pk):
    """Tampilkan detail/profil mata kuliah."""
    matakuliah = get_object_or_404(MataKuliah, pk=pk)
    return render(request, 'mahasiswa/matakuliah_detail.html', {
        'matakuliah': matakuliah
    })

@login_required
def input_mahasiswa(request):
    pesan = ""
    if request.method == 'POST':
        form = MahasiswaForm(request.POST)
        if form.is_valid():
            Mahasiswa.objects.create(
                nama=form.cleaned_data['nama'],
                npm=form.cleaned_data['npm'],
                email=form.cleaned_data['email'],
                nohp=form.cleaned_data['nohp'],
                jurusan=form.cleaned_data['jurusan']
            )
            pesan = "Data berhasil tersimpan"
            form = MahasiswaForm()
    else:
        form = MahasiswaForm()

    semua_mahasiswa = Mahasiswa.objects.all()
    return render(request, 'mahasiswa/input.html', {'form': form, 'pesan': pesan, 'semua_mahasiswa': semua_mahasiswa})


@login_required
def dashboard(request):
    """Dashboard landing page for authenticated users.

    Renders a dashboard that includes the mahasiswa form and the list.
    """
    pesan = ""
    if request.method == 'POST':
        form = MahasiswaForm(request.POST)
        if form.is_valid():
            Mahasiswa.objects.create(
                nama=form.cleaned_data['nama'],
                npm=form.cleaned_data['npm'],
                email=form.cleaned_data['email'],
                nohp=form.cleaned_data.get('nohp', ''),
                jurusan=form.cleaned_data.get('jurusan', ''),
            )
            pesan = "Data berhasil tersimpan"
            form = MahasiswaForm()
    else:
        form = MahasiswaForm()

    semua_mahasiswa = Mahasiswa.objects.all()
    semua_dosen = Dosen.objects.all()
    semua_matakuliah = MataKuliah.objects.all()
    return render(request, 'mahasiswa/dashboard.html', {
        'form': form,
        'pesan': pesan,
        'semua_mahasiswa': semua_mahasiswa,
        'semua_dosen': semua_dosen,
        'semua_matakuliah': semua_matakuliah,
    })


@login_required
def edit_mahasiswa(request, pk):
    """Edit data mahasiswa dengan primary key `pk`.

    GET: tampilkan form dengan data yang sudah ada.
    POST: simpan perubahan dan redirect ke halaman input.
    """
    mhs = get_object_or_404(Mahasiswa, pk=pk)
    
    if request.method == 'POST':
        form = MahasiswaForm(request.POST)
        if form.is_valid():
            mhs.nama = form.cleaned_data['nama']
            mhs.npm = form.cleaned_data['npm']
            mhs.email = form.cleaned_data['email']
            mhs.nohp = form.cleaned_data['nohp']
            mhs.jurusan = form.cleaned_data['jurusan']
            mhs.save()
            return redirect('input_mahasiswa')
    else:
        form = MahasiswaForm(initial={
            'nama': mhs.nama,
            'npm': mhs.npm,
            'email': mhs.email,
            'nohp': mhs.nohp,
            'jurusan': mhs.jurusan,
        })
    
    return render(request, 'mahasiswa/edit.html', {'form': form, 'mhs': mhs})

@login_required
def delete_mahasiswa(request, pk):
    """Hapus mahasiswa dengan primary key `pk`.

    Hanya menerima POST untuk melakukan penghapusan lalu redirect ke halaman input.
    """
    if request.method == 'POST':
        mhs = get_object_or_404(Mahasiswa, pk=pk)
        mhs.delete()
    return redirect('input_mahasiswa')


# ===== DOSEN VIEWS =====

@login_required
def dosen_list(request):
    """Tampilkan daftar semua dosen."""
    semua_dosen = Dosen.objects.all()
    return render(request, 'mahasiswa/dosen_list.html', {'semua_dosen': semua_dosen})


@login_required
def input_dosen(request):
    """Input dosen baru."""
    pesan = ""
    if request.method == 'POST':
        form = DosenForm(request.POST)
        if form.is_valid():
            Dosen.objects.create(
                nama=form.cleaned_data['nama'],
                nip=form.cleaned_data['nip'],
                email=form.cleaned_data['email'],
                nohp=form.cleaned_data['nohp'],
                bidang_keahlian=form.cleaned_data['bidang_keahlian']
            )
            pesan = "Data dosen berhasil tersimpan"
            form = DosenForm()
    else:
        form = DosenForm()

    return render(request, 'mahasiswa/input_dosen.html', {'form': form, 'pesan': pesan})


@login_required
def edit_dosen(request, pk):
    """Edit data dosen dengan primary key `pk`."""
    dosen = get_object_or_404(Dosen, pk=pk)
    
    if request.method == 'POST':
        form = DosenForm(request.POST)
        if form.is_valid():
            dosen.nama = form.cleaned_data['nama']
            dosen.nip = form.cleaned_data['nip']
            dosen.email = form.cleaned_data['email']
            dosen.nohp = form.cleaned_data['nohp']
            dosen.bidang_keahlian = form.cleaned_data['bidang_keahlian']
            dosen.save()
            return redirect('dosen_list')
    else:
        form = DosenForm(initial={
            'nama': dosen.nama,
            'nip': dosen.nip,
            'email': dosen.email,
            'nohp': dosen.nohp,
            'bidang_keahlian': dosen.bidang_keahlian,
        })
    
    return render(request, 'mahasiswa/edit_dosen.html', {'form': form, 'dosen': dosen})


@login_required
def delete_dosen(request, pk):
    """Hapus dosen dengan primary key `pk`."""
    if request.method == 'POST':
        dosen = get_object_or_404(Dosen, pk=pk)
        dosen.delete()
    return redirect('dosen_list')


# ===== MATA KULIAH VIEWS =====

@login_required
def matakuliah_list(request):
    """Tampilkan daftar semua mata kuliah."""
    semua_matakuliah = MataKuliah.objects.select_related('dosen').prefetch_related('mahasiswa').all()
    return render(request, 'mahasiswa/matakuliah_list.html', {'semua_matakuliah': semua_matakuliah})


@login_required
def input_matakuliah(request):
    """Input mata kuliah baru."""
    pesan = ""
    if request.method == 'POST':
        form = MataKuliahForm(request.POST)
        if form.is_valid():
            MataKuliah.objects.create(
                nama_mk=form.cleaned_data['nama_mk'],
                kode_mk=form.cleaned_data['kode_mk'],
                sks=form.cleaned_data['sks'],
                semester=form.cleaned_data['semester'],
                dosen=form.cleaned_data.get('dosen')
            )
            pesan = "Data mata kuliah berhasil tersimpan"
            form = MataKuliahForm()
    else:
        form = MataKuliahForm()

    return render(request, 'mahasiswa/input_matakuliah.html', {'form': form, 'pesan': pesan})


@login_required
def edit_matakuliah(request, pk):
    """Edit data mata kuliah dengan primary key `pk`."""
    matakuliah = get_object_or_404(MataKuliah, pk=pk)
    
    if request.method == 'POST':
        form = MataKuliahForm(request.POST)
        if form.is_valid():
            matakuliah.nama_mk = form.cleaned_data['nama_mk']
            matakuliah.kode_mk = form.cleaned_data['kode_mk']
            matakuliah.sks = form.cleaned_data['sks']
            matakuliah.semester = form.cleaned_data['semester']
            matakuliah.dosen = form.cleaned_data.get('dosen')
            matakuliah.save()
            return redirect('matakuliah_list')
    else:
        form = MataKuliahForm(initial={
            'nama_mk': matakuliah.nama_mk,
            'kode_mk': matakuliah.kode_mk,
            'sks': matakuliah.sks,
            'semester': matakuliah.semester,
            'dosen': matakuliah.dosen,
        })
    
    return render(request, 'mahasiswa/edit_matakuliah.html', {'form': form, 'matakuliah': matakuliah})


@login_required
def delete_matakuliah(request, pk):
    """Hapus mata kuliah dengan primary key `pk`."""
    if request.method == 'POST':
        matakuliah = get_object_or_404(MataKuliah, pk=pk)
        matakuliah.delete()
    return redirect('matakuliah_list')


@login_required
def mahasiswa_pilih_matakuliah(request, pk):
    """Mahasiswa memilih mata kuliah yang akan diambil."""
    mahasiswa = get_object_or_404(Mahasiswa, pk=pk)
    pesan = ""
    
    if request.method == 'POST':
        form = MahasiswaMataKuliahForm(request.POST)
        if form.is_valid():
            # Hapus mata kuliah lama
            mahasiswa.mata_kuliah_diambil.clear()
            # Tambah mata kuliah yang dipilih
            mata_kuliah_dipilih = form.cleaned_data['mata_kuliah']
            mahasiswa.mata_kuliah_diambil.set(mata_kuliah_dipilih)
            pesan = "Mata kuliah berhasil diperbarui"
            form = MahasiswaMataKuliahForm(initial={
                'mata_kuliah': mahasiswa.mata_kuliah_diambil.all()
            })
    else:
        form = MahasiswaMataKuliahForm(initial={
            'mata_kuliah': mahasiswa.mata_kuliah_diambil.all()
        })
    
    return render(request, 'mahasiswa/pilih_matakuliah.html', {
        'form': form,
        'mahasiswa': mahasiswa,
        'pesan': pesan
    })
