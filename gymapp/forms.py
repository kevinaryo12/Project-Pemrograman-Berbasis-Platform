from django import forms
from .models import Member, Pembayaran

class MemberForm(forms.ModelForm):
    class Meta:
        model = Member
        fields = ['nama', 'email', 'nomor_hp', 'status']

class PembayaranForm(forms.ModelForm):
    class Meta:
        model = Pembayaran
        fields = ['member', 'bulan', 'jumlah', 'keterangan']
