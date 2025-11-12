from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=20)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    image = models.ImageField(upload_to='category/', blank=True)

    class Meta:
        verbose_name = 'Категория'
        ordering = ['name']

    def __str__(self):
        return self.name


class Ingredient(models.Model):
    name = models.CharField(max_length=20)

    class Meta:
        verbose_name = 'Ингредиенты в блюде'
        ordering = ['name']

    def __str__(self):
        return self.name


class Dish(models.Model):
    GRAMS = 'г'
    MILLILITERS = 'мл'
    UNITS = [
        (GRAMS, 'граммы'),
        (MILLILITERS, 'миллилитры')
    ]

    name = models.CharField(max_length=20, verbose_name='Название блюда')
    description = models.TextField(verbose_name='Описание')
    price = models.PositiveSmallIntegerField(verbose_name='Цена')
    weight = models.IntegerField(verbose_name='вес/объем')
    unit = models.CharField(max_length=2, choices=UNITS,
                            verbose_name='единица измерения')  # г или мл
    category = models.ForeignKey(Category, on_delete=models.CASCADE,
                                 verbose_name='Категория')
    ingredient = models.ManyToManyField(Ingredient, verbose_name='Ингрединеты')
    image = models.ImageField(upload_to='dish/', blank=True)

    class Meta:
        verbose_name = 'Блюда'
        ordering = ['name']

    def __str__(self):
        return self.name
