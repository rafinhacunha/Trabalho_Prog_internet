from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name='Jogo',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('titulo', models.CharField(max_length=150)),
                ('plataforma', models.CharField(max_length=80)),
                ('ano', models.IntegerField()),
                ('concluido', models.BooleanField(default=False)),
            ],
        ),
    ]
