
import django.db.models.deletion
from django.db import migrations, models

import users.storage


class Migration(migrations.Migration):

    dependencies = [
        ('users', '0011_user_terms_accepted_user_terms_accepted_at'),
    ]

    operations = [
        migrations.AddField(
            model_name='technicianprofile',
            name='document',
            field=models.FileField(
                blank=True,
                default='',
                storage=users.storage.PrivateDocumentStorage(),
                upload_to='technician_documents/',
            ),
        ),
    ]
