# models_2301020084.py
# Model-model yang dibuat oleh 2301020084

from django.db import models


# Tabel user - nyimpen data user sama rolenya
class User(models.Model):
    ROLE_CHOICES = [
        ('admin', 'Admin'),
        ('kaprodi', 'Kaprodi'),
        ('mahasiswa', 'Mahasiswa'),
        ('pimpinan', 'Pimpinan'),
    ]
    
    id_user = models.AutoField(primary_key=True)
    nama_user = models.CharField(max_length=100)
    password = models.CharField(max_length=255)  # nanti hashnya pake lib terpisah
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    
    class Meta:
        db_table = '2301020084_user'
    
    def __str__(self):
        return self.nama_user


# Tabel fakultas
class Fakultas(models.Model):
    id_fakultas = models.AutoField(primary_key=True)
    nama_fakultas = models.CharField(max_length=100)
    
    class Meta:
        db_table = '2301020084_fakultas'
    
    def __str__(self):
        return self.nama_fakultas


# Tabel jurusan - relasi ke fakultas
class Jurusan(models.Model):
    id_jurusan = models.AutoField(primary_key=True)
    nama_jurusan = models.CharField(max_length=100)
    fakultas = models.ForeignKey(Fakultas, on_delete=models.CASCADE, db_column='id_fakultas')
    
    class Meta:
        db_table = '2301020084_jurusan'
    
    def __str__(self):
        return self.nama_jurusan


# Tabel periode kuisioner - status aktif/nonaktif
class PeriodeKuisioner(models.Model):
    STATUS_CHOICES = [
        ('aktif', 'Aktif'),
        ('nonaktif', 'Nonaktif'),
    ]
    
    id_periode = models.AutoField(primary_key=True)
    keterangan = models.CharField(max_length=255)
    status_periode = models.CharField(max_length=20, choices=STATUS_CHOICES, default='aktif')
    
    class Meta:
        db_table = '2301020084_periode_kuisioner'
    
    def __str__(self):
        return self.keterangan


# Tabel penghubung pertanyaan dan periode
# ini buat handle pertanyaan yg beda2 tiap periode
class PertanyaanPeriodeKuisioner(models.Model):
    id_pertanyaan_periode_kuisioner = models.AutoField(primary_key=True)
    periode_kuisioner = models.ForeignKey(PeriodeKuisioner, on_delete=models.CASCADE, db_column='id_periode_kuisioner')
    id_pertanyaan = models.IntegerField()  # id dari tabel pertanyaan
    
    class Meta:
        db_table = '2301020084_pertanyaan_periode_kuisioner'


# Tabel jawaban mahasiswa
class Jawaban(models.Model):
    id_jawaban = models.AutoField(primary_key=True)
    nim = models.CharField(max_length=20)
    id_pertanyaan = models.IntegerField()
    id_pilihan_jawaban_pertanyaan = models.IntegerField()
    periode = models.ForeignKey(PeriodeKuisioner, on_delete=models.CASCADE, db_column='id_periode')
    
    class Meta:
        db_table = '2301020084_jawaban'
