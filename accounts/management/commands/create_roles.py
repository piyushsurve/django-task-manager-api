
from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group


class Command(BaseCommand):

    help = 'Create Admin and User groups'

    def handle(self, *args, **kwargs):

        Group.objects.get_or_create(name='Admin')
        Group.objects.get_or_create(name='User')

        self.stdout.write(
            self.style.SUCCESS(
                'Admin and User groups created successfully!'
            )
        )
