"""
Management command to initialize database with FTTK data
Created by: 2301020084 & 2301020082
"""

from django.core.management.base import BaseCommand
from kuisioner.models import User, Fakultas, Jurusan, Prodi


class Command(BaseCommand):
    help = 'Initialize database with FTTK data and default admin user'

    def handle(self, *args, **options):
        # Create default admin user
        if not User.objects.filter(nama_user='admin').exists():
            User.objects.create(
                nama_user='admin',
                password='admin123',
                role='admin'
            )
            self.stdout.write(self.style.SUCCESS('Created admin user: admin/admin123'))
        
        # Create pimpinan user
        if not User.objects.filter(nama_user='pimpinan').exists():
            User.objects.create(
                nama_user='pimpinan',
                password='pimpinan123',
                role='pimpinan'
            )
            self.stdout.write(self.style.SUCCESS('Created pimpinan user: pimpinan/pimpinan123'))
        
        # Create FTTK Fakultas
        fakultas, created = Fakultas.objects.get_or_create(
            nama_fakultas='FTTK (Fakultas Teknologi dan Teknik Kelautan)'
        )
        if created:
            self.stdout.write(self.style.SUCCESS('Created Fakultas FTTK'))
        
        # Create Jurusan
        jurusan_data = [
            'Jurusan Teknik Elektro dan Informatika',
            'Jurusan Teknik Industri Maritim',
            'Jurusan Teknik Sipil dan Arsitektur',
        ]
        
        jurusan_objects = {}
        for nama in jurusan_data:
            jurusan, created = Jurusan.objects.get_or_create(
                nama_jurusan=nama,
                fakultas=fakultas
            )
            jurusan_objects[nama] = jurusan
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created Jurusan: {nama}'))
        
        # Create Prodi
        prodi_data = {
            'Jurusan Teknik Elektro dan Informatika': [
                'Teknik Informatika',
                'Teknik Elektro',
                'Sistem Informasi',
            ],
            'Jurusan Teknik Industri Maritim': [
                'Teknik Industri',
                'Teknik Mesin',
                'Teknik Perkapalan',
            ],
            'Jurusan Teknik Sipil dan Arsitektur': [
                'Teknik Sipil',
                'Arsitektur',
                'Teknik Lingkungan',
            ],
        }
        
        for jurusan_nama, prodi_list in prodi_data.items():
            jurusan = jurusan_objects[jurusan_nama]
            for prodi_nama in prodi_list:
                prodi, created = Prodi.objects.get_or_create(
                    nama_prodi=prodi_nama,
                    jurusan=jurusan
                )
                if created:
                    self.stdout.write(self.style.SUCCESS(f'Created Prodi: {prodi_nama}'))
        
        self.stdout.write(self.style.SUCCESS('\n=== Database initialization completed! ==='))
        self.stdout.write(self.style.SUCCESS('Login credentials:'))
        self.stdout.write(self.style.SUCCESS('  Admin: admin / admin123'))
        self.stdout.write(self.style.SUCCESS('  Pimpinan: pimpinan / pimpinan123'))
