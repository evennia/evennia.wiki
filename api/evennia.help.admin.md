
**Source:** [evennia/help/admin.py#L0](https://github.com/evennia/evennia/blob/master/evennia/help/admin.py#L0) | **[^up](evennia.help)**

-------------------

This defines how to edit help entries in Admin.

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object
- ModelAdmin
  - _**[HelpEntryAdmin](evennia.help.admin#helpentryadmin)**_
- TabularInline
  - [TagInline](evennia.typeclasses.admin#taginline)
    - _**[HelpTagInline](evennia.help.admin#helptaginline)**_
- ModelForm
  - _**[HelpEntryForm](evennia.help.admin#helpentryform)**_
- [SharedMemoryModel](evennia.utils.idmapper.models#sharedmemorymodel)
  - [HelpEntry](evennia.help.models#helpentry)

-------------------

*No functions found.*

-------------------

## HelpEntryAdmin
[[src](https://github.com/evennia/evennia/blob/master/evennia/help/admin.py#L29)]


 *Sets up the admin manaager for help entries*


#### HelpEntryAdmin.media
 


#### HelpEntryAdmin.urls
 



### HelpEntryAdmin.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv-0.9/lib/python3.7/site-packages/django/contrib/admin/options.py#L574)]

```python
__init__(self, model, admin_site)
```


 *Initialize self.  See help(type(self)) for accurate signature.*







-------------------

## HelpEntryForm
[[src](https://github.com/evennia/evennia/blob/master/evennia/help/admin.py#L17)]


 *Defines how to display the help entry*


#### HelpEntryForm.errors
 
 *Return an ErrorDict for the data provided for the form.*

#### HelpEntryForm.media
 



### HelpEntryForm.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv-0.9/lib/python3.7/site-packages/django/forms/models.py#L279)]

```python
__init__(self, data=None, files=None, auto_id="id_%s", prefix=None, \
    initial=None, \
    error_class=<class 'django.forms.utils.ErrorList'>, \
    label_suffix=None, empty_permitted=False, instance=None, \
    use_required_attribute=None, renderer=None)
```


 *Initialize self.  See help(type(self)) for accurate signature.*







-------------------

## HelpTagInline
[[src](https://github.com/evennia/evennia/blob/master/evennia/help/admin.py#L12)]


 *A handler for inline Tags. This class should be subclassed in the admin of your models,*
 *and the 'model' and 'related_field' class attributes must be set. model should be the*
 *through model (ObjectDB_db_tag', for example), while related field should be the name*
 *of the field on that through model which points to the model being used: 'objectdb',*
 *'msg', 'accountdb', etc.*


#### HelpTagInline.media
 



### HelpTagInline.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv-0.9/lib/python3.7/site-packages/django/contrib/admin/options.py#L1995)]

```python
__init__(self, parent_model, admin_site)
```


 *Initialize self.  See help(type(self)) for accurate signature.*









