from django.urls import path
from .views import *

urlpatterns = [
    path('', index, name='home'),
    path('addpage/', AddPage.as_view(), name='add_page'),
    path('edit/<slug:slug>/', editpost, name='edit'),
    path('category/<slug:cat_slug>', QuoteCategory.as_view(), name='category'),
    path('like/<slug:slug>/', like, name='like'),
    path('dislike/<slug:slug>/', dislike, name='dislike')
]
