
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

- object (_builtin_)
  - newobject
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


 > Sets up the admin manaager for help entries


#### HelpEntryAdmin.media
 


#### HelpEntryAdmin.urls
 



### HelpEntryAdmin.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv_master/local/lib/python2.7/site-packages/django/contrib/admin/options.py#L522)]

```python
__init__(self, model, admin_site)
```










-------------------

## HelpEntryForm
[[src](https://github.com/evennia/evennia/blob/master/evennia/help/admin.py#L17)]


 > Defines how to display the help entry


#### HelpEntryForm.errors
 
 > Returns an ErrorDict for the data provided for the form

#### HelpEntryForm.media
 



### HelpEntryForm.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv_master/local/lib/python2.7/site-packages/django/forms/models.py#L290)]

```python
__init__(self, data=None, files=None, auto_id="id_%s", prefix=None, \
    initial=None, \
    error_class=<class 'django.forms.utils.ErrorList'>, \
    label_suffix=None, empty_permitted=False, instance=None, \
    use_required_attribute=None)
```










-------------------

## HelpTagInline
[[src](https://github.com/evennia/evennia/blob/master/evennia/help/admin.py#L12)]





#### HelpTagInline.media
 



### HelpTagInline.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv_master/local/lib/python2.7/site-packages/django/contrib/admin/options.py#L1844)]

```python
__init__(self, parent_model, admin_site)
```












