from rest_framework.routers import DefaultRouter
from django.urls import path
from .views import (
    AccountViewSet, CategoryViewSet,
    TransactionViewSet, BudgetViewSet,
    ReportByCategoryView, ReportMonthlyView, ReportBudgetView
)
from .views import RegisterView


router = DefaultRouter()
router.register('accounts', AccountViewSet, basename='account')
router.register('categories', CategoryViewSet, basename='category')
router.register('transactions', TransactionViewSet, basename='transaction')
router.register('budgets', BudgetViewSet, basename='budget')

urlpatterns = router.urls + [
    path('reports/by-category/', ReportByCategoryView.as_view()),
    path('reports/monthly/', ReportMonthlyView.as_view()),
    path('reports/budget/', ReportBudgetView.as_view()),
    path('register/', RegisterView.as_view()),
]