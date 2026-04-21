from django.urls import path

from .config import comment_delete
from .views import *
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', MainPage.as_view(), name='main'),
    path('menu/', MenuPage.as_view(), name='menu'),
    path('menu/category/<slug:slug>/', MenuPage.as_view(), name='menu_by_category'),
    path('menu/<slug:slug>/', ProductDetail.as_view(), name='product_detail'),
    path('news/', NewsPage.as_view(), name='news'),
    path('news/<slug:slug>/', NewsDetail.as_view(), name='news_detail'),
    path('branches/', BranchesPage.as_view(), name='branches'),
    path('login/', login_user_view, name='login'),
    path('logout/', logout_user_view, name='logout'),
    path('register/', register_user_view, name='register'),
    path('comment/save/', comment_save, name='comment_save'),
    path('comment/update/<int:pk>/', CommentUpdate.as_view(), name='comment_update'),
    path('comment/delete/<int:pk>/', comment_delete, name='comment_delete'),
]
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
handler404 = 'MyCafe.views.page_not_found'
