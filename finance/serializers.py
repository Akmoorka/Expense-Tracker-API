from rest_framework import serializers
from .models import Account, Category, Transaction, Budget
from django.db.models import Sum, Q
from django.contrib.auth.models import User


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
        request = self.context.get('request')
        account = data.get('account')
        category = data.get('category')
        kind = data.get('kind')

        if account and request and account.user != request.user:
            raise serializers.ValidationError("Это не ваш счёт")
        
        if category and request and category.user != request.user:
            raise serializers.ValidationError("Это не ваша категория")
        
        if category and kind and category.kind != kind:
            raise serializers.ValidationError("Вид транзакции не совпадает с категорией")
        
        return data

class BudgetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Budget
        fields = ['id', 'category', 'month', 'limit']
    def validate(self, data):
        request = self.context.get('request')
        category = data.get('category')
        if category and request and category.user != request.user:
            raise serializers.ValidationError("Это не ваша категория")
        return data
    

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'password']

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            password=validated_data['password']
        )
        return user