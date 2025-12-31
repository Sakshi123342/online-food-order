from django.contrib import admin
from django.urls import path
from ClgProjectApp import views

urlpatterns = [
    path('foodie/',views.foodie,name="foodie"),
    path('index/',views.index,name="index"),
    path('menu/',views.menu,name="menu"),
    path('services/',views.services,name="services"),
    path('aboutus/',views.aboutus,name="aboutus"),
    path('contact/',views.contact,name="contact"),
    path('contact2/',views.contact2,name="contact2"),
    path('signup/',views.signup,name="signup"),
    path('login/',views.login_user,name="login"),
    path('logout/',views.logout_user,name="logout"),
    path('show_user/',views.show_user,name="show_user"),
    path('update/<int:id>/',views.update_user,name="update"),
    path('delete/<int:id>/',views.delete_user,name="delete"),
    # path('create_order/', views.create_order, name='create_order'),         # create and return order id & qr link
    # path('confirm_payment/', views.confirm_payment, name='confirm_payment'), # user confirms they paid (POST)
    path('admin/', admin.site.urls),
]
