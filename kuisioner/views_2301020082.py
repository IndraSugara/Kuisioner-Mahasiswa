# views_2301020082.py
# Handle admin prodi/mhs, kaprodi, sama mahasiswa
# 2301020082

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Count
from .models import (
    User, Fakultas, Jurusan, PeriodeKuisioner, 
    PertanyaanPeriodeKuisioner, Jawaban, Prodi, 
    Pertanyaan, PilihanJawabanPertanyaan, Mahasiswa
)


# ============ ADMIN - PRODI ============

def admin_prodi(request):
    if request.session.get('user_role') != 'admin':
        return redirect('login')
    
    if request.method == 'POST':
        action = request.POST.get('action')
        
        if action == 'create':
            jurusan = get_object_or_404(Jurusan, id_jurusan=request.POST.get('id_jurusan'))
            user_kaprodi = None
            if request.POST.get('id_user_kaprodi'):
                user_kaprodi = get_object_or_404(User, id_user=request.POST.get('id_user_kaprodi'))
            
            Prodi.objects.create(
                nama_prodi=request.POST.get('nama_prodi'),
                jurusan=jurusan,
                user_kaprodi=user_kaprodi
            )
            messages.success(request, 'Prodi berhasil ditambahkan!')
        
        elif action == 'update':
            prodi = get_object_or_404(Prodi, id_prodi=request.POST.get('id_prodi'))
            prodi.nama_prodi = request.POST.get('nama_prodi')
            prodi.jurusan = get_object_or_404(Jurusan, id_jurusan=request.POST.get('id_jurusan'))
            if request.POST.get('id_user_kaprodi'):
                prodi.user_kaprodi = get_object_or_404(User, id_user=request.POST.get('id_user_kaprodi'))
            else:
                prodi.user_kaprodi = None
            prodi.save()
            messages.success(request, 'Prodi berhasil diupdate!')
        
        elif action == 'delete':
            prodi = get_object_or_404(Prodi, id_prodi=request.POST.get('id_prodi'))
            prodi.delete()
            messages.success(request, 'Prodi berhasil dihapus!')
    
    prodi_list = Prodi.objects.select_related('jurusan', 'user_kaprodi').all()
    jurusan_list = Jurusan.objects.all()
    kaprodi_list = User.objects.filter(role='kaprodi')
    
    return render(request, 'kuisioner/2301020082_admin_prodi.html', {
        'prodi_list': prodi_list,
        'jurusan_list': jurusan_list,
        'kaprodi_list': kaprodi_list
    })


# ============ ADMIN - MAHASISWA ============

def admin_mahasiswa(request):
    if request.session.get('user_role') != 'admin':
        return redirect('login')
    
    if request.method == 'POST':
        action = request.POST.get('action')
        
        if action == 'create':
            user = None
            prodi = None
            if request.POST.get('id_user'):
                user = get_object_or_404(User, id_user=request.POST.get('id_user'))
            if request.POST.get('id_prodi'):
                prodi = get_object_or_404(Prodi, id_prodi=request.POST.get('id_prodi'))
            
            Mahasiswa.objects.create(
                nim=request.POST.get('nim'),
                nama_mahasiswa=request.POST.get('nama_mahasiswa'),
                user=user,
                prodi=prodi
            )
            messages.success(request, 'Mahasiswa berhasil ditambahkan!')
        
        elif action == 'update':
            mahasiswa = get_object_or_404(Mahasiswa, nim=request.POST.get('nim_old'))
            mahasiswa.nim = request.POST.get('nim')
            mahasiswa.nama_mahasiswa = request.POST.get('nama_mahasiswa')
            if request.POST.get('id_user'):
                mahasiswa.user = get_object_or_404(User, id_user=request.POST.get('id_user'))
            else:
                mahasiswa.user = None
            if request.POST.get('id_prodi'):
                mahasiswa.prodi = get_object_or_404(Prodi, id_prodi=request.POST.get('id_prodi'))
            else:
                mahasiswa.prodi = None
            mahasiswa.save()
            messages.success(request, 'Mahasiswa berhasil diupdate!')
        
        elif action == 'delete':
            mahasiswa = get_object_or_404(Mahasiswa, nim=request.POST.get('nim'))
            mahasiswa.delete()
            messages.success(request, 'Mahasiswa berhasil dihapus!')
    
    mahasiswa_list = Mahasiswa.objects.select_related('user', 'prodi').all()
    # filter user yg belum dipake
    used_user_ids = Mahasiswa.objects.exclude(user__isnull=True).values_list('user_id', flat=True)
    user_list = User.objects.filter(role='mahasiswa').exclude(id_user__in=used_user_ids)
    prodi_list = Prodi.objects.all()
    
    return render(request, 'kuisioner/2301020082_admin_mahasiswa.html', {
        'mahasiswa_list': mahasiswa_list,
        'user_list': user_list,
        'prodi_list': prodi_list
    })


# ============ KAPRODI ============

def kaprodi_dashboard(request):
    if request.session.get('user_role') != 'kaprodi':
        return redirect('login')
    
    user_id = request.session.get('user_id')
    prodi = Prodi.objects.filter(user_kaprodi_id=user_id).first()
    
    context = {
        'prodi': prodi,
        'total_pertanyaan': Pertanyaan.objects.filter(prodi=prodi).count() if prodi else 0,
        'total_periode': PeriodeKuisioner.objects.count(),
    }
    return render(request, 'kuisioner/2301020082_kaprodi_dashboard.html', context)


def kaprodi_periode(request):
    if request.session.get('user_role') != 'kaprodi':
        return redirect('login')
    
    if request.method == 'POST':
        action = request.POST.get('action')
        
        if action == 'create':
            PeriodeKuisioner.objects.create(
                keterangan=request.POST.get('keterangan'),
                status_periode=request.POST.get('status_periode', 'aktif')
            )
            messages.success(request, 'Periode kuisioner berhasil ditambahkan!')
        
        elif action == 'update':
            periode = get_object_or_404(PeriodeKuisioner, id_periode=request.POST.get('id_periode'))
            periode.keterangan = request.POST.get('keterangan')
            periode.status_periode = request.POST.get('status_periode')
            periode.save()
            messages.success(request, 'Periode kuisioner berhasil diupdate!')
        
        elif action == 'delete':
            periode = get_object_or_404(PeriodeKuisioner, id_periode=request.POST.get('id_periode'))
            periode.delete()
            messages.success(request, 'Periode kuisioner berhasil dihapus!')
    
    periodes = PeriodeKuisioner.objects.all()
    return render(request, 'kuisioner/2301020082_kaprodi_periode.html', {'periodes': periodes})


def kaprodi_pertanyaan(request):
    if request.session.get('user_role') != 'kaprodi':
        return redirect('login')
    
    user_id = request.session.get('user_id')
    prodi = Prodi.objects.filter(user_kaprodi_id=user_id).first()
    
    if not prodi:
        messages.error(request, 'Anda belum ditugaskan ke prodi manapun!')
        return redirect('kaprodi_dashboard')
    
    if request.method == 'POST':
        action = request.POST.get('action')
        
        if action == 'create':
            pertanyaan = Pertanyaan.objects.create(
                pertanyaan=request.POST.get('pertanyaan'),
                prodi=prodi
            )
            # tambah pilihan jawaban
            pilihan_list = request.POST.getlist('pilihan[]')
            for pilihan in pilihan_list:
                if pilihan.strip():
                    PilihanJawabanPertanyaan.objects.create(
                        deskripsi_pilihan=pilihan,
                        pertanyaan=pertanyaan
                    )
            messages.success(request, 'Pertanyaan berhasil ditambahkan!')
        
        elif action == 'delete':
            pertanyaan = get_object_or_404(Pertanyaan, id_pertanyaan=request.POST.get('id_pertanyaan'))
            pertanyaan.delete()
            messages.success(request, 'Pertanyaan berhasil dihapus!')
        
        elif action == 'link_periode':
            pertanyaan = get_object_or_404(Pertanyaan, id_pertanyaan=request.POST.get('id_pertanyaan'))
            periode = get_object_or_404(PeriodeKuisioner, id_periode=request.POST.get('id_periode'))
            
            # cek udah ada belum
            exists = PertanyaanPeriodeKuisioner.objects.filter(
                periode_kuisioner=periode,
                id_pertanyaan=pertanyaan.id_pertanyaan
            ).exists()
            
            if not exists:
                PertanyaanPeriodeKuisioner.objects.create(
                    periode_kuisioner=periode,
                    id_pertanyaan=pertanyaan.id_pertanyaan
                )
                messages.success(request, 'Pertanyaan berhasil ditambahkan ke periode!')
            else:
                messages.warning(request, 'Pertanyaan sudah ada di periode ini!')
    
    pertanyaan_list = Pertanyaan.objects.filter(prodi=prodi).prefetch_related('pilihan_jawaban')
    periodes = PeriodeKuisioner.objects.all()
    
    # ambil periode yg terhubung
    for pertanyaan in pertanyaan_list:
        linked = PertanyaanPeriodeKuisioner.objects.filter(id_pertanyaan=pertanyaan.id_pertanyaan)
        pertanyaan.linked_periodes = [PeriodeKuisioner.objects.get(id_periode=l.periode_kuisioner_id) for l in linked]
    
    return render(request, 'kuisioner/2301020082_kaprodi_pertanyaan.html', {
        'pertanyaan_list': pertanyaan_list,
        'periodes': periodes,
        'prodi': prodi
    })


def kaprodi_summary(request):
    if request.session.get('user_role') != 'kaprodi':
        return redirect('login')
    
    user_id = request.session.get('user_id')
    prodi = Prodi.objects.filter(user_kaprodi_id=user_id).first()
    
    selected_periode = request.GET.get('periode')
    summary_data = []
    periode = None
    
    if selected_periode:
        periode = get_object_or_404(PeriodeKuisioner, id_periode=selected_periode)
        pertanyaan_list = Pertanyaan.objects.filter(prodi=prodi)
        
        for pertanyaan in pertanyaan_list:
            pilihan_list = PilihanJawabanPertanyaan.objects.filter(pertanyaan=pertanyaan)
            pilihan_summary = []
            
            for pilihan in pilihan_list:
                count = Jawaban.objects.filter(
                    id_pertanyaan=pertanyaan.id_pertanyaan,
                    id_pilihan_jawaban_pertanyaan=pilihan.id_pilihan_jawaban,
                    periode=periode
                ).count()
                pilihan_summary.append({
                    'pilihan': pilihan,
                    'count': count
                })
            
            summary_data.append({
                'pertanyaan': pertanyaan,
                'pilihan_summary': pilihan_summary
            })
    
    periodes = PeriodeKuisioner.objects.all()
    return render(request, 'kuisioner/2301020082_kaprodi_summary.html', {
        'periodes': periodes,
        'selected_periode': periode,
        'summary_data': summary_data,
        'prodi': prodi
    })


def kaprodi_jawaban(request):
    if request.session.get('user_role') != 'kaprodi':
        return redirect('login')
    
    user_id = request.session.get('user_id')
    prodi = Prodi.objects.filter(user_kaprodi_id=user_id).first()
    
    selected_periode = request.GET.get('periode')
    jawaban_data = []
    periode = None
    
    if selected_periode:
        periode = get_object_or_404(PeriodeKuisioner, id_periode=selected_periode)
        
        jawaban_list = Jawaban.objects.filter(periode=periode)
        nim_list = jawaban_list.values_list('nim', flat=True).distinct()
        
        for nim in nim_list:
            try:
                mhs = Mahasiswa.objects.get(nim=nim)
            except Mahasiswa.DoesNotExist:
                continue
            
            mhs_jawaban = []
            for jawaban in Jawaban.objects.filter(nim=nim, periode=periode):
                try:
                    pertanyaan = Pertanyaan.objects.get(id_pertanyaan=jawaban.id_pertanyaan)
                    pilihan = PilihanJawabanPertanyaan.objects.get(id_pilihan_jawaban=jawaban.id_pilihan_jawaban_pertanyaan)
                    mhs_jawaban.append({
                        'pertanyaan': pertanyaan.pertanyaan,
                        'jawaban': pilihan.deskripsi_pilihan
                    })
                except:
                    continue
            
            if mhs_jawaban:
                jawaban_data.append({
                    'mahasiswa': mhs,
                    'jawaban_list': mhs_jawaban
                })
    
    periodes = PeriodeKuisioner.objects.all()
    return render(request, 'kuisioner/2301020082_kaprodi_jawaban.html', {
        'periodes': periodes,
        'selected_periode': periode,
        'jawaban_data': jawaban_data,
        'prodi': prodi
    })


# ============ MAHASISWA ============

def mahasiswa_dashboard(request):
    if request.session.get('user_role') != 'mahasiswa':
        return redirect('login')
    
    user_id = request.session.get('user_id')
    
    mahasiswa = Mahasiswa.objects.filter(user_id=user_id).first()
    
    if not mahasiswa:
        messages.error(request, 'Username atau password salah!')
        return redirect('login')
    
    # ambil periode aktif
    periodes = PeriodeKuisioner.objects.filter(status_periode='aktif')
    
    return render(request, 'kuisioner/2301020082_mahasiswa_dashboard.html', {
        'mahasiswa': mahasiswa,
        'periodes': periodes
    })


def mahasiswa_kuisioner(request, id_periode):
    if request.session.get('user_role') != 'mahasiswa':
        return redirect('login')
    
    user_id = request.session.get('user_id')
    mahasiswa = Mahasiswa.objects.filter(user_id=user_id).first()
    
    if not mahasiswa:
        return redirect('login')
    
    periode = get_object_or_404(PeriodeKuisioner, id_periode=id_periode)
    
    # ambil pertanyaan untuk periode ini
    pertanyaan_periode = PertanyaanPeriodeKuisioner.objects.filter(periode_kuisioner=periode)
    pertanyaan_ids = [pp.id_pertanyaan for pp in pertanyaan_periode]
    pertanyaan_list = Pertanyaan.objects.filter(id_pertanyaan__in=pertanyaan_ids)
    
    # cek udah ngisi atau belum
    existing_answers = {}
    for jawaban in Jawaban.objects.filter(nim=mahasiswa.nim, periode=periode):
        existing_answers[jawaban.id_pertanyaan] = jawaban.id_pilihan_jawaban_pertanyaan
    
    already_submitted = len(existing_answers) > 0
    
    if request.method == 'POST':
        if already_submitted:
            messages.warning(request, 'Anda sudah mengisi kuisioner ini sebelumnya!')
            return redirect('mahasiswa_dashboard')
        
        for pertanyaan in pertanyaan_list:
            pilihan_id = request.POST.get(f'pertanyaan_{pertanyaan.id_pertanyaan}')
            if pilihan_id:
                Jawaban.objects.create(
                    nim=mahasiswa.nim,
                    id_pertanyaan=pertanyaan.id_pertanyaan,
                    periode=periode,
                    id_pilihan_jawaban_pertanyaan=int(pilihan_id)
                )
        messages.success(request, 'Jawaban berhasil disimpan!')
        return redirect('mahasiswa_dashboard')
    
    # siapkan data pertanyaan + pilihan
    pertanyaan_data = []
    for pertanyaan in pertanyaan_list:
        pilihan_list = PilihanJawabanPertanyaan.objects.filter(pertanyaan=pertanyaan)
        pertanyaan_data.append({
            'pertanyaan': pertanyaan,
            'pilihan_list': pilihan_list,
            'selected': existing_answers.get(pertanyaan.id_pertanyaan)
        })
    
    return render(request, 'kuisioner/2301020082_mahasiswa_kuisioner.html', {
        'mahasiswa': mahasiswa,
        'periode': periode,
        'pertanyaan_data': pertanyaan_data,
        'already_submitted': already_submitted
    })
