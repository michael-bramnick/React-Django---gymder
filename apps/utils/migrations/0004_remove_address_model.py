# Generated manually to remove Address model

from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('utils', '0003_auto_20191111_2107'),
    ]

    operations = [
        migrations.DeleteModel(
            name='Address',
        ),
    ]
