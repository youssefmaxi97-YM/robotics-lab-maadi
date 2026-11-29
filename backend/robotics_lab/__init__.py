# Robotics Lab (Maadi) - Wagtail CMS Package
# Includes Python 3.14 compatibility patch for Django 5.1 BaseContext.__copy__


def _apply_python314_django_context_patch():
    try:
        from django.template.context import BaseContext

        def _base_context_copy(self):
            duplicate = BaseContext.__new__(self.__class__)
            duplicate.__dict__ = self.__dict__.copy()
            duplicate.dicts = self.dicts[:]
            return duplicate

        BaseContext.__copy__ = _base_context_copy
    except Exception:
        pass


_apply_python314_django_context_patch()
