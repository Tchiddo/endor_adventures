import sys
import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'endor_park.settings')
import django
django.setup()
from django.contrib import admin
with open('out.txt', 'w') as f:
    f.write('Registered models:\n')
    for m in admin.site._registry:
        f.write(str(m) + '\n')
