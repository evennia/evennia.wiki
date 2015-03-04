
([evennia/typeclasses/django_new_patch.py#L0](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/django_new_patch.py#L0))

## module inheritance tree
(_**bold**_ classes are found in this module)

   - object (_builtin_)
     - [Options](django.db.models.options#options)
   - type (_builtin_)
     - [ModelBase](django.db.models.base#modelbase)
   - [ForeignKey](django.db.models.fields.related#foreignkey)
     - [OneToOneField](django.db.models.fields.related#onetoonefield)
   - [Exception](exceptions#exception)
     - [FieldError](django.core.exceptions#fielderror)
     - [MultipleObjectsReturned](django.core.exceptions#multipleobjectsreturned)
     - [ObjectDoesNotExist](django.core.exceptions#objectdoesnotexist)
   - [PendingDeprecationWarning](exceptions#pendingdeprecationwarning)
     - [RemovedInDjango19Warning](django.utils.deprecation#removedindjango19warning)

This is a patch of django.db.models.base.py:__new__, to allow for the
proxy system to allow multiple inheritance when both parents are of
the same base model.

This patch is implemented as per
https://code.djangoproject.com/ticket/11560 and will hopefully be
possibe to remove as it gets adde to django's main branch.



