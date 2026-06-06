
from django.urls import path
from leeds.views import *


urlpatterns = [
    
    
    # path('',homepview),
    
    path('student/list2',studentlistokview.as_view(),name="slistok"),
    path('add',addstudentview.as_view(),name="saddok"),
    path('edit/<int:sid>',editstudentview.as_view(),name="sedit"),
    path('delete',deletestudentview.as_view(),name="stdelete"),
    path('delete/<int:sid>',deletestudentview.as_view(),name="stdelete"),
    path('dashboard/', DashboardView.as_view(), name='dashboard'),


    
]
