# urls_2301020084.py
# routing buat login, admin, sama pimpinan

from django.urls import path
from . import views_2301020084 as views

urlpatterns_2301020084 = [
    # login/logout
    path('', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    
    # admin pages
    path('admin-panel/', views.admin_dashboard, name='admin_dashboard'),
    path('admin-panel/users/', views.admin_users, name='admin_users'),
    path('admin-panel/fakultas/', views.admin_fakultas, name='admin_fakultas'),
    path('admin-panel/jurusan/', views.admin_jurusan, name='admin_jurusan'),
    
    # pimpinan
    path('pimpinan/', views.pimpinan_dashboard, name='pimpinan_dashboard'),
    path('pimpinan/summary/<int:id_periode>/', views.pimpinan_summary, name='pimpinan_summary'),
]
