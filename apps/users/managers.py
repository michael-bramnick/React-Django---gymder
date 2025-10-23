from django.contrib.auth.base_user import BaseUserManager
from django.utils.translation import ugettext_lazy as _


class UserManager(BaseUserManager):
    def create_user(self, identifier, password, **kwargs):
        if not identifier:
            raise ValueError(_('Identifier must be provided'))

        user = self.model(identifier=identifier, **kwargs)

        user.set_password(password)
        user.save()

        return user

    def create_superuser(self, identifier, password, **kwargs):
        kwargs.setdefault('is_active', True)
        kwargs.setdefault('is_superuser', True)
        kwargs.setdefault('is_staff', True)

        if kwargs.get('is_staff') is not True:
            raise ValueError(_('Superuser must have staff status set to true'))
        if kwargs.get('is_superuser') is not True:
            raise ValueError(_('Superuser must have staff status set to true'))
    
        self.create_user(identifier, password, **kwargs)
