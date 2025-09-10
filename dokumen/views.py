from django.shortcuts import redirect, render, get_object_or_404
from dokumen.forms import DokumenForm
from .models import Dokumen
from django.contrib import messages

def daftar_dokumen(request):
    # 1. Ambil semua objek Dokumen dari database
    semua_dokumen = Dokumen.objects.all().order_by('-tanggal_upload')

    # 2. Siapkan context (data yang akan dikirim ke template)
    context = {
        'semua_dokumen': semua_dokumen,
    }

    # 3. Render template HTML dengan data context
    return render(request, 'dokumen/list_dokumen.html', context)

def dashboard(request):
    # Logika untuk dashboard: menghitung total dokumen
    jumlah_dokumen = Dokumen.objects.count()

    # Siapkan data untuk dikirim ke template
    context = {
        'jumlah_dokumen': jumlah_dokumen
    }
    
    # Render template dashboard dengan data context
    return render(request, 'dokumen/dashboard.html', context)

def upload_dokumen(request):
    if request.method == 'POST':
        form = DokumenForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            # Kirim pesan sukses
            messages.success(request, 'Dokumen berhasil diunggah!')
            return redirect('daftar_dokumen')
        else:
            # Kirim pesan error jika form tidak valid
            messages.error(request, 'Gagal mengunggah. Mohon periksa kembali isian form Anda.')
    else:
        form = DokumenForm()

    return render(request, 'dokumen/upload_form.html', {'form': form})

def test_view(request):
    return render(request, 'dokumen/testview.html')

def hapus_dokumen(request, pk):
    # Dapatkan objek yang akan dihapus
    dokumen = get_object_or_404(Dokumen, pk=pk)
    
    # View ini sekarang hanya menerima permintaan POST
    if request.method == 'POST':
        judul_dokumen = dokumen.judul
        dokumen.delete()
        messages.success(request, f"Dokumen {judul_dokumen} berhasil dihapus.")
    
    # Selalu redirect kembali ke daftar dokumen
    return redirect('daftar_dokumen')

def edit_dokumen(request, pk):
    dokumen = get_object_or_404(Dokumen, pk=pk)

    if request.method == 'POST':
        # Proses form yang disubmit dengan data baru
        form = DokumenForm(request.POST, request.FILES, instance=dokumen)
        if form.is_valid():
            form.save()
            messages.success(request, f"Dokumen {dokumen.judul} berhasil diperbarui.")
            return redirect('daftar_dokumen')
    else:
        # Tampilkan form yang sudah terisi data lama
        form = DokumenForm(instance=dokumen)

    context = {
        'form': form
    }
    # Kita bisa menggunakan kembali template upload_form.html
    return render(request, 'dokumen/upload_form.html', context)