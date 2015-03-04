
**Source:** [evennia/typeclasses/django_new_patch.py#L0](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/django_new_patch.py#L0) | **[^up](evennia.typeclasses)**

-------------------


 > This is a patch of django.db.models.base.py:__new__, to allow for the
 > proxy system to allow multiple inheritance when both parents are of
 > the same base model.

 > This patch is implemented as per
 > https://code.djangoproject.com/ticket/11560 and will hopefully be
 > possibe to remove as it gets adde to django's main branch.

-------------------

**Module global variables**

- **MODELS_MODULE_NAME**

-------------------

**Module functions**

- [patched_new](evennia.typeclasses.django_new_patch#patched_new)

-------------------

 **Module classes**

- object (_builtin_)
  - Options
- type (_builtin_)
  - ModelBase
- ForeignKey
  - OneToOneField
- Exception
  - FieldError
  - MultipleObjectsReturned
  - ObjectDoesNotExist
- PendingDeprecationWarning
  - RemovedInDjango19Warning

_(classes found in this module are **bold**)_

-------------------

### patched_new
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/django_new_patch.py#L25)]

```python
patched_new(cls, name, bases, attrs=None)
```


 > Patched version of __new__





