from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib.admin.views.decorators import staff_member_required
from django.http import HttpResponseForbidden
from .models import Member, Pembayaran
from .forms import MemberForm, PembayaranForm
from django import forms
from django.contrib import messages

# ========== DASHBOARD ==========
@login_required
def dashboard(request):
    try:
        member = Member.objects.get(email=request.user.email)
        if request.user.is_staff:
            members = Member.objects.all()
            pembayaran = Pembayaran.objects.all()
            return render(request, 'dashboard.html', {
                'members': members,
                'pembayaran': pembayaran
            })
        else:
            pembayaran = Pembayaran.objects.filter(member=member)
            return render(request, 'profil_member.html', {
                'member': member,
                'pembayaran_list': pembayaran
            })
    except Member.DoesNotExist:
        Member.objects.create(
            nama=request.user.get_full_name() or request.user.username,
            email=request.user.email,
            nomor_hp='-',
            status='nonaktif',
        )
        return redirect('dashboard')


# ========== LOGIN ==========
def login_member(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')
        else:
            return render(request, 'login.html', {'error': 'Username atau password salah'})
    return render(request, 'login.html')


# ========== LOGOUT ==========
def logout_member(request):
    logout(request)
    return redirect('login_member')


@staff_member_required
def tambah_member(request):
    if request.method == 'POST':
        form = MemberForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, '✅ Berhasil menambahkan member!')  # ✅ Ini bagian penting
            return redirect('tambah_member')  # Tetap di form tambah
    else:
        form = MemberForm()
    return render(request, 'tambah_member.html', {'form': form})
# ========== TAMBAH PEMBAYARAN ==========
@login_required
def tambah_pembayaran(request):
    user = request.user

    if user.is_staff:
        if request.method == 'POST':
            form = PembayaranForm(request.POST)
            if form.is_valid():
                form.save()
                messages.success(request, '✅ Berhasil menambahkan pembayaran!')
                return redirect('tambah_pembayaran')  # Redirect ke form ini lagi
        else:
            form = PembayaranForm()
        return render(request, 'tambah_pembayaran.html', {'form': form})

    else:
        try:
            member = Member.objects.get(email=user.email)
        except Member.DoesNotExist:
            return render(request, 'not_registered.html')

        if request.method == 'POST':
            form = PembayaranForm(request.POST)
            if form.is_valid():
                pembayaran = form.save(commit=False)
                pembayaran.member = member
                pembayaran.save()
                messages.success(request, '✅ Pembayaran berhasil ditambahkan!')
                return redirect('tambah_pembayaran')
        else:
            form = PembayaranForm()
        return render(request, 'tambah_pembayaran.html', {'form': form})
# ========== PROFIL MEMBER ==========
@login_required
def profil_member(request, member_id):
    member = get_object_or_404(Member, id=member_id)
    pembayaran = Pembayaran.objects.filter(member=member)
    return render(request, 'profil_member.html', {
        'member': member,
        'pembayaran_list': pembayaran
    })


# ========== EDIT STATUS ==========
class UpdateStatusForm(forms.ModelForm):
    class Meta:
        model = Member
        fields = ['status']

@login_required
def edit_status(request, member_id):
    member = get_object_or_404(Member, id=member_id)
    form = UpdateStatusForm(request.POST or None, instance=member)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('dashboard')
    return render(request, 'edit_status.html', {'form': form, 'member': member})


# ========== CETAK KARTU ==========
@staff_member_required
def cetak_kartu_member(request, member_id):
    member = get_object_or_404(Member, id=member_id)
    return render(request, 'cetak_kartu.html', {'member': member})


# ========== STATUS MEMBER ==========
@login_required
def status_member(request):
    try:
        member = Member.objects.get(email=request.user.email)
    except Member.DoesNotExist:
        return render(request, 'status_member.html', {
            'error': 'Akun ini belum terdaftar sebagai member.'
        })
    pembayaran = Pembayaran.objects.filter(member=member)
    return render(request, 'status_member.html', {
        'member': member,
        'pembayaran': pembayaran
    })
