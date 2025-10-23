# Generated manually to remove personal information

from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('users', '0003_user_tags'),
    ]

    operations = [
        migrations.RemoveField(
            model_name='user',
            name='email',
        ),
        migrations.RemoveField(
            model_name='user',
            name='first_name',
        ),
        migrations.RemoveField(
            model_name='user',
            name='last_name',
        ),
        migrations.RemoveField(
            model_name='user',
            name='username',
        ),
        migrations.RemoveField(
            model_name='user',
            name='address',
        ),
        migrations.AddField(
            model_name='user',
            name='identifier',
            field=models.CharField(max_length=50, unique=True, null=False, blank=False),
        ),
    ]
