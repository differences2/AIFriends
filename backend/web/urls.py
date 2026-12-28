from django.urls import path

from web.views.index import index
from web.views.user.login import LoginView
from web.views.user.logout import LogoutView
from web.views.user.refresh_token import RefreshTokenView
from web.views.user.register import RegisterView

urlpatterns = [
	path('api/user/account/login/', LoginView.as_view()),
	path('api/user/account/logout/', LogoutView.as_view()),
	path('api/user/account/register/', RegisterView.as_view()),
	path('api/user/account/refresh_token/', RefreshTokenView.as_view()),
    path('', index)
]
