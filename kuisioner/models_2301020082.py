# models_2301020082.py
# dibuat oleh 2301020082

from django.db import models
from .models_2301020084 import User, Jurusan


# Tabel prodi - ada kaprodi sama jurusannya
class Prodi(models.Model):
    id_prodi = models.AutoField(primary_key=True)
    nama_prodi = models.CharField(max_length=100)
    user_kaprodi = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, db_column='id_user_kaprodi')
    jurusan = models.ForeignKey(Jurusan, on_delete=models.CASCADE, db_column='id_jurusan')
    
    class Meta:
        db_table = '2301020082_prodi'
    
    def __str__(self):
        return self.nama_prodi


# Tabel pertanyaan kuisioner
class Pertanyaan(models.Model):
    id_pertanyaan = models.AutoField(primary_key=True)
    pertanyaan = models.TextField()
    prodi = models.ForeignKey(Prodi, on_delete=models.CASCADE, db_column='id_prodi')
    
    class Meta:
        db_table = '2301020082_pertanyaan'
    
    def __str__(self):
        return self.pertanyaan[:50]


# Pilihan jawaban buat pertanyaan (pilihan ganda)
class PilihanJawabanPertanyaan(models.Model):
    id_pilihan_jawaban = models.AutoField(primary_key=True)
    deskripsi_pilihan = models.CharField(max_length=255)
    pertanyaan = models.ForeignKey(Pertanyaan, on_delete=models.CASCADE, db_column='id_pertanyaan', related_name='pilihan_jawaban')
    
    class Meta:
        db_table = '2301020082_pilihan_jawaban_pertanyaan'
    
    def __str__(self):
        return self.deskripsi_pilihan


# Tabel mahasiswa
# pake OneToOneField biar 1 user cuma bisa 1 mahasiswa
class Mahasiswa(models.Model):
    nim = models.CharField(max_length=20, primary_key=True)
    nama_mahasiswa = models.CharField(max_length=100)
    user = models.OneToOneField(User, on_delete=models.CASCADE, db_column='id_user', null=True, blank=True)
    prodi = models.ForeignKey(Prodi, on_delete=models.CASCADE, db_column='id_prodi', null=True, blank=True)
    
    class Meta:
        db_table = '2301020082_mahasiswa'
    
    def __str__(self):
        return f"{self.nim} - {self.nama_mahasiswa}"
