from django.urls import path
from hub import views


app_name = 'hub'

urlpatterns = [
    path('', views.index_view, name='index'),
    path('department/<int:department_id>/', views.department_courses_view, name='department_courses'),
    path('course/<int:course_id>/', views.upload_document_view, name='upload_document'),
    path('profile/', views.profile_view, name='profile'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('signup/', views.signup_view, name='signup'),
]