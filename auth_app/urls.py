from django.urls import path,include
from .views import RegisterView,LoginView,LogoutView,UserListView,UserDetailView


urlpatterns = [
    path('register/', RegisterView.as_view(), name='register_list'),
    path('login/', LoginView.as_view(), name='login_list'),
    path('logout/', LogoutView.as_view(), name='logout_list'),
    path('user/',UserListView.as_view(), name='user_list'),
    path('user/<int:pk>/', UserDetailView.as_view(), name='user-detail'),

]