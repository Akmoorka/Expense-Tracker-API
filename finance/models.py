from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Account(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='accounts')
    name = models.CharField(max_length=100)
    currency = models.CharField(max_length=3, default="KGS")

    def __str__(self):
        return f"{self.name} ({self.currency}) — {self.user.username}"


class Category(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='categories')
    name = models.CharField(max_length=100)
    kind = models.CharField(choices=[('income', 'Income'), ('expense', 'Expense')])

    def __str__(self):
        return f"{self.name} [{self.kind}]"


class Transaction(models.Model):
    account = models.ForeignKey(Account, on_delete=models.CASCADE, related_name='transactions')
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name='transactions')
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    kind = models.CharField(choices=[('income', 'Income'), ('expense', 'Expense')])
    date = models.DateField()
    note = models.CharField(max_length=255, blank=True)


    class Meta:
        ordering = ['-date', '-id']

    def __str__(self):
        return f"{self.kind} {self.amount} — {self.account.name} ({self.date})"


class Budget(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='budgets')
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    month = models.DateField()
    limit = models.DecimalField(max_digits=12, decimal_places=2)


    def __str__(self):
        return f"Бюджет {self.category.name} — {self.month.strftime('%Y-%m')} ({self.limit})"