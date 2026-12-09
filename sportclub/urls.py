from django.urls import path, include
from django.contrib.auth import views as auth_views
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register('sportclub', views.AthleteViewSet)

urlpatterns = [
    path('', views.athlete_list, name='home'),
    path('athletes/', views.athlete_list, name='athlete_list'),
    path('athletes-cbv/', views.AthleteListView.as_view(), name='athlete_list_cbv'),
    path('athletes/<int:id>/', views.athlete_detail, name='athlete_detail'),
    path('athletes/add/', views.athlete_create, name='athlete_create'),
    path('athletes/<int:id>/edit/', views.athlete_update, name='athlete_update'),
    path('athletes/<int:pk>/delete/', views.athlete_delete, name='athlete_delete'),

    # Shaxsiy kabinet, Ro'yxatdan o'tish va Login/Logout manzillari:
    path('my-profile/', views.my_profile, name='my_profile'),
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='sportclub/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),

    # DRF API manzillari:
    path('api/', include(router.urls)),
]