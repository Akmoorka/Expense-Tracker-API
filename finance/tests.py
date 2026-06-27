from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework import status
from .models import Account, Category, Transaction
# Create your tests here.

class FinanceTests(TestCase):

    def setUp(self):
        self.user1 = User.objects.create_user(
            username='user1', password='pass1234'
        )
        self.user2 = User.objects.create_user(
            username='user2', password='pass1234'
        )

        self.client1 = APIClient()
        self.client2 = APIClient()

        self.client1.force_authenticate(user=self.user1)
        self.client2.force_authenticate(user=self.user2)

        self.account1 = Account.objects.create(
            user=self.user1,
            name='Карта',
            currency='KGS'
        )

        self.account2 = Account.objects.create(
            user=self.user2,
            name='Наличные',
            currency='KGS'
        )

    def test_unauthorized_returns_401(self):
        client = APIClient()
        response = client.get('/api/accounts/')
        self.assertIn(
            response.status_code,[status.HTTP_401_UNAUTHORIZED, status.HTTP_403_FORBIDDEN]
        )

    def test_user_sees_only_own_accounts(self):
        response = self.client1.get('/api/accounts/')
        data = response.json()
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]['name'], 'Карта')

    def test_amount_zero_returns_400(self):
        category = Category.objects.create(
            user=self.user1,
            name='Еда',
            kind='expense'
        )
        response = self.client1.post('/api/transactions/', {
            'account': self.account1.id,
            'category': category.id,
            'amount': '0.00',
            'kind': 'expense',
            'date': '2026-06-01',
            'note': ''
        })
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_balance_is_correct(self):
        category = Category.objects.create(
            user=self.user1,
            name='Зарплата',
            kind='income'
        )
        Transaction.objects.create(
            account=self.account1,
            category=category,
            amount=1000,
            kind='income',
            date='2026-06-01'
        )
        response = self.client1.get(f'/api/accounts/{self.account1.id}/')
        data = response.json()
        self.assertEqual(data['balance'], 1000)
        
        
def test_kind_mismatch_returns_400(self):
    category = Category.objects.create(
        user=self.user1, name='Зарплата', kind='income'
    )
    response = self.client1.post('/api/transactions/', {
        'account': self.account1.id,
        'category': category.id,
        'amount': '500.00',
        'kind': 'expense',  # не совпадает с категорией
        'date': '2026-06-01',
    })
    self.assertEqual(response.status_code, 400)

def test_by_category_report(self):
    category = Category.objects.create(
        user=self.user1, name='Еда', kind='expense'
    )
    Transaction.objects.create(
        account=self.account1, category=category,
        amount=500, kind='expense', date='2026-06-01'
    )
    response = self.client1.get('/api/reports/by-category/?month=2026-06')
    self.assertEqual(response.status_code, 200)

def test_budget_over(self):
    from .models import Budget
    category = Category.objects.create(
        user=self.user1, name='Еда', kind='expense'
    )
    Budget.objects.create(
        user=self.user1, category=category,
        month='2026-06-01', limit=1000
    )
    Transaction.objects.create(
        account=self.account1, category=category,
        amount=1200, kind='expense', date='2026-06-01'
    )
    response = self.client1.get('/api/reports/budget/?month=2026-06')
    self.assertEqual(response.json()[0]['over'], True)