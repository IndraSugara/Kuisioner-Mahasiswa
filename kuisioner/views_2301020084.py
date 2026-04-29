# views_2301020084.py
# View-view yang handle login, admin, sama pimpinan
# dibuat: 2301020084

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import User, Fakultas, Jurusan, Prodi, Mahasiswa, PeriodeKuisioner, Pertanyaan, PilihanJawabanPertanyaan, Jawaban


# ============ LOGIN & LOGOUT ============

def login_view(request):
    if request.method == 'POST':
        nama_user = request.POST.get('nama_user')
        password = request.POST.get('password')
        
        try:
            user = User.objects.get(nama_user=nama_user, password=password)
            # simpen ke session
            request.session['user_id'] = user.id_user
            request.session['user_name'] = user.nama_user
            request.session['user_role'] = user.role
            
            # redirect sesuai role
            if user.role == 'admin':
                return redirect('admin_dashboard')
            elif user.role == 'kaprodi':
                return redirect('kaprodi_dashboard')
            elif user.role == 'mahasiswa':
                return redirect('mahasiswa_dashboard')
            elif user.role == 'pimpinan':
                return redirect('pimpinan_dashboard')
        except User.DoesNotExist:
            messages.error(request, 'Username atau password salah!')
    
    return render(request, 'kuisioner/2301020084_login.html')


def logout_view(request):
    request.session.flush()
    return redirect('login')


# ============ ADMIN VIEWS ============

def admin_dashboard(request):
    if request.session.get('user_role') != 'admin':
        return redirect('login')
    
    context = {
        'total_users': User.objects.count(),
        'total_fakultas': Fakultas.objects.count(),
        'total_jurusan': Jurusan.objects.count(),
        'total_prodi': Prodi.objects.count(),
        'total_mahasiswa': Mahasiswa.objects.count(),
    }
    return render(request, 'kuisioner/2301020084_admin_dashboard.html', context)


def admin_users(request):
    if request.session.get('user_role') != 'admin':
        return redirect('login')
    
    if request.method == 'POST':
        action = request.POST.get('action')
        
        if action == 'create':
            User.objects.create(
                nama_user=request.POST.get('nama_user'),
                password=request.POST.get('password'),
                role=request.POST.get('role')
            )
            messages.success(request, 'User berhasil ditambahkan!')
        
        elif action == 'update':
            user = get_object_or_404(User, id_user=request.POST.get('id_user'))
            user.nama_user = request.POST.get('nama_user')
            if request.POST.get('password'):  # update password kalo diisi
                user.password = request.POST.get('password')
            user.role = request.POST.get('role')
            user.save()
            messages.success(request, 'User berhasil diupdate!')
        
        elif action == 'delete':
            user = get_object_or_404(User, id_user=request.POST.get('id_user'))
            user.delete()
            messages.success(request, 'User berhasil dihapus!')
    
    users = User.objects.all()
    return render(request, 'kuisioner/2301020084_admin_users.html', {'users': users})


def admin_fakultas(request):
    if request.session.get('user_role') != 'admin':
        return redirect('login')
    
    if request.method == 'POST':
        action = request.POST.get('action')
        
        if action == 'create':
            Fakultas.objects.create(nama_fakultas=request.POST.get('nama_fakultas'))
            messages.success(request, 'Fakultas berhasil ditambahkan!')
        
        elif action == 'update':
            fak = get_object_or_404(Fakultas, id_fakultas=request.POST.get('id_fakultas'))
            fak.nama_fakultas = request.POST.get('nama_fakultas')
            fak.save()
            messages.success(request, 'Fakultas berhasil diupdate!')
        
        elif action == 'delete':
            fak = get_object_or_404(Fakultas, id_fakultas=request.POST.get('id_fakultas'))
            fak.delete()
            messages.success(request, 'Fakultas berhasil dihapus!')
    
    fakultas_list = Fakultas.objects.all()
    return render(request, 'kuisioner/2301020084_admin_fakultas.html', {'fakultas_list': fakultas_list})


def admin_jurusan(request):
    if request.session.get('user_role') != 'admin':
        return redirect('login')
    
    if request.method == 'POST':
        action = request.POST.get('action')
        
        if action == 'create':
            fakultas = get_object_or_404(Fakultas, id_fakultas=request.POST.get('id_fakultas'))
            Jurusan.objects.create(
                nama_jurusan=request.POST.get('nama_jurusan'),
                fakultas=fakultas
            )
            messages.success(request, 'Jurusan berhasil ditambahkan!')
        
        elif action == 'update':
            jur = get_object_or_404(Jurusan, id_jurusan=request.POST.get('id_jurusan'))
            jur.nama_jurusan = request.POST.get('nama_jurusan')
            jur.fakultas = get_object_or_404(Fakultas, id_fakultas=request.POST.get('id_fakultas'))
            jur.save()
            messages.success(request, 'Jurusan berhasil diupdate!')
        
        elif action == 'delete':
            jur = get_object_or_404(Jurusan, id_jurusan=request.POST.get('id_jurusan'))
            jur.delete()
            messages.success(request, 'Jurusan berhasil dihapus!')
    
    jurusan_list = Jurusan.objects.select_related('fakultas').all()
    fakultas_list = Fakultas.objects.all()
    return render(request, 'kuisioner/2301020084_admin_jurusan.html', {
        'jurusan_list': jurusan_list,
        'fakultas_list': fakultas_list
    })


# ============ PIMPINAN ============

def pimpinan_dashboard(request):
    if request.session.get('user_role') != 'pimpinan':
        return redirect('login')
    
    periodes = PeriodeKuisioner.objects.all()
    return render(request, 'kuisioner/2301020084_pimpinan_dashboard.html', {'periodes': periodes})


def pimpinan_summary(request, id_periode):
    if request.session.get('user_role') != 'pimpinan':
        return redirect('login')
    
    periode = get_object_or_404(PeriodeKuisioner, id_periode=id_periode)
    
    # ambil semua pertanyaan yg ada di periode ini
    pertanyaan_list = Pertanyaan.objects.all()
    
    summary_data = []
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
        
        if any(p['count'] > 0 for p in pilihan_summary):
            summary_data.append({
                'pertanyaan': pertanyaan,
                'prodi': pertanyaan.prodi.nama_prodi,
                'pilihan_summary': pilihan_summary
            })
    
    return render(request, 'kuisioner/2301020084_pimpinan_summary.html', {
        'periode': periode,
        'summary_data': summary_data
    })
