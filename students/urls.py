from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('add-student/', views.add_student, name='add_student'),
    path('student-list/', views.student_list, name='student_list'),
]
