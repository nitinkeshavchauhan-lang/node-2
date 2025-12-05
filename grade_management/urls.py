"""
URL Configuration for Grade Management
"""

from django.urls import path
from grade_management import views

app_name = "grade_management"

urlpatterns = [
    # Grade card search and view
    path(
        "grade-cards/search/",
        views.search_grade_cards,
        name="search_grade_cards",
    ),
    # Linear Grade Card - Enriched View with detailed courses
    path(
        "linear-grade-card/<str:roll_number>/",
        views.linear_grade_card_view,
        name="linear_grade_card_view",
    ),
    # Download Grade Card as PDF
    path(
        "linear-grade-card/<str:roll_number>/download-pdf/",
        views.download_grade_card_pdf,
        name="download_grade_card_pdf",
    ),
]
