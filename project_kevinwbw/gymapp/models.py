from django.db import models
from django.contrib.auth.models import User

class Member(models.Model):
    STATUS_CHOICES = [
        ('aktif', 'Aktif'),
        ('nonaktif', 'Nonaktif'),
        ('ditangguhkan', 'Ditangguhkan'),
    ]
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    nama = models.CharField(max_length=100)
    email = models.EmailField()
    nomor_hp = models.CharField(max_length=15)
    tanggal_bergabung = models.DateField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='aktif')

    def __str__(self):
        return self.nama

class Pembayaran(models.Model):
    member = models.ForeignKey(Member, on_delete=models.CASCADE)
    bulan = models.CharField(max_length=20)
    tanggal_bayar = models.DateField(auto_now_add=True)
    jumlah = models.DecimalField(max_digits=10, decimal_places=2)
    keterangan = models.TextField(blank=True)

    def __str__(self):
        return f"{self.member.nama} - {self.bulan}"
