from django.db import models


class Book(models.Model):
    title = models.CharField(max_length=200, verbose_name="Kitob nomi")
    author = models.CharField(max_length=100, verbose_name="Muallif")
    genre = models.CharField(max_length=50, verbose_name="Janr", choices=[
        ('roman', 'Roman'),
        ('detektiv', 'Detektiv'),
        ('fantastika', 'Fantastika'),
        ('tarix', 'Tarixiy'),
        ('ilmiy', 'Ilmiy'),
        ('boshqa', 'Boshqa'),
    ], default='boshqa')
    price = models.DecimalField(max_digits=8, decimal_places=2, verbose_name="Narxi (so'm)")
    year = models.IntegerField(verbose_name="Yili")
    pdf_file = models.FileField(upload_to='books/pdfs/', verbose_name="PDF fayl", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Kitob"
        verbose_name_plural = "Kitoblar"
        ordering = ['title']

    def __str__(self):
        return f"{self.title} — {self.author}"
