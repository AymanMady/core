from django.core.management.base import BaseCommand
from users.models import User
from django.contrib.auth.hashers import make_password
import os
from dotenv import load_dotenv


class Command(BaseCommand):
    help = 'Seed data '

    def handle(self, *args, **options):

            data = {
                "username": "superuser",
                "password": os.environ.get('PASSWORD'),
                "name": "superadmin",
                "email": "superadmin@awlyg.tech",
                "phone_number": "+22233101418",
                "is_staff": True,
                "is_superuser": True
            }

            hashed_password = make_password(data["password"])

            User.objects.create(
                username=data["username"],
                password=hashed_password,
                email=data["email"],
                first_name=data["name"],
                phone_number=data["phone_number"],
                is_staff=data["is_staff"],
                is_superuser=data["is_superuser"]
            )

            self.stdout.write(self.style.SUCCESS(f'Successfully created user'))

