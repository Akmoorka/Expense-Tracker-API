from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Account, Category, Transaction, Budget
from .serializers import (
    AccountSerializer, CategorySerializer,
    TransactionSerializer, BudgetSerializer
)
from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Sum, Q
from django.db.models.functions import TruncMonth
from .pagination import StandardPagination
from rest_framework.permissions import IsAuthenticated, AllowAny
from .serializers import RegisterSerializer

class AccountViewSet(viewsets.ModelViewSet):
    serializer_class = AccountSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Account.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)



class CategoryViewSet(viewsets.ModelViewSet):
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Category.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class TransactionViewSet(viewsets.ModelViewSet):
    serializer_class = TransactionSerializer
    permission_classes = [IsAuthenticated]
    pagination_class = StandardPagination

    def get_queryset(self):
        qs = Transaction.objects.filter(account__user=self.request.user)
        params = self.request.query_params
        if params.get('account'):
            qs = qs.filter(account_id=params['account'])
        if params.get('category'):
            qs = qs.filter(category_id=params['category'])
        if params.get('kind'):
            qs = qs.filter(kind=params['kind'])
        if params.get('date_from'):
            qs = qs.filter(date__gte=params['date_from'])
        if params.get('date_to'):
            qs = qs.filter(date__lte=params['date_to'])
        return qs

    def perform_create(self, serializer):
        account = serializer.validated_data.get('account')
        if account.user != self.request.user:
            from rest_framework.exceptions import PermissionDenied
            raise PermissionDenied("Это не ваш счёт")
        serializer.save()

class BudgetViewSet(viewsets.ModelViewSet):
    serializer_class = BudgetSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Budget.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

       
class ReportByCategoryView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        month = request.query_params.get('month')
        qs = Transaction.objects.filter(
            account__user=request.user,
            kind='expense'
        )
        if month:
            year, m = month.split('-')
            qs = qs.filter(date__year=year, date__month=m)

        data = (
            qs.values('category__name')
            .annotate(total=Sum('amount'))
            .order_by('-total')
        )
        return Response(data)

class ReportMonthlyView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        data = (
            Transaction.objects
            .filter(account__user=request.user)
            .annotate(m=TruncMonth('date'))
            .values('m', 'kind')
            .annotate(total=Sum('amount'))
            .order_by('m')
        )
        return Response(data)

class ReportBudgetView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        month = request.query_params.get('month')
        budgets = Budget.objects.filter(user=request.user)

        result = []
        for budget in budgets:
            qs = Transaction.objects.filter(
                account__user=request.user,
                category=budget.category,
                kind='expense'
            )
            if month:
                year, m = month.split('-')
                qs = qs.filter(date__year=year, date__month=m)

            spent = qs.aggregate(total=Sum('amount'))['total'] or 0
            remaining = budget.limit - spent

            result.append({
                'category': budget.category.name,
                'limit': budget.limit,
                'spent': spent,
                'over': spent > budget.limit,
                'remaining': remaining
            })

        return Response(result)
    

class RegisterView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'message': 'Пользователь создан'}, status=201)
        return Response(serializer.errors, status=400)