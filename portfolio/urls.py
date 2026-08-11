from django.urls import path
from . import views

urlpatterns = [

    path(
        "",
        views.portfolio_list,
        name="portfolio_list",
    ),

    path(
        "add/",
        views.add_holding,
        name="add_holding",
    ),

    path(
        "edit/<int:pk>/",
        views.edit_holding,
        name="edit_holding",
    ),

    path(
        "delete/<int:pk>/",
        views.delete_holding,
        name="delete_holding",
    ),

    path(
        "advisor/",
        views.ai_advisor,
        name="ai_advisor",
    ),
    path(
    "news/",
    views.portfolio_news,
    name="portfolio_news",
),

]