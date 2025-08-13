from django.urls import path
from .views import NewsRetrieveView, NewsUpdateView, NewsDeleteView

urlpatterns = [
    path('news/<int:pk>/', NewsRetrieveView.as_view(), name='news-retrieve'),
    path('news/<int:pk>/update/', NewsUpdateView.as_view(), name='news-update'),
    path('news/<int:pk>/delete/', NewsDeleteView.as_view(), name='news-delete'),
]
