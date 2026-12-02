from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion
import django.core.validators

class Migration(migrations.Migration):
    initial = True
    dependencies = [migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [
        migrations.CreateModel(name='Profile', fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('photo', models.ImageField(blank=True, null=True, upload_to='profile_photos/')), ('user', models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name='profile', to=settings.AUTH_USER_MODEL))]),
        migrations.CreateModel(name='Workshop', fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('title', models.CharField(max_length=200)), ('speaker_name', models.CharField(max_length=150)), ('session_date', models.DateTimeField()), ('end_date', models.DateTimeField()), ('venue', models.CharField(max_length=200)), ('seat_limit', models.PositiveIntegerField(validators=[django.core.validators.MinValueValidator(1)])), ('description', models.TextField()), ('created_at', models.DateTimeField(auto_now_add=True)), ('created_by', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='workshops', to=settings.AUTH_USER_MODEL))]),
        migrations.CreateModel(name='WorkshopProposal', fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('title', models.CharField(max_length=200)), ('speaker_name', models.CharField(max_length=150)), ('proposed_date', models.DateTimeField()), ('venue', models.CharField(max_length=200)), ('seat_limit', models.PositiveIntegerField(validators=[django.core.validators.MinValueValidator(1)])), ('description', models.TextField()), ('submitted_at', models.DateTimeField(auto_now_add=True)), ('submitted_by', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL))]),
    ]
