from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('tambah/', views.tambah_member, name='tambah_member'),
    path('bayar/', views.tambah_pembayaran, name='tambah_pembayaran'),
    path('profil/<int:member_id>/', views.profil_member, name='profil_member'),
    path('edit-status/<int:member_id>/', views.edit_status, name='edit_status'),
    path('login-member/', views.login_member, name='login_member'),
    path('logout-member/', views.logout_member, name='logout_member'),
    path('cetak-kartu/<int:member_id>/', views.cetak_kartu_member, name='cetak_kartu_member'),
    path('status-member/', views.status_member, name='status_member'),
]
