import django
import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ticketing_platform.settings')
django.setup()

from django.contrib.auth.models import User
try:
    u = User.objects.get(username='admin')
    u.set_password('admin123')
    u.save()
    print('✓ Admin password set to: admin123')
except Exception as e:
    print(f'Error: {e}')
