
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index,name="index"),
    path('about/', views.about,name="about"),
    path('register/', views.register, name='register'),
    path('login/', views.login, name='login'),
    path('login_action/', views.login_action, name='login_action'),
    path('user_home/', views.user_home, name='user_home'),
    path('admin_home/', views.admin_home, name='admin_home'),
    path('police_home/', views.police_home, name='police_home'),
    path('common_logout/', views.common_logout, name='common_logout'),
    path('police_profile/', views.police_profile, name='police_profile'),

    path('news/', views.news, name='news'),
    path('news_list/', views.news_list, name='news_list'),
    path('news_delete/', views.news_delete, name='news_delete'),
    path('news_editpage/', views.news_editpage, name='news_editpage'),
    path('news_edit/', views.news_edit, name='news_edit'),
    path('news_police/', views.news_police, name='news_police'),
    path('news_user/', views.news_user, name='news_user'),

    path('police_register/', views.police_register, name='police_register'),
    path('police_list/', views.police_list, name='police_list'),
    path('police_delete/', views.police_delete, name='police_delete'),

    path('add_vehicle/', views.add_vehicle, name='add_vehicle'),
    path('my_vehicle/', views.my_vehicle, name='my_vehicle'),

    path('add_challan/', views.add_challan, name='add_challan'),
    path('get-vehicle-details/', views.get_vehicle_details, name='get_vehicle_details'),
    path('challan_history/', views.challan_history, name='challan_history'),
    path('my_challan/', views.my_challan, name='my_challan'),
    path('pay_challan/', views.pay_challan, name='pay_challan'),

    path('add_traffic_rule/', views.add_traffic_rule, name='add_traffic_rule'),
    path('rules_list/', views.rules_list, name='rules_list'),
    path('rules_user/', views.rules_user, name='rules_user'),
    path('delete_rule/', views.delete_rule, name='delete_rule'),










    
]
