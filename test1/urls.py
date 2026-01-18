from django.urls import path
from . import views
from .views import index

urlpatterns=[
    path('',views.index,name='index'),
    path('detail/<int:id>/', views.detail_house, name='detail_house'),
    path('create/',views.create_house,name='create_house'),
    path('update/<int:id>/',views.update_house, name='update'),
    path('delete/<int:id>',views.delete,name='delete')

]