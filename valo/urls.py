from django.urls import path
from . import views

app_name = 'valo'

urlpatterns = [
    path('', views.IndexView.as_view(), name = 'index'),
    path('post/', views.CreateMapView.as_view(), name = 'post'),
    path('post_done/', views.PostSuccessView.as_view(), name = 'post_done'),
    path('map/<int:category>', views.CategoryView.as_view(), name = 'valo_cat'),
    path('user-list/<int:user>', views.UserView.as_view(), name = 'user_list'),
    path('valo-detail/<int:pk>', views.DetailView.as_view(), name = 'valo_detail'),
    path('mypage/', views.MypageView.as_view(), name = 'mypage'),
    path('valo/<int:pk>/delete/', views.ValoDeleteView.as_view(), name = 'valo_delete'),
]