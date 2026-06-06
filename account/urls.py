from django.urls import path
from account.views import *

urlpatterns=[
    path('signup',usersignupview.as_view(),name="signup"),
    path('signin',usersigninview.as_view(),name="signin"),
    path('signout',logoutview.as_view(),name="signout")

]