from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True
    dependencies = []

    operations = [
        migrations.CreateModel(
            name='Book',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=200, verbose_name='Kitob nomi')),
                ('author', models.CharField(max_length=100, verbose_name='Muallif')),
                ('genre', models.CharField(
                    choices=[
                        ('roman', 'Roman'), ('detektiv', 'Detektiv'),
                        ('fantastika', 'Fantastika'), ('tarix', 'Tarixiy'),
                        ('ilmiy', 'Ilmiy'), ('boshqa', 'Boshqa'),
                    ],
                    default='boshqa', max_length=50, verbose_name='Janr'
                )),
                ('price', models.DecimalField(decimal_places=2, max_digits=8, verbose_name="Narxi (so'm)")),
                ('year', models.IntegerField(verbose_name='Yili')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
            options={'verbose_name': 'Kitob', 'verbose_name_plural': 'Kitoblar', 'ordering': ['title']},
        ),
    ]
