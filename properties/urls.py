from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'), 
    path('contact/', views.contact, name='contact'),
    path('about/',views.about,name='about_us'),
    path("login/", views.user_login, name="login"),
    path("register/", views.user_register, name="register"),
    path('profile/', views.profile, name='profile'),
    path("logout/",views.user_logout, name="logout"),
    path("post-property/", views.post_property, name="post_property"),
    path('find-agent/', views.find_agent, name='find_agent'),
    path('buy/', views.buy_homes, name='buy_homes'),
    path('sell/',views.sell, name="sell"),
    path("rentals/", views.rentals, name="rentals"),
    path('like-rental/<int:rental_id>/', views.like_rental, name='like_rental'),
    path('liked-rentals/',views. liked_rentals, name='liked_rentals'),
    path('plots/', views.plot_list, name='plot_list'),
    path('slider/', views.property_slider, name='property_slider'),
    path('rental_detail/',views.rental_detail,name='rental_detail'),
    path('contact_owner/',views.contact_owner,name='contact_owner'),
]


