from django.conf import settings
from django.db import models


class Category(models.Model):
    name = models.CharField(max_length = 100, unique = True)

    def __str__(self):
        return self.name


class Portfolio(models.Model):
    title = models.CharField(max_length = 200)
    description = models.TextField()
    category = models.ForeignKey(Category, on_delete = models.PROTECT)  # so that if there's existing portfolio inside category, it cannot be deleted
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete = models.CASCADE) # if Author gets deleted so should his portfolios too
    start_date = models.DateField()
    target_date = models.DateField()
    invested_capital = models.DecimalField(max_digits = 9, decimal_places = 2)
    monthly_contribution = models.DecimalField(max_digits = 6, decimal_places = 2)
    risk_tolerance = models.PositiveSmallIntegerField(
        choices = [
            (1, '1 - Very low'),
            (2, '2 - Low'),
            (3, '3 - Moderate'),
            (4, '4 - High'),
            (5, '5 - Very high'),
        ]
    )
    created_at =  models.DateTimeField(auto_now_add = True)

    def __str__(self):
        return self.title

    def like_count(self):
        total = 0
        for like in self.like_set.all():
            total += 1
        return total

    def comment_count(self):
        total = 0
        for comment in self.comment_set.all():
            total += 1
        return total


class Holding(models.Model):
    portfolio = models.ForeignKey(
        Portfolio,
        on_delete = models.CASCADE,
        related_name = 'holdings',
    )
    ticker = models.CharField(max_length = 15)
    weight = models.DecimalField(max_digits = 5, decimal_places = 2)

    def clean(self):
        self.ticker = self.ticker.strip().upper()

    def __str__(self):
        return self.ticker

class Comment(models.Model):
    portfolio = models.ForeignKey(Portfolio, on_delete = models.CASCADE)
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete = models.CASCADE)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add = True)

    def __str__(self):
        return self.text

class Like(models.Model):
    portfolio = models.ForeignKey(Portfolio, on_delete = models.CASCADE)
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete = models.CASCADE)

    def __str__(self):
        return f'{self.author} liked {self.portfolio}'


def get_liked_portfolio_ids(user):
    liked_ids = []
    if user.is_authenticated:
        for like in Like.objects.filter(author=user):
            liked_ids.append(like.portfolio_id)
    return liked_ids
