from rest_framework import serializers
from .models import Account, Category, Transaction, Budget
from django.db.models import Sum, Q


class AccountSerializer(serializers.ModelSerializer):
    balance = serializers.SerializerMethodField()


    class Meta:
        model = Account
        fields = ['id', 'name', 'currency', 'balance']


    def get_balance(self, obj):
        result = obj.transactions.aggregate(
            inc=Sum('amount', filter=Q(kind='income')),
            exp=Sum('amount', filter=Q(kind='expense'))
        )
        income = result['inc'] or 0
        expense = result['exp'] or 0
        return income - expense


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'kind']


class TransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transaction
        fields = ['id', 'account', 'category', 'amount', 'kind', 'date', 'note']
    def validate_amount(self, value):
        if value <= 0:
            raise serializers.ValidationError("Сумма должна быть больше 0")
        return value


    def validate(self, data):
        category = data.get('category')
        kind = data.get('kind')
        if category and kind:
            if category.kind != kind:
                raise serializers.ValidationError(
                    "Не совпадает"
                )
        return data


class BudgetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Budget
        fields = ['id', 'category', 'month', 'limit']