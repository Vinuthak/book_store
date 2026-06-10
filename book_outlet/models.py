from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.urls import reverse
from django.utils.text import slugify

# Create your models here.


class Country(models.Model):
    name = models.CharField(max_length=50)
    code = models.CharField(max_length=2)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = "Countries"


class Address(models.Model):
    street = models.CharField(max_length=50)
    postal_code = models.CharField(max_length=5)
    city = models.CharField(max_length=50)
    # country = models.ForeignKey(Country, on_delete=models.CASCADE, null=True)

    def __str__(self):
        return f"{self.street}, {self.postal_code} {self.city}"

    class Meta:
        verbose_name_plural = "Addresses"


class Author(models.Model):
    firstName = models.CharField(max_length=50)
    lastName = models.CharField(max_length=50)
    address = models.OneToOneField(Address, on_delete=models.CASCADE, null=True)

    def __full_name__(self):
        return f"{self.firstName} {self.lastName}"

    def __str__(self):
        return self.__full_name__()


class Book(models.Model):
    title = models.CharField(max_length=50)
    rating = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    author = models.ForeignKey(
        Author, on_delete=models.CASCADE, null=True, related_name="books"
    )
    published_countries = models.ManyToManyField(Country)
    is_bestelling = models.BooleanField(default=False)
    slug = models.SlugField(default="", blank=True, db_index=True)

    def __str__(self):
        return f"{self.title} - ({self.rating}), written by ({self.author})"

    def get_absolute_url(self):
        return reverse("book_detail", args=[self.slug])
