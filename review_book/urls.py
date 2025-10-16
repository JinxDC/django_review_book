from django.urls import path
from review_book.views import home


urlpatterns = [
    path('', home, name = 'home'),
    # path('review', review ,name = 'review')
]