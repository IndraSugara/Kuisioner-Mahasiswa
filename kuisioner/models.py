# models.py
# import semua model dari file terpisah

# dari 2301020084
from .models_2301020084 import (
    User,
    Fakultas,
    Jurusan,
    PeriodeKuisioner,
    PertanyaanPeriodeKuisioner,
    Jawaban,
)

# dari 2301020082
from .models_2301020082 import (
    Prodi,
    Pertanyaan,
    PilihanJawabanPertanyaan,
    Mahasiswa,
)

__all__ = [
    'User', 'Fakultas', 'Jurusan', 'PeriodeKuisioner', 
    'PertanyaanPeriodeKuisioner', 'Jawaban',
    'Prodi', 'Pertanyaan', 'PilihanJawabanPertanyaan', 'Mahasiswa',
]
