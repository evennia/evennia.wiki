
([evennia/typeclasses/django_new_patch.py#L0](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/django_new_patch.py#L0))

This is a patch of django.db.models.base.py:__new__, to allow for the
proxy system to allow multiple inheritance when both parents are of
the same base model.

This patch is implemented as per
https://code.djangoproject.com/ticket/11560 and will hopefully be
possibe to remove as it gets adde to django's main branch.

## module inheritance tree
(_**bold**_ classes are found in this module)

   - object (_builtin_)
     - [Options](django.db.models.options#Options)
   - type (_builtin_)
     - [ModelBase](django.db.models.base#ModelBase)
   - [ForeignKey](django.db.models.fields.related#ForeignKey)
     - [OneToOneField](django.db.models.fields.related#OneToOneField)
   - [Exception](exceptions#Exception)
     - [FieldError](django.core.exceptions#FieldError)
     - [MultipleObjectsReturned](django.core.exceptions#MultipleObjectsReturned)
     - [ObjectDoesNotExist](django.core.exceptions#ObjectDoesNotExist)
   - [PendingDeprecationWarning](exceptions#PendingDeprecationWarning)
     - [RemovedInDjango19Warning](django.utils.deprecation#RemovedInDjango19Warning)



